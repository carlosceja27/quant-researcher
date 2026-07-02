# Test Selection Decision Tree

Reference for SKILL.md Step 3. Walk this tree before writing any analysis code.
State the test-selection rationale (outcome type, design, assumptions) in a comment
block at the top of your analysis script before running anything.

---

## Step 1 — Identify outcome type

```
What is the dependent variable?
│
├── Continuous (interval/ratio, no hard floor/ceiling)
│   └── → proceed to Section 2 (design branch)
│
├── Ordinal / single Likert item (bounded, ranked categories)
│   └── → Section 5 (Ordinal branch)
│
├── Count (non-negative integer, e.g., number of visits)
│   └── → Section 6 (Count branch)
│
├── Binary (0/1, yes/no, event/no-event)
│   └── → logistic regression (statsmodels.formula.api.logit)
│       Report odds ratios with 95% CIs. Note: OR ≠ risk ratio;
│       OR overstates risk when prevalence > ~10%.
│
└── Nominal (unordered categories, k > 2)
    └── → multinomial logistic regression (statsmodels MNLogit)
        or chi-squared / Fisher's exact for cross-tabulation
        (see Section 7 for chi-squared pre-conditions)
```

---

## Section 2 — Continuous DV: design branch

```
How many groups / time points?
│
├── 2 independent groups
│   └── → Section 3a (Two-group comparison)
│
├── > 2 independent groups
│   └── → Section 3b (Multi-group comparison)
│
├── 2 related measures (same subjects, pre-post or matched)
│   └── → Section 4a (Within-subjects: two levels)
│
└── > 2 repeated measures or mixed design
    └── → Section 4b (Repeated-measures / mixed)
```

---

## Section 3a — Two-group comparison (continuous DV)

**Default: Welch's t-test (always).**

- `scipy.stats.ttest_ind(a, b, equal_var=False)` — Welch's t.
- Levene's test (`scipy.stats.levene`) is a diagnostic to *report*, not a
  gate for switching tests. Report it. Do not let its result determine
  which t-test you run.
- Why Welch by default: Student's t is a special case of Welch's. Welch
  controls Type I error when variances or n differ; it loses < 1% power
  when variances happen to be equal. The two-step Levene → decide procedure
  inflates Type I error unpredictably (Delacre et al., 2017).
- Effect size: Cohen's d (pooled-SD denominator for balanced designs;
  Welch-consistent/unpooled denominator when groups are unbalanced — see
  Section 8). Report with 95% CI via `pingouin.compute_esci(stat=d, nx, ny)`
  — the `CI95` column of `pingouin.ttest()` is the mean-difference CI, not
  the CI on d.

**Heavy tails or confirmed outliers → Yuen's trimmed-means t-test.**

- 20% symmetric trimming on each tail. Use when Q-Q plots show heavy tails
  that are not a few isolated cases. Note: trimming changes the estimand —
  the trimmed-mean difference, not the full-mean difference.
- Not uniformly superior to Welch; may discard real signal with asymmetric
  distributions (brief-methods-depth §1).

**When variances and shapes differ and research question is about rank order
or stochastic dominance → Mann-Whitney U.**

- `scipy.stats.mannwhitneyu(a, b, alternative='two-sided')`.
- **Mann-Whitney tests whether one distribution is stochastically greater
  than the other — it does NOT test means, and it does NOT test medians
  unless both distributions have the same shape.** With unequal variances,
  Mann-Whitney can reject for dispersion differences alone, making the result
  ambiguous as a location test.
- Use Mann-Whitney when the research question is genuinely about ranks/
  dominance, not as a normality-violation escape hatch for a means question.

---

## Section 3b — Multi-group comparison (continuous DV)

**Default: Welch's one-way ANOVA.**

- `pingouin.welch_anova(data, dv, between)` — returns F, fractional dfs,
  p, and partial η² (`np2`, point estimate; bootstrap for a CI).
- Classical one-way ANOVA (`scipy.stats.f_oneway`) assumes equal variances
  and equal-ish n; prefer Welch when groups are unbalanced or SD ratios > 1.5.
- Post-hoc pairwise tests: use Holm-corrected Welch t-tests
  (`pingouin.pairwise_tests` with `padjust='holm'`).
