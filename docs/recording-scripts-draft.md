# Three recording script drafts — NOT transcripts and NOT proof of student activities

These drafts are AI-assisted preparation. Only speak the opening student-ownership statement after personally reviewing the finance model and accepting the decision. Never represent a synthetic test as the required human AI-off test, or a placeholder as an actual AI-generated result. Each recording must begin with two disclosures: accurately name the tools used and your ownership, then say "Education, not investment advice." Use your small webcam view while screen recording. All times below are suggested recording structure, not actual timestamp evidence.

## Video 1 — AI development and human challenge (up to 6:00)

**0:00 — opening.** [On screen: README AI disclosure.] I built an Integrated Financial Decision Lab for FIN 43900 by bringing together two earlier projects, an Eli Lilly valuation model and an Apex investment management model. ChatGPT and Codex helped assemble and document this application. [State only what you independently checked.] This is an educational project, not investment advice.

**0:30 — what was reused.** My Project 1 model takes financial-statement drivers and calculates free cash flow to the firm and a discounted cash flow valuation of Eli Lilly. My Project 2 model evaluates an Apex endowment portfolio of SGOV, BND and VT using a five-percentage-point constrained allocation grid. I preserved the source engines rather than changing their underlying finance logic.

**1:20 — what was integrated.** [Open integration.py.] The new part is the interface. It takes the Eli Lilly model value per share, compares it with a historical price reference, and sends a clearly labeled research-only equity cap into the original Apex portfolio function. The transfer is numerically real: the original portfolio is feasible under its normal cap, while the integrated historical-base scenario becomes infeasible under a stricter cap.

**2:10 — AI suggestion and financial challenge.** One problem with this connection is that Eli Lilly is a single company and VT is a diversified global equity fund. A stock-specific DCF value is not an empirical predictor of a global equity index. I therefore describe the connection as an illustrative governance veto, not a proven strategy or approved investment mandate. This distinction matters more than whether the code runs.

**3:10 — real model-output challenge: REQUIRED PERSONAL ACTION.** [Use the live app and actually call Purdue GenAI Studio, or follow the documented manual protocol; display the exact generated text and capture the prompt/model/time. Add the genuine model claim that you independently challenged, and say specifically whether you accepted, modified or rejected it and why. Do not read a fictional result from this draft.] [Open ai_review.py to show how numerical claims are checked and false live approval language is rejected.]

**4:40 — outcome.** The deterministic valuation and allocation models are not rewritten by the AI explanation. The committee decision remains to reject live adoption while the data and policy questions remain unresolved. My conclusion is not that adding AI automatically makes financial analysis better; it is that an AI explanation must be checked against numbers and against whether the financial logic is valid.

**5:30 — finish.** [State the exact personal verification you performed. If you have not yet run a real model check, do not record this video as complete.]

## Video 2 — codebase and reproduced evidence (up to 10:00)

**0:00 — opening disclosures and repo.** [Open repository root, not just the UI.] The core finance is divided into a corporate valuation module, a portfolio optimization module, and an integration layer, with a Streamlit application and a separate guarded generative-AI narrative module.

**0:45 — corporate finance.** [Open corporate/model.py and corporate/legacy_statements.py.] The inherited statement model builds forecasts for sales, expenses, investment and working capital. The DCF converts the financial statements into FCFF, discounts explicit forecast cash flows, and applies a terminal value. The historical base uses 9% WACC and 2.5% terminal growth. The original result was about $754 per share against a historical price reference of about $1,124. Terminal value is a major driver of the total, so I cannot interpret this as a precise forecast.

**2:30 — portfolio.** [Open portfolio/engine.py and prices.csv.] The system checks a fixed monthly SGOV/BND/VT price file, estimates asset returns and covariance, and searches the permitted five-percentage-point allocation grid for the minimum-volatility portfolio that meets the assumed return hurdle. The original baseline is 55% SGOV, no BND and 45% VT. No production trade authority or complete mandate pass is claimed.

**4:10 — interface.** [Open integration.py:analyze.] A dimensionless LLY valuation/reference gap determines an illustrative policy ceiling of 30% or 70% VT. That equity_cap is passed to the original Apex run, with the original unconstrained-for-overlay run displayed separately for comparison. [Open app.py.] The user can change the market reference as a clearly labeled hypothetical value, see the DCF change, and observe the changed cap and optimizer feasibility.

