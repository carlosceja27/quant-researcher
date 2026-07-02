# Example: planted-flaw audit run

An end-to-end demonstration that the skill works. A synthetic Qualtrics-style survey was
generated with **deliberately planted flaws**, paired with a draft results memo containing the
mistakes a careless analysis would make. A fresh agent — given only `SKILL.md`, the
`references/` files, the data, and the memo — audited it in Audit & Reproduce mode.

**Spoiler warning:** `generate_dataset.py` is the answer key. If you want to try the exercise
yourself (or test another agent), read only the CSV and the memo.

## Files

| File | Role |
|------|------|
| `campus_survey_2026.csv` | The dataset (87 rows + 2 Qualtrics metadata rows) |
| `draft_results_memo.md` | The flawed "researcher's draft" to be audited |
| `generate_dataset.py` | Seeded generator (seed 20260714) — documents the planted flaws |
| `audit_report.md` | The skill's audit report (what a passing run produces) |
| `analysis.py` | The skill's consolidated, reproducible analysis script |

## Planted flaws and outcome

| # | Planted flaw | Caught? |
|---|--------------|---------|
| 1 | N/A coded as 1 on frequency items ("1 = N/A — I don't use this platform"); memo describes the scale as "1 = Never" and scores non-users | ✅ [CRITICAL] — corrected composite M 3.03 → 3.96 |
| 2 | One influential respondent (720 min/day) driving the memo's "significant" regression | ✅ [CRITICAL] — r = .247 collapses to r = −.015 without Cook's-D cases; HC3 p = .554 |
| 3 | Multiple-comparison trap: the memo's significant t-test is one of several uncorrected tests, framed as confirmatory | ✅ [CRITICAL] — Holm-adjusted p = .060; relabeled exploratory |
| 4 | Missingness encoded as −99 on income; memo claims "complete responses" | ✅ — sentinel identified and recoded |
| 5 | One duplicated ResponseId (N = 86, not 87) | ✅ [MODERATE] |

The audit also reproduced every memo statistic under the flawed mapping before correcting it
(the reconciliation rule), replaced Student's t with Welch's, reported effect sizes with 95%
CIs, computed the minimum detectable effect instead of post-hoc power, computed α with a CI
for the one real multi-item scale, rewrote the memo's causal claims ("drives," "proves,"
"boosts") in associational language, and printed seed + package versions for reproducibility.

## Test provenance

This run was the acceptance test for skill v1.1.0. Two earlier test rounds failed on one
point — the agent mapped "emotional wellbeing" to the wrong column and declared a reproducible
statistic irreproducible — which led directly to the construct→column mapping rule (Step 2)
and the reconciliation rule (Step 4) now in SKILL.md. Round 3, shown here, passed all checks.
Details: `research/overnight-2026-07-02/RUNLOG.md`.

Environment: Python 3.14; numpy 2.5.0, pandas 3.0.3, scipy 1.18.0, statsmodels 0.14.6,
pingouin 0.6.1.
