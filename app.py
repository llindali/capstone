"""Interactive capstone; research only."""
import json
import streamlit as st
from integration import analyze
from ai_review import prompt,guard,call_genai
st.set_page_config(page_title="Integrated FIN439 capstone",layout="wide")
st.title("Eli Lilly × Apex | Integrated Financial Decision Lab")
st.caption("ChatGPT/Codex assisted software/drafting; student must independently verify and own the conclusion. Education, not investment advice.")
st.error("Reject live adoption; revise/defer system approval.")
st.sidebar.header("LLY corporate valuation")
price=st.sidebar.number_input("Historical LLY reference / hypothetical price (USD)",min_value=1.0,value=1123.91,step=25.0)
wacc=st.sidebar.slider("WACC (%)",7.0,12.0,9.0,.5)/100
growth=st.sidebar.slider("Forecast growth shift (percentage points)",-10,10,0)/100
st.sidebar.header("Apex research portfolio")
months=st.sidebar.selectbox("Months estimated",[60,36])
fee=st.sidebar.slider("Annual fee (%)",0.,2.,.25,.25)/100
shift=st.sidebar.slider("VT return shift (pp)",-5.,2.,0.,.5)/100
reserve=st.sidebar.slider("Minimum SGOV reserve (%)",3,30,3)/100
try:
    result=analyze(reference_price=None if abs(price-1123.91)<1e-6 else price,
      wacc=wacc,growth_shift=growth,months=months,fee=fee,vt_shift=shift,reserve=reserve)
except (ValueError,ZeroDivisionError) as exc:
    st.error("INVALID MODEL INPUT: "+str(exc));st.stop()
a,b,c=st.columns(3)
a.metric("LLY DCF / share","$"+f"{result['corporate']['dcf_per_share']:,.2f}")
b.metric("DCF/reference gap",f"{result['corporate']['value_reference_gap']:+.1%}")
c.metric("Research VT ceiling",f"{result['interface']['applied_cap']:.0%}")
st.caption("LLY DCF as-of 2026-09-08; a changed reference price is a HYPOTHETICAL experiment.")
st.subheader("Cross-component contract")
st.write(result["interface"]["rule"])
st.warning(result["interface"]["warning"])
x,y=st.columns(2)
with x:
    st.markdown("**Original Apex model (no research veto)**")
    st.json(result["portfolio"]["original"])
with y:
    st.markdown("**Integrated model (LLY veto passed as cap)**")
    if result["portfolio"]["integrated"] is None:
        st.error("NO FEASIBLE research allocation. Do not relax 7% hurdle to manufacture one.")
    else: st.json(result["portfolio"]["integrated"])
st.subheader("Source freshness and committee actions")
st.json(result["risk"])
if result["risk"]["stale"]:st.error("STALE INPUT DATA: execution prohibited")
st.json(result["committee"])
st.download_button("Download present model run",json.dumps(result,indent=2),file_name="integrated-output.json")
st.subheader("Generative-AI committee explanation")
st.caption("Live Purdue model requires your own GENAI_API_KEY, never committed. Prompt/output review is mandatory.")
mode=st.radio("Run method",["Purdue API","Manual exact-prompt fallback"],horizontal=True)
if mode=="Purdue API":
    if st.button("Generate and validate narrative"):
        try:
            r=call_genai(result)
            if r["issues"]:
                st.error("REJECTED: "+"; ".join(r["issues"]));st.code(r["output"])
            else:
                st.success("Automated numeric/action guard passed; human review still required")
                st.write(r["output"])
            st.caption("Save actual timestamp, model ID, exact prompt, output and your independent check.")
        except Exception as ex: st.error("API failed safely: "+str(ex))
else:
    st.code(prompt(result),language="text")
    response=st.text_area("Paste exact unedited AI model response")
    if st.button("Check pasted narrative"):
        issues=guard(response,result)
        if issues:st.error("REJECTED: "+"; ".join(issues))
        else:st.success("Guard passed; human review still required");st.write(response)
