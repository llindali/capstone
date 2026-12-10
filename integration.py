"""Connects LLY DCF to Apex research optimizer; NO LIVE TRADE AUTHORIZATION."""
import sys,math,json
from pathlib import Path
from datetime import date
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"corporate"))
sys.path.insert(0,str(ROOT/"portfolio"))
import model as lly
import engine as apex
def analyze(reference_price=None,wacc=.09,growth_shift=0.,months=60,fee=.0025,vt_shift=0.,reserve=.03,run_date=None):
    now=run_date or date.today()
    if isinstance(now,str): now=date.fromisoformat(now)
    price=lly.PRICE if reference_price is None else float(reference_price)
    if not math.isfinite(price) or price<=0: raise ValueError("Positive finite price required")
    val=lly.run({"wacc":wacc,"growth_shift":growth_shift})["valuation"]
    gap=val["per_share"]/price-1
    # STUDY-ONLY cross-asset veto: no empirical LLY/VT linkage.
    cap=.70 if gap>=.20 else .30
    base=apex.run(months=months,fee=fee,equity_shift=vt_shift,reserve=reserve)
    gated=apex.run(months=months,fee=fee,equity_shift=vt_shift,reserve=reserve,equity_cap=cap)
    ob=date.fromisoformat(gated["signal"]["observation_end"])
    p=base["portfolio"]; q=gated["portfolio"]
    changed=(p is None)!=(q is None)
    if p and q:
        changed=changed or any(abs(p["weights"][t]-q["weights"][t])>1e-9 for t in apex.TICKERS)
    return {"run_date":now.isoformat(),
      "corporate":{"ticker":"LLY","as_of":lly.DATE.isoformat(),"reference_price":price,
       "hypothetical_reference_override":reference_price is not None,
       "dcf_per_share":val["per_share"],"value_reference_gap":gap,
       "terminal_value_share":val["terminal_share"],"wacc":wacc},
      "interface":{"rule":"Illustrative veto: 20% LLY DCF/reference margin permits VT 70% cap; otherwise VT 30% cap",
       "warning":"LLY is a single issuer; VT is diversified. The transfer is an UNVALIDATED research-policy scenario, not an approved Apex mandate or forecast of VT.",
       "applied_cap":cap,"original_cap":base["inputs"]["equity_cap"],"portfolio_changed":changed},
      "portfolio":{"original":p,"integrated":q,"inputs":gated["inputs"],
       "data_observation_end":ob.isoformat(),"signal":gated["signal"]},
      "risk":{"stale":(now-lly.DATE).days>45 or (now-ob).days>45,
       "corporate_age_days":(now-lly.DATE).days,
       "portfolio_age_days":(now-ob).days,
       "issuer_limit_unverified":True,"ten_year_target_unverified":True},
      "committee":{"finance":"WATCH/DEFER LLY; REJECT live Apex adoption; 0% live allocation",
       "system":"REVISE/DEFER system approval","live_allocation_usd":0,
       "reversal":"Refresh/align source vintages; committee-approve cross-asset mapping, issuer risk limits and independent model checks"}}
if __name__=="__main__":
    print(json.dumps(analyze(),indent=2))
