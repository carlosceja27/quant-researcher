# Effect Sizes and Power Analysis Reference Card

Reference for SKILL.md Step 4 (Run the analysis) and Step 3 (assumption/power
checks). Effect sizes and CIs are mandatory for all primary and secondary
tests — not "where applicable." Report them before reporting p-values.

---

## Section 1 — Effect sizes by test family

### 1.1 Cohen's d (two-group mean difference)

| Scenario | Denominator | When to use |
|---|---|---|
| Balanced independent groups | Pooled SD: sqrt(((n1-1)s1² + (n2-1)s2²) / (n1+n2-2)) | Equal or near-equal n |
| Unbalanced independent groups (Welch's t) | Pooled SD (same formula) or control-group SD | Report which; pooled is conventional; control-group SD when one group is the reference |
| Paired / repeated measures | SD of difference scores | Pre-post or matched-pair designs |

**Hedges' g (small-sample correction):**

When total n < ~20, Cohen's d is positively biased (overestimates the
population ES). Hedges' g applies a correction factor:

> g = d × (1 − 3 / (4(n1 + n2 − 2) − 1))

`pingouin.ttest()` returns Cohen's d; compute Hedges' g separately with
`pingouin.compute_effsize(x, y, eftype='hedges')`. Prefer g for publication
when n < ~50 per group.

**Python call (column names verified against pingouin 0.6.1):**

```python
result = pingouin.ttest(group1, group2, alternative='two-sided')
# Returns columns: T, dof, alternative, p_val, CI95, cohen_d, power, BF10
# NOTE: CI95 is the CI on the MEAN DIFFERENCE, not on d.
```

CI on d: use `pingouin.compute_esci(stat=d, nx=n1, ny=n2, eftype='cohen')`
(noncentral-t based, closed form). Do not report the ttest `CI95` column as
an effect-size CI.

---

### 1.2 η² and partial η² (ANOVA families)

| Statistic | Formula | When to use |
|---|---|---|
| η² (eta-squared) | SS_effect / SS_total | One-way ANOVA only; proportion of total variance explained by the factor |
| Partial η² | SS_effect / (SS_effect + SS_error) | Factorial or RM-ANOVA; proportion of variance excluding other factors |
| ω² (omega-squared) | (SS_effect − df_effect × MS_error) / (SS_total + MS_error) | Less-biased alternative to η²; preferred for publication |

**When η² and partial η² diverge:**

In a one-way ANOVA, η² = partial η². In factorial or RM designs, partial η²
ignores variance accounted for by other factors, so partial η² > η² for the
same effect. Both are commonly reported; state which you are using. A partial η²
of 0.06 in a factorial design is a smaller real-world effect than it looks.

**ω² is preferred for η² when reporting to journals** because η² is a biased
estimator of population variance explained, especially in small samples.
pingouin `anova()` and `rm_anova()` return partial η² (`np2` column); plain η²
follows from the detailed SS table (SS_effect / SS_total). ω² can be derived
from the ANOVA table:

> ω² = (SS_effect − df_effect × MS_error) / (SS_total + MS_error)

where MS_error = SS_error / df_error.

**Python calls:**

```python
aov = pingouin.anova(data, dv, between, detailed=True)   # SS table + np2
rm  = pingouin.rm_anova(data, dv, within, subject,
                        correction=True)  # ng2 default (effsize='np2' for
                                          # partial η²), eps, p_GG_corr
```

CI on η² / partial η²: pingouin does NOT return these (verified on 0.6.1) —
compute via noncentral-F inversion, bootstrap (B ≥ 5,000), or R
`effectsize::eta_squared(ci = .95)`. For ω², bootstrap.

---

### 1.3 Pearson r and Fisher-z CI

Pearson r measures linear association (−1 to +1).

**Fisher-z CI (closed form):**

> z = atanh(r), SE = 1/√(n−3), CI: tanh(z ± 1.96/√(n−3))

**Python call (SciPy ≥ 1.9; verified with SciPy 1.18):**

