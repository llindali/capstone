# Independent automation evidence and first failure — December 9, 2026 ET

**Scope:** GitHub-hosted automation only. This is NOT the student-performed AI-off Locked Changed-Input Record or an independently observed human cold check.

## First actual failure

Initial automated run: https://github.com/llindali/capstone/actions/runs/48444010871 — failed before loading source financial models. Traceback: corporate/legacy_statements.py attempted to read corporate/history.json, which was absent. **Diagnosis:** the inherited Project 1 legacy statement module depends on an adjacent history data file. **Repair:** copied the original history.json from the original Project 1 repository into corporate/history.json without modifying numerical content.

## Corrected successful run

Workflow: https://github.com/llindali/capstone/actions/runs/48444157411

Environment: GitHub-hosted Ubuntu runner; Python 3.11.18. Commands executed: pip install -r requirements.txt; python -m unittest discover -s tests -v; python generate.py. Job completed successfully. **Eight initial finance/guard automated tests passed**; a subsequent run added a ninth Streamlit AppTest that checked the default dashboard and hypothetical cap control., including original model baselines, material cross-component handoff, hypothetical price shock, stale-date stop, invalid input and AI text guard fixtures. This shows reproducibility under the CI environment; it does not establish independent student or partner verification.

Visible finance output was generated and committed to output/visible_output.json and output/visible_output.md. Observed P1 DCF per share $754.19, historical LLY reference $1123.91, gap -32.90%, illustrative VT cap 30%, independent Apex research allocation 55/0/45 SGOV/BND/VT and gated integrated portfolio infeasible at the estimated 7% return hurdle. Committee action remains zero live capital and system approval deferred. Snapshot date reflects GitHub runner UTC; original finance as-of dates are separate.

## Explicit qualification

The integrated veto is an illustrative unapproved research policy because LLY is not VT. The synthetic $500 hypothetical reference shock was tested with AI-assisted code and does NOT meet the separate locked, student-authored AI-closed prediction requirement. A real Purdue API reply and exact independent check remain unobserved. Use this log as a technical evidence surface only.
