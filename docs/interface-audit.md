# Week 15 evidence graph and interface audit — formative documentation

## System dependency graph

LLY corporate statements (USD millions, 2025 history, 2026 bridge, 2027–31 assumptions) -> FCFF -> discounted equity value (USD/share, 2026-09-08 reference) -> historical DCF/reference gap (fraction) -> **illustrative, NOT APPROVED** 20% screen -> VT equity ceiling (fraction 0.30/0.70) -> Apex monthly SGOV/BND/VT adjusted-price covariance and estimate -> 5-percentage-point grid optimization -> research allocation or infeasibility -> committee decision (live allocation always zero).

This is real data passing between modules, not proof that the single-issuer DCF is economically justified as a global-equity constraint.

## Interface audit

| Interface | Expected contract | Actual source | Risk or first failure | Resolution |
| --- | --- | --- | --- | --- |
| Entity | LLY DCF enters a clearly named *policy input*, not VT return forecast | LLY single issuer, VT global fund | Unsupported cross-asset inference | Mark cap illustrative only; reject live decision |
| Date | Price and observation dates tracked independently | LLY valuation 2026-09-08, Apex price data end 2026-09-30, snapshot availability 2026-11-10 | Misaligned/stale historical vintages | Expose dates and stale-data warning |
| Currency | DCF values per common share USD; portfolio NAV USD | P1 USD/share, P2 $50M assumed NAV | False USD millions conversion | Transfer dimensionless percentage gap, not a dollar value |
| Units | DCF/reference - 1 decimal; cap as fraction | -32.90% gap -> .30 VT cap | Confusing 30 and .30 | Literal 0.30 input and numeric assertion tests |
| Frequency | Annual projection vs monthly portfolio returns | Annual discounted FCFF; 60 monthly asset returns | Unjustified cross-frequency inference | Transfer governance cap only, not predicted equity return |
| Price basis | LLY historical spot versus vendor-adjusted ETF prices | Separate reference conventions | Corporate vs adjusted fund prices incorrectly combined | No direct price arithmetic across assets |
| Scenario | Hypothetical reference-price changes separately identified | $500 synthetic alternative | Mistaken for observed current data | Flag hypothetical override in JSON/UI |
| Portfolio weights | SGOV/BND/VT fractions sum to 1 | Apex five-point grid | An infeasible constraint treated as valid allocation | Return None and show stop |
| Version/ownership | Reused original engines with separate integration layer | P1/P2 original files copied | Hidden inherited dependency history.json caused CI failure | Copy original file; record initial failed CI and successful rerun |

## Cross-component contradiction

A corporate company-specific valuation screens a diversified fund ceiling. That dependence might create correlated false confidence even when model code is correct. The deliberately disconfirming financial question is whether an independently approved Apex risk policy and cross-asset evidence support this link. **At present, they do not.** Reconsidering the policy, not merely fixing code, is necessary before system approval.

## Failure-budget priorities

1. Invalid LLY-to-VT mapping, decision reversal risk: material. Response: keep live use rejected; require policy and empirical validation.
2. Source as-of mismatch, staleness and historic-vintage availability, decision reversal risk: material. Response: refresh and align data; no retroactive returns.
3. High terminal-value DCF sensitivity and five-year portfolio calibration for ten-year mandate, decision reversal risk: material. Response: independent sensitivity and longer observed validation.

The automated cross-component perturbation is preserved in tests/test_capstone.py. A separate student AI-closed locked prediction/run remains pending and must not be conflated with the synthetic check.