```python
result = scipy.stats.pearsonr(x, y)
r, p   = result.statistic, result.pvalue
ci     = result.confidence_interval(confidence_level=0.95)  # Fisher-z based
```

For older SciPy or for Spearman r: use `pingouin.corr(x, y)` which returns
r, its 95% CI (`CI95` column), and p for both Pearson and Spearman via Fisher-z.

**Spearman ρ:** same Fisher-z CI formula applies approximately. Use
`pingouin.corr(x, y, method='spearman')`.

---

### 1.4 Cramér's V (chi-squared / categorical association)

> V = sqrt(χ² / (n × (min(r, c) − 1)))

where r = rows, c = columns. V ranges 0–1; 0 = no association.

**Python:**

```python
from scipy.stats import chi2_contingency
chi2, p, df, expected = chi2_contingency(table)
V = (chi2 / (table.sum() * (min(table.shape) - 1))) ** 0.5
```

CI on Cramér's V: no simple closed form. Bootstrap or use a non-central χ²
approximation. pingouin does not compute V directly (as of 0.6.1).

---

### 1.5 Odds Ratio (logistic regression)

> OR = exp(β)

95% CI on OR: `exp(β ± 1.96 × SE_β)`. statsmodels `logit.fit()` returns
`result.conf_int()` on the log-OR scale; exponentiate.

**Python:**

```python
model  = smf.logit("outcome ~ predictor", data).fit()
OR_ci  = np.exp(model.conf_int())  # CI on OR scale
```

Note: OR ≠ risk ratio. For common outcomes (prevalence > ~10%), OR overstates
the relative risk. State this limitation when reporting OR for frequent events.

---

## Section 2 — Benchmark table

Use these benchmarks only as loose orientation. **Field-specific benchmarks
always supersede Cohen's conventions.** Social psychology, communication, and
education research typically observe smaller effects than Cohen's "medium"
implies; clinical and experimental literature may see larger effects. Always
locate a meta-analytic estimate for your specific domain before declaring an
effect "small" or "large."

| Statistic | Small | Medium | Large | Source |
|---|---|---|---|---|
| Cohen's d | 0.2 | 0.5 | 0.8 | Cohen (1988) |
| Hedges' g | ~0.2 | ~0.5 | ~0.8 | Cohen (1988) |
| η² / partial η² | 0.01 | 0.06 | 0.14 | Cohen (1988) |
| ω² | 0.01 | 0.06 | 0.14 | Cohen (1988) |
| Pearson r | 0.1 | 0.3 | 0.5 | Cohen (1988) |
| Cramér's V (2×2) | 0.1 | 0.3 | 0.5 | Cohen (1988) |
| Cramér's V (3×3) | 0.07 | 0.21 | 0.35 | adjusted for df |

**Field-specificity caveat:** Communication and social-psychology meta-analyses
(e.g., Richard et al., 2003; Gignac & Szodorai, 2016) find typical social
effects in the r = .1–.2 range, far below Cohen's "medium" of r = .3.
Labeling r = .2 as "small" can systematically understate the practical
significance of social-science findings. Always contextualize against
domain-specific meta-analytic benchmarks.

---

## Section 3 — CI method table

| Effect size | Closed-form CI? | Method | Python call |
|---|---|---|---|
| Cohen's d / Hedges' g | Yes | Noncentral t | `pingouin.compute_esci(stat=d, nx, ny)` — NOT the ttest `CI95` column (that is the mean-difference CI) |
| η² (one-way) | Yes (approx) | Noncentral F | Manual noncentral-F or bootstrap; pingouin gives the point estimate only |
| Partial η² | Yes (approx) | Noncentral F | Manual noncentral-F or bootstrap; R `effectsize::eta_squared(ci=.95)` |
| ω² | No clean formula | Bootstrap (B ≥ 5,000) | Manual or R `effectsize::omega_squared()` |
| Pearson r | Yes | Fisher-z | `scipy.stats.pearsonr(...).confidence_interval()` (SciPy ≥ 1.9) or `pingouin.corr()` |
| Spearman ρ | Yes (approx) | Fisher-z | `pingouin.corr(method='spearman')` |
| Cramér's V | No clean formula | Bootstrap (B ≥ 5,000) | Manual bootstrap |
| Odds Ratio | Yes (Wald) | exp(β ± 1.96 SE) | `np.exp(result.conf_int())` |
| R² (regression) | No clean formula | Bootstrap (B ≥ 5,000) | Manual bootstrap |
| Indirect effect ab (mediation) | No | Bootstrap (B ≥ 5,000) | `pingouin.mediation_analysis(n_boot=5000)` |