- When variance-equality is clearly satisfied (balanced design, Levene
  p > .20): classical ANOVA is fine; still report effect size η² or ω².
- Rank-based alternative: Kruskal-Wallis (`scipy.stats.kruskal`) — same
  stochastic-dominance caveat as Mann-Whitney; use when DV is ordinal or
  heavily bounded.

**Multiple comparisons inside ANOVA families:** count all post-hoc
pairwise tests and all planned contrasts as a family. Apply Holm (FWER) for
pre-specified contrasts; BH-FDR for exploratory post-hoc sets.

---

## Section 4a — Within-subjects: two levels (paired / repeated)

**Paired t-test:** `scipy.stats.ttest_rel(before, after)`.

- Appropriate for matched pairs or pre-post on same individuals.
- Effect size: Cohen's d for repeated measures (use the SD of difference
  scores as denominator, or report both paired-d and the between-conditions
  d for comparability).
- Assumption: difference scores approximately normal. Check with Shapiro-Wilk
  on the difference scores; for n > ~40, CLT applies.

---

## Section 4b — Repeated-measures ANOVA / mixed designs

**RM-ANOVA via pingouin (behavior verified on 0.6.1):**

```python
pingouin.rm_anova(data, dv, within, subject, correction=True, detailed=True)
```

Returns F, dfs, uncorrected p, GG-corrected p (`p_GG_corr`), generalized η²
(`ng2`, the default — pass `effsize='np2'` for partial η²), epsilon (`eps`),
and Mauchly's test (`W_spher`, `p_spher`) when `correction=True`.

**Two within-levels only → use a paired t-test instead** (`pingouin.ttest(x,
y, paired=True)`): sphericity is undefined at k = 2, the paired t is exactly
equivalent, and `rm_anova` errors on 2-level designs under pingouin 0.6.1.

**Sphericity (Mauchly's W):** If Mauchly p < .05, report the GG-corrected p.
The GG correction is conservative; HF is less conservative and preferred when
ε > 0.75 — pingouin outputs only the GG-corrected p, so compute HF in R
(`afex`) or JASP if you need it.
Report: "Sphericity was violated (Mauchly's W = x, p = y); degrees of
freedom were corrected using the Greenhouse-Geisser correction (ε = z)."

**Mixed (between × within) ANOVA:**

```python
pingouin.mixed_anova(data, dv, within, between, subject)
```

Reports partial η² (`np2`) and ε for each effect. Apply GG correction to
within-subjects effects if sphericity is violated.

**Complex random structures → R or Python wrappers:**

When the design has crossed random effects (e.g., subjects rated multiple
items, items were rated by multiple subjects), or when the outcome is
non-normal (binary, count), `statsmodels.MixedLM` is insufficient:

- `statsmodels.MixedLM`: random intercepts and slopes, nested (not crossed)
  only; no GLMM; no sandwich SEs for mixed models.
- R `lme4` / `afex::mixed()` with Kenward-Roger df: handles crossed random
  effects and complex structures; `afex` provides p-values with KR correction.
- R `brms`: Bayesian multilevel models via Stan — use when frequentist
  convergence fails or when priors help with sparse data.

---

## Section 5 — Ordinal / Likert branch

**Single Likert item (5 or 7 points):** treat as ordinal.

- Comparison of two groups: Mann-Whitney U (stochastic dominance; same
  caveat as above — not a median test unless shapes are equal).
- Correlation with another ordinal variable: Spearman's ρ
  (`scipy.stats.spearmanr`).
- Regression with predictors: ordinal logistic regression via
  `statsmodels.miscmodels.ordinal_model.OrderedModel(y, X, distr='logit')` —
  returns proportional-odds coefficients; check the proportional-odds
  assumption.

**Multi-item composite (≥ 4 items from same construct):** may be treated as
interval for parametric tests. The aggregation toward normality via CLT
justifies this in most applied social-science contexts (audit-statistical-
correctness G4; Norman, 2010). Document the item count and rationale.

**Reliability for ordinal composites:**
- Cronbach's α with 95% CI: `pingouin.cronbach_alpha(data[items])`
  returns (α, CI). pingouin is actively developed; cross-check for
  high-stakes outputs (brief-tooling §3).
- McDonald's ω: no validated Python path as of 2026-07. Use R `psych::omega()`
  or JASP/jamovi (both report ω by default). Reporting only α is increasingly
  insufficient for JARS-Quant journals.

---

## Section 6 — Count DV branch

**Start with Poisson; check dispersion; escalate if needed.**

```
Fit Poisson (statsmodels.formula.api.glm with family=sm.families.Poisson())
│
└── Check overdispersion: model.pearson_chi2 / model.df_resid
    │
    ├── ≈ 1.0 (within ~1.0–1.5): adequate fit → report Poisson
    │
    ├── > 1.5: overdispersed → switch to Negative Binomial
    │   (statsmodels GLMNegativeBinomial or glm with NegativeBinomial family)
    │   Variance in NB adds a free α dispersion parameter; Poisson is
    │   special case (α → 0).
    │
    └── Excess zeros beyond what Poisson/NB predicts:
        Check zero count vs. predicted zero count.
        If substantially more observed zeros → consider zero-inflated
        Poisson (statsmodels.discrete.ZeroInflatedPoisson) or hurdle model.
```

Report: incidence-rate ratios (IRR = exp(β)) with 95% CIs, not raw
coefficients. Check standardized deviance residuals (most should be ±2).

---

## Section 7 — Chi-squared / Fisher's exact (categorical × categorical)

**Pre-conditions for chi-squared test of independence:**

- ≥ 80% of expected cell counts ≥ 5.
- No expected cell count < 1.
- Check: `scipy.stats.chi2_contingency(table)` returns a result object with
  `.statistic` (χ²), `.pvalue`, `.dof`, and `.expected_freq` — inspect
  `.expected_freq` for the cell-count conditions above.

```
All conditions met → report χ²(df, N = n) = x, p = y, Cramér's V
One or more cells < 1, or < 80% cells ≥ 5:
  ├── 2×2 table → Fisher's exact: scipy.stats.fisher_exact(table)
  └── Larger table → collapse theoretically justified sparse categories,
      then re-check; if collapse is not defensible, report limitation
```

Effect size for chi-squared: Cramér's V (see effect-sizes-and-power.md,
Section 4). Report V with 95% CI.