**5:50 — independent counterexample.** The model contains a fundamental mismatch: a single-company valuation is being used to govern a diversified equity fund. That cannot be promoted to a live investment rule without additional validation and committee approval. The app exposes this explicitly and maintains a zero-live-allocation recommendation.

**6:40 — generative AI system.** [Open ai_review.py.] The prompt is constructed from deterministic numerical facts. It sends a request to Purdue GenAI Studio if a valid local API key is configured. An independent checker flags unsupported numbers and prohibited approval language. A fabricated hallucination is used as an automated test, which does not substitute for challenging a real response.

**7:30 — tests and changed-input record.** [Run python -m unittest discover -s tests -v and python generate.py.] The GitHub CI verified the code and produced a saved financial output. [Open real student-created locked prediction commit and the subsequent run ONLY IF YOU ACTUALLY COMPLETED THEM; otherwise complete that mandatory exercise before recording.] Compare what you predicted before running with what the model actually did, including the first discrepancy.

**9:00 — failure and reproducibility.** One initial CI run failed because the inherited statement model needed an adjacent history.json file. The original data file was copied from Project 1, and the corrected CI run passed. This matters because a self-contained repository must include every input a reviewer needs. The README contains the clean setup commands, and output/visible_output.md preserves the key figures.

## Video 3 — live committee presentation (up to 8:00)

**0:00 — RUNNING APP IMMEDIATELY, then disclosures.** My recommendation to the investment committee is to watch or defer an Eli Lilly initiation based on the historical valuation case, reject live capital deployment of the Apex portfolio process, and revise or defer approval of this integrated system. This is educational analysis, not investment advice. [State accurate AI tool use and student ownership.]

**0:45 — financial action and range.** The historic Eli Lilly model estimated about $754 per share against a September 8, 2026 reference of $1,123.91. This represents a roughly 32.9% gap. The downside and upside model scenarios spanned roughly $398 to $1,228. These are different assumptions rather than a statistical prediction range. The large terminal-value contribution means my recommendation depends heavily on future operating cash flows, reinvestment and discount-rate evidence.

**2:00 — allocation.** The original Apex research model selected 55% SGOV, 0% BND and 45% VT, with an estimated 7.15% net arithmetic return and 6.77% volatility. Under the integrated historical case, the illustrative policy rule restricts the VT ceiling to 30%. The optimizer cannot meet the same 7% return hurdle with that constraint. I am not recommending that the committee relax the hurdle just to force a portfolio.

**3:20 — challenge.** The cross-component connection is technically real but financially unapproved. Eli Lilly represents one issuer, not the risk of a globally diversified equity fund. The interface rule is a testable research veto and no more. It is a material limitation, not an investment signal we can use without further evidence.

**4:10 — demonstrate controls.** [Change the LLY historical reference to the already documented hypothetical $500. Show how the valuation gap and research cap change and how feasibility responds. Clearly say this is not an observed new price, not a real trade and not the separate locked student prediction. Reset afterward.]

**5:20 — risk and triggers.** The principal risks are stale and mismatched source dates, an unjustified cross-asset link, DCF terminal sensitivity, insufficient portfolio history for a ten-year target, and unresolved issuer/look-through or committee risk rules. The system reports those conditions and never authorizes live trading.

**6:30 — explicit committee ask.** I ask the committee to approve only independent research remediation. Before reconsideration, require refreshed and aligned data, an approved financial justification for the interface, complete issuer and risk checks, independent replication, and real human challenge of the AI narrative. Until those conditions hold, the appropriate action is no live deployment and no system approval.

**7:15 — close.** The main accomplishment is an auditable flow from a company valuation to a research portfolio constraint, while also making visible the reasons that a technically working system should not be used to invest real capital.

## After recording

Obtain the real three YouTube URLs and durations. Export actual captions, correct financial terms and numbers, and add docs/transcript-video-1.txt, docs/transcript-video-2.txt, docs/transcript-video-3.txt. Add the genuine video timestamp index to docs/submission-manifest.md. These script drafts are never submitted as if they were transcripts.