When bootstrapping, use B ≥ 5,000 for final reported CIs; set and print seed.
Percentile bootstrap is the default (report explicitly). BCa is theoretically
second-order accurate but can underperform percentile in small samples
(Pustejovsky, 2025; see test-selection.md Section 9).

---

## Section 4 — Power analysis workflow

### 4.1 A-priori power analysis (before data collection)

This is the primary use of power analysis. Do it before collecting data.

**Required inputs:**

1. **α level** — typically .05 for confirmatory; some use .01 for one-sided
   or pre-registered hypotheses.
2. **Target power** — .80 is the conventional minimum; .90 or .95 for
   publication-quality or high-stakes decisions.
3. **Smallest effect size of interest (SESOI)** — the smallest effect that
   would be scientifically or practically meaningful. Do NOT use the expected
   effect from a pilot study or prior published result directly — published
   results are inflated by the winner's curse (Type M error). Base SESOI on
   theory, cost-benefit threshold, or a conservative anchor.
4. **Test family** — t-test, ANOVA, correlation, chi-squared, regression.

**Workflow:**

```python
from statsmodels.stats.power import (
    TTestPower, TTestIndPower, FTestAnovaPower, NormalIndPower
)

# Example: two-sample t-test, SESOI = d = 0.3, α = .05, power = .80
analysis = TTestIndPower()
n_per_group = analysis.solve_power(
    effect_size=0.3,    # Cohen's d
    alpha=0.05,
    power=0.80,
    ratio=1.0,          # equal group sizes
    alternative='two-sided'
)
print(f"Required n per group: {n_per_group:.0f}")
```

Other classes: `TTestPower` (one-sample / paired), `FTestAnovaPower` (one-way
ANOVA), `ChisquarePower` (chi-squared), `NormalIndPower` (z-test for
proportions). All implement `solve_power()`; pass all parameters except the
one you want to solve for (n, effect, alpha, or power).

**Sensitivity across assumptions:**

Always run power for a range of effect sizes (e.g., SESOI ± 50%) and produce
a table or plot. This communicates uncertainty in the effect-size input.

```python
import numpy as np
for d in [0.2, 0.3, 0.4, 0.5]:
    n = analysis.solve_power(effect_size=d, alpha=0.05, power=0.80)
    print(f"d = {d}: n per group = {n:.0f}")
```

**Non-standard tests → simulation-based power (scipy):**

```python
from scipy.stats import power as sp_power
# supply any callable test, alternative distribution, and n
# returns estimated power from simulation
```

`scipy.stats.power` (added in SciPy 1.14; verified present in SciPy 1.18.0,
current 2026-07): more flexible than statsmodels for non-standard tests;
requires more setup. Appropriate for tests not covered by statsmodels closed-
form formulae.

---

### 4.2 Sensitivity analysis (post-data replacement for post-hoc power)

When data have already been collected, do NOT compute observed/post-hoc power
(see the box below). Instead, compute the **minimum detectable effect (MDE)**:
the smallest effect size the study had 80% power to detect given the observed n.

```python
analysis = TTestIndPower()
mde = analysis.solve_power(
    nobs1=n_group1,
    alpha=0.05,
    power=0.80,
    ratio=n_group2 / n_group1,
    alternative='two-sided'
    # effect_size is the unknown — solve_power solves for it
)
print(f"Minimum detectable effect (d) at 80% power: {mde:.3f}")
```

