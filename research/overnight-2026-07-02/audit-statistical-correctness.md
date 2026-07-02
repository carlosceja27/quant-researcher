# Audit: Statistical Correctness & Method Selection

**Lens:** Senior statistician adversarial review  
**Source file audited:** `SKILL.md` (single-file, ~235 lines, v1.0.0 baseline)  
**Date:** 2026-07-02  
**Auditor role:** One of six adversarial critics in the overnight upgrade run

---

## Strengths

1. **Hard prohibition on LLM mental arithmetic.** Requiring all computations to go through `scipy.stats`, `statsmodels`, or `numpy` is the single most important reliability guarantee in the skill. This is correctly implemented as a non-negotiable guardrail, not a suggestion.

2. **Qualtrics N/A-coded-as-1 trap is named, mechanized, and elevated.** The callout explains *why* the error is consequential (artificially deflates mean, inflates group differences), not just *that* it exists. This is pedagogically sound and highly targeted to the actual user population (students using Qualtrics).

3. **Suppression effect warning is technically precise.** The trigger condition (near-zero bivariate r but significant in multiple regression) is correct, and the prescription (explicit discussion + theoretical justification) is appropriate. Many introductory-level tools ignore suppression entirely.

4. **Adjusted R² mandated alongside R² for small samples.** The n/k < 10 overfit warning and the n < 50 inflation note are both correct and practically useful in the target domain.

5. **Causal language ban for cross-sectional data.** The specific prohibited terms ("drives," "causes," "produces") and the approved substitutes are concrete and enforceable.

6. **Correct 95% CI interpretation required.** The PRESERVE contract locks in the frequentist confidence-procedure framing and explicitly bars the "95% probability the parameter is in this interval" misstatement. This is correct.

7. **Cook's D flagging at 4/n.** This is a widely cited rule-of-thumb heuristic, appropriate for a student-facing auditing tool.

8. **Effect sizes and CIs mandated alongside p-values.** The instruction to always report direction, magnitude, and effect size (not bare p-values) is aligned with APA Publication Manual 7th edition and the JARS quantitative standards.

9. **Underpowered work must be framed as exploratory/pilot.** This is the correct practical posture; it doesn't prohibit the work, it reframes it appropriately.

10. **Four-mode intake with explicit mode declaration.** Structurally sound: prevents the skill from silently running a full analysis when the user only wanted a critique, or vice versa.

---

## Weaknesses

### W1 — Normality test guidance is backwards and applied to the wrong object [MEANINGFUL]

**Location:** Step 3, item 2: "Shapiro-Wilk on residuals or the DV. If p < .05, note the violation and consider nonparametric alternatives or robust methods."

**Problem — testing the DV instead of residuals:** OLS regression and ANOVA require approximate normality of *residuals*, not of the raw DV. A heavily skewed DV can produce perfectly normal residuals after conditioning on predictors (e.g., a bounded count variable that is explained by a strong predictor). Conversely, a symmetric DV can have non-normal residuals. Testing the DV is the wrong target for regression/ANOVA. For t-tests, the correct object is residuals from the group means, equivalent to testing each group's distribution separately. The phrase "or the DV" is harmless for t-tests but is actively misleading for regression.

**Problem — mechanical "if p < .05 switch to nonparametric":** This is a widely criticized two-stage procedure (test → decide → analyze). It inflates Type I error and is known to perform *worse* than simply using the parametric test unconditionally in many simulation studies (see Rochon, Gondan & Kieser, 2012, *BMC Medical Research Methodology*; Zimmermann, 2004, *Psychological Methods*). The normality test is also power-dependent: at small n it fails to detect non-normality that matters; at large n it flags trivial deviations that do not affect test validity due to the CLT. The prescriptive "p < .05 → nonparametric" conflates statistical significance of the normality test with practical importance of the deviation.