---

## Section 8 — Assumption-violation triage table

When an assumption check returns a violation, use this table to decide
what to do. Do not auto-switch to nonparametric tests on a single
p < .05 from Shapiro-Wilk.

| Assumption violated | Condition | Recommended action | Interpretation change? |
|---|---|---|---|
| Non-normality (residuals) | Mild, n > 40 | CLT applies; report Q-Q and proceed | None |
| Non-normality (residuals) | Severe (heavy tails), any n | HC3 robust SEs for regression; Welch's t for group comparison | Coefficients unchanged; SEs wider |
| Non-normality (residuals) | Severe skew, small n | Trimmed-means (Yuen) for two groups; consider log or sqrt transform for regression | Estimand shifts to trimmed mean |
| Heteroscedasticity (OLS) | Any n | HC3 robust SEs: `result.get_robustcov_results(cov_type='HC3')` | SEs change; coefficients unchanged |
| Heteroscedasticity (groups) | Two groups | Welch's t (already default) | None if already using Welch |
| Non-sphericity (RM-ANOVA) | ε < 1 | Greenhouse-Geisser or Huynh-Feldt df correction | df and p change; F unchanged |
| Influential observations | Cook's D > 4/n | Refit with and without; report both; investigate source | May change coefficients substantially |
| High leverage | Hat > 2(k+1)/n | Same as Cook's D; check if leverage is in X-space extreme | May affect specific coefficients |
| Multicollinearity (VIF > 5) | Yellow flag | Report inflated SEs; do not interpret individual slopes as substantive | Coefficients unreliable individually |
| Multicollinearity (VIF > 10) | Red flag | Same + note model condition number > 30 | Coefficients unstable |
| Chi-squared cells < 5 | < 80% ≥ 5 | Fisher's exact (2×2) or collapse categories | Test statistic changes |
| Clustering / nesting | ICC > 0.05, clusters > 5 obs | Mixed model or cluster-robust SEs | SEs larger; coefficients same |

**Never use "p(Shapiro-Wilk) < .05" alone as a switch trigger.** Shapiro-Wilk
has low power at n < 30 (misses real non-normality) and rejects trivially at
n > 200 (flags irrelevant deviations). At n > 2,000, use Q-Q plots and
skewness/kurtosis only — Shapiro-Wilk is unreliable (SciPy warns; audit-
statistical-correctness W1/W6).