Report: "Given the observed sample (n1 = X, n2 = Y), the study had 80% power
to detect a difference of d = [MDE] or larger. Effects smaller than d = [MDE]
cannot be reliably ruled in or out."

This provides genuine information about study sensitivity without the circular
logic of post-hoc power.

---

> **NEVER compute observed (post-hoc) power.**
>
> Post-hoc power is a deterministic function of the obtained p-value: when
> p = .05, observed power is always 50%, regardless of n or effect size.
> It adds zero information beyond what the p-value already encodes and
> produces misleading "justifications" for non-significant results.
> (Hoenig & Heisey, 2001; Lakens, 2014.)
>
> The correct post-data alternative is sensitivity analysis (Section 4.2).

---

### 4.3 GUI tools for power analysis (cross-check and teaching)

**G*Power 3.1.9.7:**

- Free GUI tool (Windows/Mac). Covers t-tests, ANOVA, correlation,
  regression, chi-squared, and more.
- No major feature updates since ~2020. Lacks multilevel / mixed-model
  power analysis.
- A 2024 medRxiv evaluation found reproducibility and input-error issues in
  published G*Power calculations — always verify inputs carefully and
  cross-check with statsmodels for critical analyses (brief-tooling §8).
- Appropriate for student teaching and quick sanity checks on Python output.

**JASP 0.19.3 (as of 2026-07; re-verify at next upgrade cycle):**

- Free, open-source (University of Amsterdam).
- Power analysis module covers standard test families with GUI interface.
- Includes Bayesian design analysis alongside frequentist power.
- Good for students who find Python setup challenging.

**jamovi 2.7.12 (as of 2026-07; re-verify at next upgrade cycle):**

- Free, open-source; power analysis via community modules.
- Version numbers are time-sensitive; check jamovi.org before citing a
  specific version to users.

**Recommended workflow:** Compute power in Python (statsmodels / scipy) for
the final, reproducible analysis. Cross-check with G*Power or JASP for
sanity. Report the Python-computed values, with code, in the supplementary
materials.

---

## Key sources

1. Lakens, D. (2014). Observed power and what to do if your editor asks for post-hoc power analyses. http://daniellakens.blogspot.com/2014/12/observed-power-and-what-to-do-if-your.html
2. Hoenig, J. M., & Heisey, D. M. (2001). The abuse of power: The pervasive fallacy of power calculations for data analysis. *The American Statistician, 55*(1), 19–24. (Cited in audit-statistical-correctness W4.)
3. Lakens, D. (2022). Sample size justification. *Collabra: Psychology, 8*(1), 33267. https://online.ucpress.edu/collabra/article/8/1/33267/120491/Sample-Size-Justification
4. Gelman, A., & Carlin, J. (2014). Beyond power calculations. *Perspectives on Psychological Science*. https://sites.stat.columbia.edu/gelman/research/published/retropower_final.pdf
5. Pustejovsky, J. E. (2025, January 15). Bootstrap confidence interval variations. https://jepusto.com/posts/Bootstrap-CI-variations/
6. Justus, V. L., Rodrigues, V. B., & Sousa, A. R. S. (2024). Bootstrap confidence intervals: A comparative simulation study. *arXiv:2404.12967*. https://arxiv.org/abs/2404.12967
7. An evaluation of reproducibility and errors in G*Power (2024). *medRxiv*. https://www.medrxiv.org/content/10.1101/2024.07.15.24310458.full.pdf
8. SciPy 1.14.0 Release Notes — `scipy.stats.power` added. https://docs.scipy.org/doc/scipy/release/1.14.0-notes.html
9. pingouin 0.6.1 documentation — effect sizes, ttest, anova. https://pingouin-stats.org/
10. JASP statistics — https://jasp-stats.org/ | jamovi — https://www.jamovi.org/
