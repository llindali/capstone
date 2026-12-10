# Capstone validation, research provenance and AI use — WORKING DRAFT, December 9, 2026

**Integrity:** This document was AI-assisted. It does not attest the student's own AI-off Locked Changed-Input Record, an independent cold-run, actual GenAI Studio API response, or any recorded videos. Never backdate those.

## Source boundary and material assumptions

LLY corporate/ model.py and legacy_statements.py are exact inherited copies of Project 1, https://github.com/llindali/project-1 . LLY valuation as-of September 8, 2026, inherited reference price $1123.91, forecast statements in USD millions, per-share USD, 2026 bridge, 2027–2031 DCF, assumed WACC 9%, terminal growth 2.5%. P1 reports $754.19 base DCF and wide conditional range $398–$1228; note prior known terminal-value dependence.

Apex portfolio/engine.py, prices.csv and data-card.md are exact inherited copies of Project 2, https://github.com/llindali/project2 . Frozen SGOV/BND/VT adjusted prices, 60 monthly arithmetic returns, sample covariance annualized by 12, 5pp allocation grid, 7% assumed nominal net-return hurdle, 3% nominal reserve floor, prospectively available signal reported by Project 2 no earlier than November 10, 2026. No live price refresh, source-vintage reconstruction, approved issuer exception or ten-year evidence is claimed.

## Cross-component evidence graph

| Material claim | Decision role | Source/as-of | Formula and units | Check | Reversal trigger |
| --- | --- | --- | --- | --- | --- |
| LLY base below historical market reference | Corporate WATCH/DEFER | P1 2026-09-08 | 754.19 / 1123.91 - 1, fractional gap | Existing P1 outputs, capstone baseline test | Verify new market price/operating assumptions |
| Apex base candidate 55/0/45 | Historical research reference | P2 frozen price file | Sample means/covariance, weights fractions | Reused source and test | New risk mandate/source vintage |
| Integrated candidate infeasible under a 30% VT ceiling | Cross-component candidate veto | Analyst illustrative rule, P1 and P2 mismatched vintages | If gap <20%, equity_cap=.30 passed to engine.run | capstone integration test | Evidence supporting different policy |
| No live authorization | Governance | Old source dates, unresolved issuer/risk | zero USD authorized, regardless optimizer candidate | static decision and test | Full independent review |
| AI generated prose must not add numeric claims | Communication safety | GenAI model, if actually run | numeric whitelist + prohibited action patterns | synthetic unsupported $9999 fixture | Human correction and better guard |

**Interface contract:** integration.py:analyze evaluates corporate/model.py:run, computes LLY DCF/reference gap and passes a real equity_cap parameter into portfolio/engine.py:run. Independently retains unmodified Apex candidate for comparison. The mapping is NOT an empirically proven LLY-to-VT forecast. Its entity mismatch and cross-vintage mismatch are the highest-risk contradictions. Stop/qualification: decline production use, preserve difference between a signal demonstration and an approved mandate.

## Automated testing and counterexample

tests/test_capstone.py exercises original LLY and Apex baselines, numerical coupling (base gap -> 30% cap -> infeasible), hypothetical $500 historic-price scenario (-> 70% cap -> original feasible allocation), invalid input rejection, stale-date refusal, and fabricated AI hallucination/approval. A $500 scenario is an **AI-assisted synthetic test** already exposed in documentation, not a previously unrun locked human prediction.

Commands: python -m unittest discover -s tests -v ; python generate.py ; python -m streamlit run app.py . Check Actions workflow execution and output/visible_output.json and output/visible_output.md. Do NOT claim the tests executed if no log exists.

## Exactly three top failure risks

1. Invalid single-issuer LLY inference for diversified VT: committee must reject policy mapping until independent empirical/policy justification.
2. Stale and misaligned observation/availability dates: no live trade; refresh and authenticate sources before valuation/mandate inference.
3. Inherited DCF terminal assumptions and P2 five-year sample: cannot infer robust current fair value or rolling ten-year target; use sensitivities and independently verified longer evidence.

## Material AI use ledger

| AI/tool | Date | Purpose | Disposition / independent check |
| --- | --- | --- | --- |
| ChatGPT GPT-6 and Codex-related workflows | 2026-12-09 | Read requirements/repos, copy source, integrate models, draft new app, tests, memo | AI-authored code and draft; verification by student still pending |
| ChatGPT GPT-6 | 2026-12-09 | Identify LLY versus VT policy mismatch and stale-data concern | Marked INVALID FOR LIVE ADOPTION; verify historical source/conditional data |
| Purdue GenAI Studio, model ID to be recorded | NOT YET CALLED | Live model-based committee narrative in ai_review.py:call_genai | Must save exact prompt/output/date/ID and independent accept/reject record |
| Synthetic test text $9999 | Automated test fixture, not an LLM reply | Challenge fake numeric claim | Guard should reject when executed; not evidence of real challenged model |

Manual fallback if Purdue key/API unavailable: copy exact app prompt, paste into the actual model, retain unedited response and date/model, run app numeric guard, independently verify. Record model error and why fallback used. **Never commit an API key.** Guard is limited: unsupported qualitative statements may slip through; students must examine reasoning separately.

## Human Locked Changed-Input Record — REQUIRED, NOT COMPLETED

Before running a **new unseen input change**, close all generative AI and write your own finance-grounded prediction. Commit it alone to GitHub. The submitted pre-run file and SHA must precede any test run. Do not replace this template with a retroactive guess. The already documented $500 test does not qualify.

- Analyst and student authored time/timezone: [not supplied]
- Immutable pre-run prediction commit link: [not created]
- Input, exact prior and proposed value and units: [student chooses while AI closed]
- Expected corporate output and financial direction: [student]
- Expected portfolio and committee effect and finance rationale: [student]
- AI closed during prediction and execution: [student attestation, if true]
- Execution command / timestamp / output commit: [after prediction]
- Before/after result and exact comparison: [after execution]
- Reason for agreement or divergence, failure diagnosis: [after execution]
- Final student-approved decision and date: [after review]

## Cold-machine and cross-surface audit (pending)

Write operating system/Python version, README-only commands, actual run elapsed, first failure, response, output path, tests and observed values. Match the memo, generated snapshot, three videos and manifest on as-of, units, committee action. Keep exact real AI input/output evidence and do not claim confidence based on a second AI agreement. Independent reviewer, repository access, captions, transcript corrections and final Brightspace receipt must be checked by the student.
