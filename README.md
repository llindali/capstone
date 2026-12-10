AI disclosure: ChatGPT/Codex assisted with integration code, validation planning, tests and documentation. Student verification of every material result and ownership of the final financial decision are required before submission; this working repo does not claim those personal steps occurred.

Education, not investment advice.

# FIN 43900 Capstone — Integrated Financial Decision Lab

**Status: technical prototype; not approved for real investment decisions.**

One Python web app integrates my existing Eli Lilly corporate valuation model and Apex Endowment investment portfolio optimizer. The app proposes **(1) watch/defer LLY and reject any live Apex deployment, and (2) revise/defer approval of the integrated system**. It never executes trades. The LLY-to-VT rule is deliberately labeled an illustrative *unapproved* policy scenario.

## Run on a new computer

Python 3.11 recommended. Run from the repository root:

    git clone https://github.com/llindali/capstone.git
    cd capstone
    python -m venv .venv

Activate the environment: macOS/Linux: source .venv/bin/activate ; Windows: .venv\Scripts\activate

    python -m pip install -r requirements.txt
    python -m unittest discover -s tests -v
    python generate.py
    python -m streamlit run app.py

Streamlit prints a local URL (usually http://localhost:8501). No key/network access is needed for deterministic finance calculations. The exact Purdue AI request requires a personal API key in the GENAI_API_KEY environment variable; no secrets belong in the repo.

## Where the finance calculations come from

- corporate/model.py and corporate/legacy_statements.py: reused **unchanged** from https://github.com/llindali/project-1 . FY2025 actual balance/operating base; FY2026 bridge; FY2027–2031 projections; articulated statements, FCFF, WACC/terminal DCF. Historical 2026-09-08 LLY market reference ($1,123.91) and illustrative valuation ($754.19 base; $398–$1,228 cases). USD millions for accounting, USD/share for equity.
- portfolio/engine.py and portfolio/prices.csv: reused **unchanged** from https://github.com/llindali/project2 . SGOV/BND/VT frozen monthly prices, 60-month annualized arithmetic estimates, covariance, 5-percentage-point exhaustive minimum-volatility grid. Original research mix 55% SGOV, 0% BND, 45% VT, annual net estimate ~7.15%, volatility ~6.77%; NOT a verified mandate pass.
- integration.py: function analyze executes BOTH inherited models and transfers one **material input**. DCF/reference gap >=20% means a 70% VT ceiling; otherwise it applies a 30% VT ceiling. With the historical LLY reference this produces an infeasible 7%-return-hurdle portfolio, unlike the independently computed original 55/0/45 baseline. An intentionally hypothetical $500 LLY reference permits the 70% cap again. This is a numeric change, not two disconnected dashboards.
- **Important conceptual risk:** LLY is ONE healthcare company, while VT is a global equity fund. A LLY valuation is not a VT return forecast. This is an illustrative governance veto, not an approved Apex policy or validated cross-asset relationship. It is a reason to WITHHOLD integrated system approval, not to assert an investment strategy.
- ai_review.py: functions prompt, call_genai and guard construct grounded model facts, invoke Purdue GenAI Studio's chat-completion API when a key exists, and reject unsupported numerical tokens or premature trade-approval language. App also displays an exact prompt and accepts an exact manually copied response if API access fails. **The model cannot edit finance values or committee actions.** A synthetic false-number test is not evidence of an actual Purdue model reply.

## Evidence, access and output

- app.py: Streamlit web application. Change historical/hypothetical reference, WACC/growth, sample window, fees, VT-return shift and Treasury reserve.
- generate.py: executes the integrated finance engines and writes output/visible_output.json and output/visible_output.md with input vintages. Check the GitHub Actions run and the output files before calling them verified. If they are absent, execute generate.py locally and commit the output.
- tests/test_capstone.py: source result reproduction, real inter-component infeasibility, hypothetical scenario propagation, invalid input, stale-data halt, fabricated AI number/claim checks.
- docs/decision-memo.md: committee recommendation, conditional range, conditions and risks.
- docs/validation-and-ai-use.md: provenance, evidence graph, tests, AI disclosure and **blank real human AI-off prediction record**.
- docs/launch-post.md: draft for possible Substack publication (optional).
- docs/submission-manifest.md: fourteen-row handoff including items still requiring actual human action.
- docs/video-guide.md: content/time plan for each required actual recorded video.

## Known limitations

Data are **not current quotes**. Original LLY valuation reference is 2026-09-08. The Apex frozen adjusted-price data have a separate observation end and an admitted later snapshot availability (2026-11-10); older dates do not represent when the price file was available to trade. The app tests freshness of finance dates and refuses live authorization regardless of numeric feasibility. LLY terminal value is highly sensitive to WACC/growth; portfolio data cannot establish a ten-year target from 60 monthly returns. The single-issuer 5% rule and fund look-through, precise benchmarks, mandate risk limits, forward expected-return calibration and real implementation costs remain unresolved.

## What is NOT attested yet

There is no claim that the capstone has already received a student-authored **AI-off locked prediction**, an independent witnessed cold run, a verified real Purdue GenAI call or a recorded committee presentation. Those must be added only after they actually occur. See docs/REMAINING-STUDENT-ACTIONS.md.

Course instructions: https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md

Official GenAI API docs: https://docs.rcac.purdue.edu/services/genai/api/