---

## Section 9 — Robust toolbox

Use these when standard OLS/t assumptions are clearly violated.

**HC3 robust standard errors (regression):**

```python
result = ols_model.fit()
robust = result.get_robustcov_results(cov_type='HC3')
```

HC3 applies a jackknife-like leverage adjustment; valid at n ≥ ~25.
Efficiency loss when homoscedasticity holds is ~5%. Cost of ignoring
heteroscedasticity: invalid inference. HC3 is the default for all OLS
on observational data (brief-methods-depth §6; Long & Ervin, 2000).

HC3 fixes inference; it does not fix a misspecified conditional mean.
Inspect residual plots and added-variable plots before concluding
"HC3 solves it."

**Cluster-robust SEs (clustered data):**

```python
result.get_robustcov_results(cov_type='cluster', groups=data['cluster_id'])
```

Use when ICC > 0.05 and clusters are identifiable in the data (see below).

**Trimmed means (Yuen's t-test):**

Use 20% trimming for heavy-tailed distributions confirmed by Q-Q plot.
No maintained full Yuen implementation exists in scipy, statsmodels, or
pingouin as of 2026-07: use R `WRS2::yuen`, or construct it manually —
trimmed means via `scipy.stats.trim_mean` with a winsorized-variance
standard error. Report clearly that the estimand is the trimmed mean,
not the full mean.

**Bootstrap CIs (percentile vs BCa):**

Use when no closed-form CI exists for the statistic of interest (e.g., R²,
indirect effects in mediation, custom effect sizes).

- **B ≥ 5,000** for final reported CIs. B = 1,000 is a minimum; B = 10,000
  for narrow intervals or publication-level precision.
- **Percentile interval:** report the 2.5th and 97.5th percentiles of the
  bootstrap distribution. Adequate for most social-science applications.
- **BCa (bias-corrected and accelerated):** theoretically second-order
  accurate. However, simulation evidence is mixed: BCa can underperform
  percentile in small samples (Pustejovsky, 2025; Justus et al., 2024;
  PMC6797821, 2019). Use BCa when explicitly required by a method's
  documentation; otherwise percentile is defensible and more stable.
- Whichever method you use, report it explicitly: "95% percentile bootstrap
  CI (B = 5,000, seed = [seed])".
- Bootstrap cannot fix a biased estimator — it only propagates the
  distribution of that estimator. Fix the model first.
- Seed and `np.random.default_rng(seed)` are required for reproducibility;
  print the seed in output.

---

## Section 10 — Clustering / ICC guidance

**Design-effect formula:** DEFF = 1 + (m − 1) × ICC, where m = mean cluster
size. Even ICC = 0.05 with m = 20 gives DEFF = 1.95 — nearly doubling
effective variance. The decision is about ICC × m, not ICC alone.

**Practical screen:**

```
Compute ICC for the outcome variable:
  pingouin.intraclass_corr(data, targets='subject', raters='cluster', ratings='outcome')
  OR null-model MixedLM: proportion of between-cluster variance

  ICC > 0.05 AND mean cluster size > 5?
  │
  ├── YES → mixed model (statsmodels MixedLM for nested random effects)
  │         OR cluster-robust SEs for OLS if MLM is over-specified
  │
  └── NO  → single-level OLS acceptable; note ICC value in report
```

**statsmodels MixedLM limitations (as of 2026-07):**

- Handles nested random effects only. No crossed random effects.
- No GLMM (no logistic/Poisson with random effects in stable release).
- No sandwich SEs for mixed models.
- Syntax: `smf.mixedlm("outcome ~ pred", data, groups=data["cluster_id"]).fit()`

**When to escalate to R:**

- Crossed random effects → R `lme4::lmer()` or `lme4::glmer()`
- Mixed model with p-values → R `afex::mixed()` (Kenward-Roger df)
- Bayesian MLM → R `brms` (via Stan)

---

## Section 11 — Missing-data decision tree

Run this after Step 1 (missingness audit). Three tiers:

```
What fraction of cases have missing data on key variables?
│
├── < 5% missing AND MCAR plausible
│   └── Listwise deletion acceptable. Mandatory note:
│       "Complete-case analysis was used (n_complete / n_total);
│        results may not generalise if missingness is systematic."
│       Report n used in each test.
│
├── 5–30% missing, MAR plausible (observed predictors explain missingness)
│   └── Multiple imputation:
│       Python: statsmodels.imputation.mice (MICE; m ≥ 20 imputed datasets)
│       R:      mice::mice (more mature; pooling via pool())
│       m ≥ 20 (older m = 5 guideline is now considered insufficient
│               when fraction missing > 5–10%; brief-methods-depth §8).
│       Pool results using Rubin's Rules.
│       For mediation/SEM with MAR: FIML (lavaan in R; semopy in Python
│       for structural models) is more efficient than MI at large n.
│       Note: PROCESS macro uses listwise deletion; do not use PROCESS
│       when meaningful missingness exists (brief-methods-depth §8).
│       Note: Bootstrap + FIML inflates Type I error in small-n/small-effect
│       conditions; prefer Monte Carlo CI + MI for mediation (Pesigan &
│       Cheung, 2023).
│
└── > 30% missing, OR MNAR suspected (missingness depends on the missing
    values themselves, e.g., income items missing for high earners)
    └── Flag as major limitation. Sensitivity analysis required:
        (a) report complete-case results;
        (b) report pattern-mixture model or worst-case imputation results;
        (c) explicitly state that conclusions may not hold if MNAR.
```

**Little's MCAR test:**

- Tests whether missingness is completely random across all variables jointly.
- R-native: `naniar::mcar_test()` or `mcar.test()` from the `naniar` package.
- No maintained Python implementation as of 2026-07.
- **A non-significant Little's test cannot prove MCAR** — it only fails to
  reject it. The test has limited power in small samples.
- Fallback in Python: regress a binary missingness indicator (1 = missing,
  0 = observed) on all observed predictors; a significant predictor of
  missingness suggests MAR or MNAR, not MCAR.

---

## Section 12 — Mediation path

**Use when:** testing whether an independent variable (X) affects a dependent
variable (Y) through a proposed mechanism (M).

**Method: bootstrap indirect effects. Do not use Baron-Kenny causal steps or
the Sobel test.**

- Baron-Kenny requires a significant X→Y total effect before testing
  mediation — this is incorrect; indirect effects can be significant even
  when the total effect is not (inconsistent mediation).
- Sobel test assumes the ab product is normally distributed; this assumption
  routinely fails, especially with small a or b paths.
- Bootstrap the indirect effect (a × b) directly.

**pingouin implementation (continuous DV only):**

```python
med = pingouin.mediation_analysis(
    data=df, x='X', m='M', y='Y',
    n_boot=5000, seed=42
)
```

Returns: a path, b path, direct effect (c'), total effect (c), indirect
effect (a×b), 95% bootstrap CI for indirect effect.

**pingouin limitations:**

- Continuous outcomes only. Binary or ordinal DV: use R `mediation` package
  or R PROCESS (Hayes).
- Moderated mediation (X×W → M → Y): pingouin does not support moderation.
  Use R PROCESS (Model 7, 8, 14, 58...) or R `mediation::mediationMSM`.
- Bootstrap p-value for indirect effect in pingouin "should be interpreted
  with caution" (not conditioned on true null; seed-dependent).
- Always double-check pingouin results: "still under heavy development and
  there are likely hidden bugs" (Vallat, brief-tooling §3).

**B ≥ 5,000** for reported CIs. B = 10,000 for narrow or publication-quality
intervals. Set `np.random.default_rng(seed)` and print seed.

**Required caveat (cross-sectional data):**

> "Mediation was estimated using bootstrap indirect effects (B = 5,000).
> All variables were measured cross-sectionally; temporal precedence cannot
> be established. The indirect effect should be interpreted as a preliminary
> association-based estimate, not a causal mediation pathway. Longitudinal
> data with at least three waves would be required to support causal
> mediation inference."

See brief-methods-depth §9; PMC4833088; PMC10368791.

---

## Section 13 — Covariate roles (confounder / mediator / collider)

Before including any control variable, classify it:

| Role | Definition | Action |
|---|---|---|
| **Confounder** | Common cause of X and Y; measured before X. | Adjust for it (include in model). Not adjusting biases the X→Y estimate. |
| **Mediator** | On the causal path from X to Y (X → M → Y). | Do NOT include when estimating the total effect of X on Y. Include only when estimating the direct effect. |
| **Collider** | Caused by both X and Y (X → C ← Y). | NEVER adjust for it. Conditioning on a collider opens a spurious backdoor path between X and Y. |

**Practical check:** For each covariate, ask "Is this variable a cause of X,
a cause of Y, or a consequence of both X and Y?" Draw (or sketch) the DAG
before deciding.

"Adjusting for everything available" is not conservative — it can increase
bias by conditioning on colliders (Rohrer, 2024; brief-methods-depth §7).

Report the classification of each covariate in the Methods / Data Analysis
section.

---

## Section 14 — Bayesian pointer

This skill is frequentist-first. Use Bayesian methods as a complement, not
a replacement, when:

- A result is borderline (p = .04–.06) or is an important null (p > .20)
  and you want to quantify evidence for or against H0.
- BF10 > 3: positive evidence for H1. BF01 > 3: positive evidence for H0.
  BF between 1/3 and 3: inconclusive — do not interpret either way.
- Report BF10 alongside p-value, the prior used (default: Jeffreys-Zellner-
  Siow Cauchy scale r = 0.707 for t-tests), and note "interpretation depends
  on prior specification."
- Available in JASP 0.19.3 (GUI) or R `BayesFactor` package.
- `pingouin.ttest()` returns BF10 for two-sample and paired t-tests.
- Do not replace NHST with BF; report both and note divergence. Avoid
  posterior-odds language (Tendeiro et al., 2024; Keysers et al., 2020;
  brief-methods-depth §3).

---

## Key sources

1. Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test instead of Student's t-test. *International Review of Social Psychology, 30*(1), 92–101. https://rips-irsp.com/articles/10.5334/irsp.82
2. Pustejovsky, J. E. (2025, January 15). Bootstrap confidence interval variations. https://jepusto.com/posts/Bootstrap-CI-variations/
3. Justus, V. L., Rodrigues, V. B., & Sousa, A. R. S. (2024). Bootstrap confidence intervals: A comparative simulation study. *arXiv:2404.12967*. https://arxiv.org/abs/2404.12967
4. Jung, K., Lee, J., Gupta, V., & Cho, G. (2019). Comparison of bootstrap confidence interval methods for GSCA using a Monte Carlo simulation. *Frontiers in Psychology, 10*, 2215. https://pmc.ncbi.nlm.nih.gov/articles/PMC6797821/
5. West, S. G. (2011). Editorial: Introduction to the special section on causal inference in cross sectional and longitudinal mediational models. *Multivariate Behavioral Research, 46*(5), 812–815. https://pmc.ncbi.nlm.nih.gov/articles/PMC4833088/
6. Li, Y., Yoshida, K., Kaufman, J. S., & Mathur, M. B. (2023). A brief primer on conducting regression-based causal mediation analysis. *Psychological Trauma, 15*(6), 930–938. https://pmc.ncbi.nlm.nih.gov/articles/PMC10368791/
7. Pesigan, I. J. A., & Cheung, S. F. (2023). Monte Carlo confidence intervals for the indirect effect with missing data. *Behavior Research Methods.* https://pubmed.ncbi.nlm.nih.gov/37550469/
7b. Schoemann, A. M., Moore, E. W. G., & Yagiz, G. (2024). How and why to follow best practices for testing mediation models with missing data. *International Journal of Psychology.* https://pmc.ncbi.nlm.nih.gov/articles/PMC11625877/
8. Rohrer, J. M. (2024). Causal inference for psychologists. *Social and Personality Psychology Compass*. https://compass.onlinelibrary.wiley.com/doi/10.1111/spc3.12948
9. Keysers, C., Gazzola, V., & Wagenmakers, E.-J. (2020). Using Bayes factor hypothesis testing to establish evidence of absence. *Nature Neuroscience, 23*, 788–799. https://pmc.ncbi.nlm.nih.gov/articles/PMC7610527/
10. Tendeiro, J. N., et al. (2024). Diagnosing the misuse of the Bayes factor. *Advances in Methods and Practices in Psychological Science*. https://journals.sagepub.com/doi/10.1177/25152459231213371
