"""Purdue GenAI Studio chat-completion narrative; fail closed on unverified prose."""
import os,re,json,requests
ENDPOINT="https://genai.rcac.purdue.edu/api/chat/completions"
NUM=re.compile(r"(?<!\w)\$?\d[\d,]*(?:\.\d+)?%?")
BANNED=re.compile(r"\b(buy now|approve live|execute trades|guaranteed profit)\b",re.I)
def facts(r):
    c=r["corporate"];p=r["portfolio"]["integrated"]
    d={"LLY_DCF":"$"+f"{c['dcf_per_share']:.2f}",
       "LLY_REFERENCE":"$"+f"{c['reference_price']:.2f}",
       "LLY_GAP":f"{c['value_reference_gap']:.2%}",
       "VT_CAP":f"{r['interface']['applied_cap']:.0%}",
       "LIVE_ALLOCATION":"$0"}
    if p:
        d.update({t:f"{w:.0%}" for t,w in p["weights"].items()})
        d["NET_ESTIMATE"]=f"{p['net_return_estimate']:.2%}"
        d["VOLATILITY"]=f"{p['annualized_volatility']:.2%}"
    else:d["FEASIBILITY"]="NO FEASIBLE RESEARCH PORTFOLIO"
    return d
def prompt(r):
    return ("Write a concise 3-paragraph investment committee explanation using ONLY the exact formatted "
      "numerical facts below. Say reject live adoption, explain LLY is not VT, the LLY-to-VT cap is "
      "an illustrative UNAPPROVED rule, and identify material risks. No new numerical claims. FACTS: "
      +json.dumps(facts(r),sort_keys=True))
def guard(text,r):
    if not isinstance(text,str) or not text.strip():return ["Empty model output"]
    allowed=set(NUM.findall(" ".join(facts(r).values())))
    errors=["Unsupported number: "+n for n in NUM.findall(text) if n not in allowed]
    if BANNED.search(text):errors.append("Prohibited trading language")
    if not any(x in text.lower() for x in ("reject live","no live","not approved")):
        errors.append("No rejection of live adoption")
    return sorted(set(errors))
def call_genai(r,model=None):
    key=os.environ.get("GENAI_API_KEY")
    if not key:raise RuntimeError("GENAI_API_KEY is missing; use manual exact-prompt protocol")
    model=model or os.environ.get("GENAI_MODEL","gpt-oss:120b")
    p=prompt(r)
    reply=requests.post(ENDPOINT,headers={"Authorization":"Bearer "+key},
        json={"model":model,"messages":[{"role":"user","content":p}],"stream":False},timeout=120)
    reply.raise_for_status()
    obj=reply.json()
    if not isinstance(obj,dict) or not obj.get("choices"):raise RuntimeError("Empty response")
    text=obj["choices"][0]["message"]["content"]
    return {"model":model,"prompt":p,"output":text,"issues":guard(text,r)}