**Problem — "consider nonparametric alternatives" conflated with "robust methods":** These are different strategies with different tradeoffs. Nonparametric tests (Mann-Whitney U, Kruskal-Wallis) trade off precision for distribution-freedom and test a different null hypothesis than their parametric counterparts (stochastic dominance / rank-sum, not mean difference). Robust methods (Huber M-estimation, Welch's t-test, HC3 standard errors, trimmed means) keep effect-size interpretability while relaxing distributional assumptions. The skill conflates them under a single recommendation.

**Fix (SKILL.md, Step 3, item 2):** Replace the current text with:

> **Normality of residuals** — For regression models, run Shapiro-Wilk on the model residuals (not the raw DV). For two-group comparisons, run it on each group separately. Interpret cautiously: at n < 30 the test has low power to detect non-normality; at n > 100 it flags trivial deviations that do not threaten validity. A formal p < .05 alone does not justify switching methods. Inspect Q-Q plots alongside the test statistic. If residuals show heavy-tailed distributions or severe skew that a Q-Q plot confirms, consider (a) robust standard errors (HC3 via `statsmodels`) for regression, (b) Welch's t-test (already the recommended default — see W2), or (c) rank-based alternatives if the research question is genuinely about ranks rather than means. Document the rationale for whichever path is chosen.

---

### W2 — No Welch-by-default prescription for t-tests and ANOVA [MEANINGFUL]

**Location:** Step 3, item 3: "Levene's test for group comparisons."

**Problem:** The skill prescribes Levene's test but does not state what to do with the result. The modern consensus (Delacre, Lakens & Leys, 2017, *International Review of Social Psychology*; Ruxton, 2006, *Behavioral Ecology*) is that Welch's t-test should be the *default* for two-group comparisons, not the fallback after Levene rejects. The equal-variance Student's t-test is a special case of Welch's and is never preferred when sample sizes are unequal. The same logic applies to one-way ANOVA: Welch's F (via `scipy.stats.f_oneway` with the Welch correction, or `pingouin.welch_anova`) should be the default, with the classical F test reserved for balanced designs with confirmed homoscedasticity.

The two-stage Levene → decide procedure has the same logical problem as W1: it makes the final test depend on an intermediate test, inflating Type I error.

**Fix (SKILL.md, Step 3, item 3):** Replace with:

> **Homogeneity of variance** — Use Welch's t-test by default for two-group comparisons (`scipy.stats.ttest_ind` with `equal_var=False`). For one-way ANOVA with unequal group sizes, use Welch's F. Run Levene's test and report it as a diagnostic check, but do not use a significant result as a trigger to switch tests post-hoc. Note when groups are severely unbalanced (ratio > 3:1) and when variance ratios exceed 3:1, as both compound sensitivity to heteroscedasticity.

---

### W3 — VIF > 5 threshold is under-specified and potentially too loose [MEANINGFUL]

**Location:** Step 3, item 4: "Flag VIF > 5."

**Problem:** VIF > 5 as the sole threshold gives an incomplete and sometimes misleading picture:

1. The VIF > 10 threshold (corresponding to R² among predictors > .90) is the other commonly cited value (Kutner et al., *Applied Linear Statistical Models*, 5th ed.). Flagging only at 5 without explaining the scale leaves the user uncertain how serious VIF = 6 is vs. VIF = 15.
2. VIF is a variable-level statistic. It does not capture collinearity structures where no single pair is highly correlated but a linear combination of three or more predictors is nearly collinear (multiway collinearity). Condition indices and variance decomposition proportions (via `numpy.linalg.cond` or `statsmodels` condition number) complement VIF.
3. More importantly, the skill says nothing about *what to do* when VIF is flagged. For a student-facing auditing tool, the actionable guidance matters.
4. VIF should be interpreted in context of the research goal: prediction vs. inference. High VIF inflates SEs (bad for inference), but if the goal is prediction with a stable predictor set, it may be tolerable.

**Fix (SKILL.md, Step 3, item 4):** Replace with:

> **Multicollinearity** — Compute VIF for every predictor. Treat VIF > 5 as a yellow flag (R² among predictors ≈ .80) and VIF > 10 as a red flag (R² among predictors > .90). Also inspect the model's condition number (`np.linalg.cond` on the design matrix); a condition number > 30 signals ill-conditioning even when no single VIF exceeds the threshold. When multicollinearity is flagged: report inflated SEs explicitly, do not interpret individual slope coefficients as substantively meaningful in isolation, and note that the model's overall fit (R², F) remains valid even when coefficients are unstable.

---

### W4 — Post-hoc power analysis is a discredited practice that the skill mandates [MEANINGFUL]

**Location:** Step 3, item 1: "Compute post-hoc power if the sample is small."

**Problem:** Post-hoc (observed, retrospective) power analysis is widely condemned in the methodological literature. The core problem is circular: post-hoc power is a deterministic function of the obtained p-value. When a test is non-significant (p > .05), post-hoc power will be low (< .50) *by mathematical necessity*, not as new information. Conversely, when a test is significant, post-hoc power is high. The analysis adds zero information beyond what the p-value already encodes. This was demonstrated formally by Hoenig & Heisey (2001, *The American Statistician*, "The Abuse of Power") and has been reinforced repeatedly (Lakens, 2021; Gelman & Carlin, 2014 on Type S/M errors).

Prescribing post-hoc power analysis in a skill designed to *protect users from methodological errors* is a significant problem: it gives students false confidence that they have performed an additional check, when they have not.

The correct alternatives are: (a) a priori power analysis for planning (requires a smallest-effect-size-of-interest, not the observed effect); (b) precision analysis via CIs, showing the range of effects consistent with the data; (c) sensitivity power analysis, asking "what is the smallest effect this sample could have detected at 80% power?"

**Fix (SKILL.md, Step 3, item 1):** Replace the post-hoc power sentence:

> Compute post-hoc power if the sample is small.

with:

> If n is small (< 50 per group or < 100 overall), run a sensitivity power analysis: what is the smallest effect size this sample could detect at 80% power (`statsmodels.stats.power`)? Report this as the detection threshold. Do not compute observed/post-hoc power — it is a mathematical tautology of the obtained p-value and adds no new information (Hoenig & Heisey, 2001).

---

### W5 — 10:1 observations-per-predictor rule stated as a hard minimum without caveats [MEANINGFUL]

**Location:** Step 3, item 1: "running regression, check observations-per-predictor ratio (minimum 10:1, ideally 20:1)"

**Problem:** The 10:1 rule-of-thumb originates from simulation literature (Harris, 1985; Tabachnick & Fidell) but is widely misapplied:

1. The rule depends heavily on effect size, predictor intercorrelations, and the R² of the model. With large true effects, 5:1 can be sufficient. With tiny effects and high collinearity, even 50:1 may be inadequate.
2. More modern guidance (Austin & Steyerberg, 2015; Vittinghoff & McCulloch, 2007) suggests the critical quantity is events-per-variable (EPV) for logistic/survival models, which differs from the n:k ratio in OLS.
3. Stating "minimum 10:1" as a universal floor suggests that meeting the ratio guarantees adequacy, which it does not. It is a rough heuristic, not a validated criterion.
4. The skill correctly pairs this with the n/k < 10 warning for R² inflation, but the framing creates the false impression that 10:1 is a statistical law rather than a rough guide.

**Fix (SKILL.md, Step 3, item 1):** Add a qualifier:

> Observations-per-predictor ratio: as a rough heuristic, aim for ≥ 10:1 (minimum) and ≥ 20:1 (preferred), but recognize this is design-context-dependent — large true effects and uncorrelated predictors can tolerate lower ratios, while tiny effects and collinear predictors require higher ones. Flag violations as a warning, not as a definitive disqualifier.

---

### W6 — Shapiro-Wilk guidance does not specify sample-size limits of the test itself [MEANINGFUL]

**Location:** Step 3, item 2 (also W1).

**Problem (orthogonal to W1):** `scipy.stats.shapiro` is undefined for n > 5000 in SciPy's implementation (it raises a warning and returns unreliable results). At n > 2000 practically, the test detects trivially small deviations from normality that have no bearing on test validity. The skill does not mention this boundary at all, meaning a user with a large survey dataset (n = 3,000 is common in Qualtrics studies) may blindly apply Shapiro-Wilk and get a uniformly significant result regardless of actual distributional shape.

**Fix (SKILL.md, Step 3, item 2 — part of the revised text in W1's fix):** Add:

> For n > 2,000, Shapiro-Wilk reliably rejects even trivially non-normal distributions — use Q-Q plots and skewness/kurtosis statistics instead.

---

### W7 — No Cook's D interpretation guidance beyond flagging; 4/n threshold lacks stated caveats [NITPICK]

**Location:** Step 3, item 5: "Cook's Distance. Report any cases with D > 4/n."

**Problem:** The 4/n threshold is a reasonable heuristic (Bollen & Jackman, 1985), but the skill prescribes only flagging, not interpretation or remediation. A Cook's D > 4/n case is not automatically problematic — it is a data point that warrants *investigation*. Common situations include legitimately extreme observations that should not be removed, data-entry errors that should be corrected, and structural outliers requiring subgroup analysis. The skill's pitfall #8 (influential observations unreported) correctly prioritizes detection; the corresponding positive instruction should guide action, not just detection.

**Fix (SKILL.md, Step 3, item 5):** Add one sentence:

> For flagged cases, check whether the influence is due to extreme X values (leverage), extreme residuals, or both. Do not delete influential cases without theoretical justification; instead, run the analysis with and without flagged cases and report any differences.

---

## Gaps

### G1 — No multiple-comparison correction guidance [MEANINGFUL]

**What is missing:** The skill is silent on family-wise error rate (FWER) and false discovery rate (FDR) control. In the typical survey research use-case the skill targets, researchers routinely run multiple correlated tests (e.g., regressing a DV on 6 predictors and reporting all 6 p-values, or running t-tests across 8 demographic subgroups). Without guidance on Bonferroni, Holm, Benjamini-Hochberg, or even a conservative "note that multiple tests inflate the Type I error rate," the skill actively enables one of the most common forms of p-hacking.

The pitfalls checklist has no entry for multiple comparisons. The workflow has no step that asks "how many tests are being run?" This is a serious omission for an auditor skill.

**Fix (SKILL.md):** Add to the Pitfalls checklist (item 11):

> | 11 | **Uncorrected multiple comparisons** | Count how many tests are being run on the same dataset. If > 1, report whether and how the Type I error rate is controlled (Holm correction for FWER, Benjamini-Hochberg for FDR). At minimum, flag the inflated error rate explicitly. |

Add to Step 3 (assumption checks):

> **Multiple comparisons** — Count the total number of significance tests being run. If running k > 1 tests, either (a) apply Holm correction (`statsmodels.stats.multitest.multipletests` with `method='holm'`), (b) use Benjamini-Hochberg for exploratory work (`method='fdr_bh'`), or (c) explicitly acknowledge the inflated FWER in the limitations section and treat results as hypothesis-generating.

---

### G2 — No guidance on Welch's ANOVA for multi-group comparisons [MEANINGFUL]

**What is missing:** The skill mentions Levene's test for group comparisons but never names the appropriate test when groups are unbalanced or heteroscedastic for more than two groups. Welch's one-way ANOVA (`scipy.stats.f_oneway` does *not* implement this; `pingouin.welch_anova` or `statsmodels` is needed) is the standard recommendation for unbalanced ANOVA. This gap means a user following the skill could run classical one-way ANOVA on unequal groups without realizing the test's sensitivity to variance heterogeneity.

**Fix (SKILL.md, Step 3 and Step 4 / references/test-selection.md):** Add to the Welch's t-test guidance in W2's fix: extend to one-way ANOVA with a note that `pingouin.welch_anova` is the correct implementation.

---

### G3 — Missing-data handling is limited to detection (Step 1) [MEANINGFUL]

**What is missing:** Step 1 correctly instructs the agent to count missing values and identify how missingness is encoded. But the skill contains no guidance on:

1. Distinguishing MCAR, MAR, and MNAR (the missing-data mechanism classification of Rubin, 1976), which determines whether listwise deletion is defensible.
2. The conditions under which listwise deletion is valid (only MCAR, and only when the fraction missing is small).
3. Alternatives: mean imputation (biases SEs — generally inadvisable), multiple imputation via chained equations (MICE, available in `scikit-learn` and `statsmodels`), or sensitivity analysis.
4. Step 4 mentions "sample size used in that specific test (which may differ from total N if there is listwise deletion)" — this is good as a reporting reminder, but it implies listwise deletion is always acceptable without any analysis.

In student survey research, item non-response and Qualtrics survey-flow skips create complex missing patterns that are often not MCAR. Treating missing data as a counting exercise (Step 1) without mechanism analysis is a meaningful methodological gap.

**Fix (SKILL.md, Step 1 — missing data item, and Step 3):** Add to Step 1 item 4:

> For variables with > 5% missingness, test whether missingness is associated with observed variables (MCAR test via `statsmodels.stats.missing.MissingDataMixin` or by regressing a missingness indicator on observed predictors). If missingness is patterned (MAR or MNAR), listwise deletion produces biased estimates; note this limitation and consider multiple imputation or at minimum a sensitivity analysis comparing complete-case results to those using a simple imputation approach.

---

### G4 — No guidance on ordinal / Likert scale treatment [MEANINGFUL]

**What is missing:** The skill's primary audience uses Likert-scale survey data, yet the skill contains no guidance on when Likert items can be treated as interval (permitting means and OLS) versus when they should be treated as ordinal (requiring ordinal regression, polychoric correlations, or nonparametric summaries). The working assumption throughout SKILL.md appears to be that all variables are continuous, which is technically incorrect for 5-point or 7-point Likert items.

The debate is not purely academic: treating a bounded 5-point scale as continuous inflates apparent normality violations (the DV can never be truly normally distributed), distorts OLS coefficient interpretation at floor and ceiling values, and affects composite reliability estimates.

The dominant practical guidance (Norman, 2010, *Advances in Health Sciences Education*; Carifio & Perla, 2008) is that aggregated Likert scales (sum/mean of ≥ 4 items) can usually be treated as interval for parametric tests, while single Likert items require more caution. The skill constructs composites in Step 2 but never articulates this rationale.

**Fix (SKILL.md, Step 2 or a new section in references/test-selection.md):** Add:

> **Likert scale treatment:** Single Likert items are ordinal. For single-item analyses, use ordinal logistic regression, Spearman correlation, or Mann-Whitney U rather than OLS/Pearson. Multi-item composites (mean or sum of ≥ 4 items from the same construct) can generally be treated as interval for parametric tests, as the aggregation tends toward approximate normality by the CLT. Document the number of items per composite and the rationale for treating the composite as interval if doing so.

---

### G5 — Internal consistency: alpha reported but omega not mentioned [MEANINGFUL]

**What is missing:** Step 2 and pitfall #9 reference Cronbach's α, but the skill does not mention McDonald's omega (ω) as the preferred reliability estimate. Cronbach's α is a lower bound on reliability and systematically underestimates true reliability when tau-equivalence (equal factor loadings) does not hold — which is routinely violated in Likert-scale surveys. The APA Publication Manual 7th edition and JARS-Quant (Appelbaum et al., 2018, *American Psychologist*) now recommend reporting ω alongside or instead of α.

`pingouin.cronbach_alpha` computes α; `pingouin.reliability` or `factor_analyzer` can compute ω. Both are available in Python.

**Fix (SKILL.md, pitfall #9 and Step 2):** Add to pitfall #9:

> Also compute McDonald's omega (ω) alongside Cronbach's α. Alpha assumes tau-equivalence (equal item loadings); when this is violated — which is common — alpha underestimates reliability. Use `pingouin` for both.

---

### G6 — Effect size confidence intervals are listed as "where applicable" but never specified [MEANINGFUL]

**What is missing:** Step 4 requires reporting "Confidence interval where applicable" but gives no guidance on *which* effect sizes have analytically or bootstrap-available CIs, or how to compute them:

- Cohen's d CIs: available via noncentral t-distribution (implemented in `pingouin.ttest`)
- η² / partial η² CIs: available via noncentral F (available in `pingouin.anova`)
- R² CIs: bootstrapped via `statsmodels` or `scipy.stats` — not trivial
- Pearson r CIs: Fisher z transformation — trivially available in `scipy.stats.pearsonr` (Python 3.12+)

Omitting CIs on effect sizes is a common student reporting gap; the skill should be specific enough to prompt their computation.

**Fix (SKILL.md, Step 4):** Add a note after the effect-size bullet:

> Effect-size confidence intervals are required, not optional: Cohen's d (via `pingouin.ttest`'s CI output), η² (via `pingouin.anova`), Pearson r (via Fisher-z: `scipy.stats.pearsonr` returns a `PearsonRResult` with `.confidence_interval()` in Python ≥ 3.12), and R² (bootstrap). Reporting only the point estimate of an effect size while suppressing its CI gives a false impression of precision.

---

### G7 — No guidance on chi-squared assumptions and alternatives [NITPICK]

**What is missing:** The skill description mentions chi-squared in its trigger list, and chi-squared is a standard test in survey research (cross-tabulation of categorical variables). But Step 3's assumption checks make no mention of chi-squared expected-cell-frequency requirements (expected frequency ≥ 5 in ≥ 80% of cells; no cell with expected frequency < 1). When these are violated, Fisher's exact test (for 2×2) or the Freeman-Tukey statistic should be used. This is a known source of invalid test statistics in student research.

**Fix (SKILL.md, Step 3 or references/test-selection.md):** Add:

> **Chi-squared assumptions:** Before running a chi-squared test of independence, verify that ≥ 80% of expected cell frequencies exceed 5 and no cell has an expected frequency < 1 (`scipy.stats.chi2_contingency` returns expected frequencies). If violated, use Fisher's exact test for 2×2 tables (`scipy.stats.fisher_exact`) or collapse sparse categories if theoretically justified.

---

### G8 — Mediation analysis guidance is absent despite being in the skill trigger list [NITPICK]

**What is missing:** The frontmatter trigger list includes "mediation" as an explicit use-case, and Step 2 mentions mediators. However, the skill body contains no guidance on mediation analysis methods:

- Baron & Kenny's causal-steps approach is widely known to be underpowered (Preacher & Hayes, 2004)
- Bootstrap-based indirect effect CIs (Hayes' PROCESS, available in Python via `pingouin` or custom bootstrapping) are the current standard
- Sobel test has known problems with non-normality of the ab product
- Single-item mediators carry substantial measurement error that inflates attenuation of indirect effects

This gap means the agent could use an outdated or underpowered method for mediation if it fills the gap from training data (likely Baron & Kenny or Sobel test).

**Fix (SKILL.md, Step 4 or references/test-selection.md):** Add a mediation subsection:

> **Mediation:** Use bootstrap-based indirect effect estimation (5,000 bootstrap resamples). The Sobel test assumes the ab product is normally distributed, which is violated when a or b paths are small; do not use it as the primary test. Baron & Kenny's causal-steps method is underpowered and does not provide a CI for the indirect effect; use it only to contextualize the pattern of paths. Report: a path, b path, c path (total effect), c' path (direct effect), indirect effect ab with 95% bootstrap CI. If the CI for ab excludes zero, conclude mediation is present.

---

## Summary Table

| ID | Category | Severity | File |
|----|----------|----------|------|
| W1 | Normality test: wrong target (DV vs residuals); mechanical p < .05 → nonparametric rule | MEANINGFUL | SKILL.md |
| W2 | No Welch-by-default for t-tests and ANOVA | MEANINGFUL | SKILL.md |
| W3 | VIF > 5 only; no condition index; no actionable guidance | MEANINGFUL | SKILL.md |
| W4 | Post-hoc power mandated — discredited practice | MEANINGFUL | SKILL.md |
| W5 | 10:1 EPV rule stated as hard minimum without caveats | MEANINGFUL | SKILL.md |
| W6 | Shapiro-Wilk n > 2000 breakdown not mentioned | MEANINGFUL | SKILL.md |
| W7 | Cook's D: flagging but no investigation/remediation guidance | NITPICK | SKILL.md |
| G1 | No multiple-comparison correction guidance | MEANINGFUL | SKILL.md |
| G2 | No Welch's one-way ANOVA coverage | MEANINGFUL | SKILL.md |
| G3 | Missing-data mechanism (MCAR/MAR/MNAR) not addressed | MEANINGFUL | SKILL.md |
| G4 | No Likert/ordinal treatment guidance | MEANINGFUL | SKILL.md |
| G5 | Only Cronbach's α; McDonald's ω absent | MEANINGFUL | SKILL.md |
| G6 | Effect-size CIs required but never specified how to compute | MEANINGFUL | SKILL.md |
| G7 | Chi-squared expected-cell-frequency check absent | NITPICK | SKILL.md |
| G8 | Mediation guidance absent despite being a trigger use-case | NITPICK | SKILL.md |
