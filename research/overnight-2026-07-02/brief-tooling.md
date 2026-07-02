# Tooling Landscape Brief — quant-researcher skill
**Prepared:** 2026-07-02  
**Scope:** Python statistics stack, R ecosystem gaps, GUI tools, power analysis  
**Audience:** Skill upgrade author — affects SKILL.md Tool Usage table and reference files

---

## Findings by Tool / Ecosystem

---

### 1. statsmodels (Python)

**Current version:** 0.14.6 — released December 5, 2025. Supports Python 3.9–3.14.  
**Maintenance:** Actively maintained by statsmodels developers; recent patch releases (0.14.4–0.14.6) focused on NumPy 2.0 compatibility and Pyodide support rather than new statistical features.

**Mediation analysis:** Present via the `Mediation` class (Imai et al. approach). Fits two regression models (mediator model, outcome model), then uses parametric simulation to estimate Average Causal Mediation Effects (ACME) and Average Direct Effects with CIs. Models can be any statsmodels-compatible type (OLS, logit, etc.), which is a genuine advantage. This is *not* the Baron-Kenny 4-step method; it is a potential-outcomes causal mediation framework. Practical for survey data.

**Mixed Linear Models (MixedLM):** Supported. Documented limitations as of stable 0.14.x:
- Does not support heteroscedastic (structured) residuals — residuals are always homoscedastic.
- Does not support crossed random effects (only nested/hierarchical).
- Does **not** implement sandwich (robust) standard errors for mixed-effects models — this is an explicit documented gap.
- No GLIMMIX (generalized linear mixed models with random effects) — not in stable release.

**Robust standard errors (OLS/GLM):** Well-supported. HC0–HC3, HAC (Newey-West), and cluster-robust SEs available via `cov_type` argument in `fit()`. GEE models also provide robust SEs robust to working correlation misspecification. This is sufficient for most cross-sectional survey regression.

**Robust linear models (RLM):** Supported via `statsmodels.robust.linear_model.RLM` with multiple M-estimators (Huber, bisquare/Tukey, Ramsay, etc.).

**Effect sizes:** statsmodels does not natively output Cohen's d, η², or ω² directly from most test functions — users must compute separately. `anova_lm()` provides SS and MS; η² requires manual calculation. This is a gap relative to pingouin and R.

---

### 2. scipy.stats (Python)

**Current version:** 1.18.0 (June 2026). Actively maintained by the SciPy community.

**Recent additions relevant to the skill (versions 1.15–1.17):**

- **`scipy.stats.power`** (added in 1.15, extended in 1.17): Simulation-based power analysis. Accepts any test function that returns a p-value, draws random samples under a user-specified alternative, and computes the proportion of p-values below α. This is more flexible than closed-form formulas but requires more setup — appropriate for non-standard tests.
- **`scipy.stats.chatterjeexi`** (1.15): Xi correlation coefficient for detecting nonlinear dependence with hypothesis test. Niche but useful for assumption checks.
- **`scipy.stats.fisher_exact`** extended to non-2×2 tables (1.15).
- **`scipy.stats.chisquare`** now has `sum_check` parameter (1.15).
- **Vectorized tests** (1.17): `scipy.stats.levene`, `scipy.stats.kruskal`, `scipy.stats.mood`, `scipy.stats.anderson` are now vectorized — better batch performance.
- **`scipy.stats.quantile`** with `weights` parameter and new quantile methods (1.17): useful for weighted survey data.
- **New distribution infrastructure** (1.15): `make_distribution`, `scipy.stats.Normal`, `scipy.stats.Mixture` — fast interfaces for common distributions.
- **JAX JIT support** for many stats functions (1.18): primarily relevant for GPU workflows, not typical survey analysis.

**Core capabilities stable for the skill:** t-tests, Shapiro-Wilk, Levene, Mann-Whitney, Kruskal-Wallis, chi-square, Pearson/Spearman/Kendall correlation, one-way ANOVA — all stable and well-tested.

**Notable gap:** scipy.stats does not compute effect sizes (Cohen's d, η², R²) directly; no confidence intervals on effect sizes built in.

---

### 3. pingouin (Python)

**Current version:** 0.6.1 — released March 28, 2026. 1,285 commits; 42 releases; actively maintained by Raphael Vallat.  
**Maintenance status:** Active. Creator explicitly warns the package is "still under heavy development and there are likely hidden bugs. Always double check the results with another statistical software."  
**Tested for:** Python 3.10+

**Scope — what it provides that the current skill's Tool Usage table does not mention:**

| Feature | Available in pingouin? | Notes |
|---------|----------------------|-------|
| Cohen's d with 95% CI | Yes | Returned directly by `ttest()` |
| Hedges' g | Yes | |
| Bayes Factor (BF10) | Yes | Returned by `ttest()` |
| Statistical power | Yes | Returned by `ttest()` |
| η²/ω² for ANOVA | Yes | `anova()`, `rm_anova()` |
| Partial η² | Yes | |
| Cronbach's alpha with CI | Yes | `cronbach_alpha()` — returns α plus 95% CI |
| McDonald's ω | **No** — not in pingouin | See reliabiliPy below |
| Mediation analysis | Yes — with limitations | `mediation_analysis()` — bootstrap CI for indirect effect; continuous outcomes only; binary/ordinal outcomes not supported; documentation refers complex cases to R `mediation` or PROCESS |
| Repeated-measures ANOVA | Yes | `rm_anova()` |
| Mixed ANOVA | Yes | `mixed_anova()` |
| Partial correlations | Yes | |
| Distance correlation | Yes | |
| Circular statistics | Yes | |
| Pairwise post-hoc tests | Yes | Parametric and non-parametric |

**Pingouin mediation limitations (explicit in documentation):**
- Continuous outcome only — no binary/ordinal DV support.
- Bootstrap p-value for indirect effect "should be interpreted with caution" (not conditioned on true null; varies with seed and n_bootstrap).
- Documentation explicitly refers users to R `mediation` or PROCESS for more complex models.
- Results tested against R `mediation` package for basic cases.

**Verdict:** pingouin is well-maintained, fills a genuine gap (effect sizes + CIs + power in one call), and is appropriate to prescribe for the standard analysis pipeline. The "heavy development / hidden bugs" disclaimer means double-checking against statsmodels or R for critical values is prudent advice to pass to users.

---

### 4. pyreadstat (Python)

**Current version:** 1.3.5 — released May 19, 2026.  
**Maintained by:** Otto Fajardo (primary author), with community contributors. Backed by Roche (pharma) — institutional support increases longevity confidence.  
**Supports:** Python 3.8–3.14.  
**Formats:** SPSS (.sav, .zsav, .por), SAS (.sas7bdat, .xpt), Stata (.dta). Reads and writes.  
**Backend:** Wraps the C library ReadStat — robust and fast.

**Key capabilities for the skill's Qualtrics/SPSS use case:**
- `apply_value_formats=True` applies value labels during import (can convert to categorical columns).
- `metadata.variable_value_labels`: dict mapping variable names → label dicts — essential for decoding Qualtrics numeric codes to text labels.
- `user_missing=True`: preserves SPSS user-defined missing values (discrete and range-based) rather than converting to NaN — critical for not silently discarding intentional missing-value coding.
- `set_value_labels()`: allows deferred label application after initial inspection.
- Polars support added alongside pandas.

**Qualtrics SPSS export note:** Qualtrics exports `.sav` files directly (available via Data & Analysis → Export & Import → Export → SPSS). The pyreadstat workflow of `read_sav(..., apply_value_formats=False)` then inspecting `meta.variable_value_labels` is the correct approach to catching the N/A-coded-as-1 trap described in SKILL.md Step 1.

**Verdict:** This is the correct, well-maintained package for the skill's SPSS/Qualtrics use case. Currently missing from the SKILL.md Tool Usage table — a direct gap.

---

### 5. Reliability computation in Python

**Cronbach's alpha:**
- `pingouin.cronbach_alpha()` — returns α and 95% CI. Well-tested. Best current Python option.
- Manual computation via `numpy`/`pandas` covariance matrix is straightforward and verifiable.

**McDonald's omega:**
- **Not in pingouin 0.6.1.** The omega gap in the Python ecosystem is real and documented.
- `reliabiliPy` (PyPI) — implements Omega Total, Omega Hierarchical, Omega Hierarchical Asymptotic, plus Cronbach's α and Guttman's lower bounds. Uses polychoric correlations and single-factor model. Version and maintenance status not directly verified (PyPI fetch timed out); the package appears niche and less mature.
- **Practical recommendation:** For McDonald's omega in the short term, R `psych::omega()` remains the most reliable path (see R section below). The skill should be honest that omega is a Python gap and point to R.

**Internal consistency best practice (contemporary):** Report alpha together with omega and evidence about dimensionality (McDonald, 1999; Revelle & Condon, 2025). Reporting only α is increasingly considered insufficient in journals.

---

### 6. R Ecosystem — gaps Python cannot yet fill

The skill runs Python but should honestly acknowledge when R does it better. Key R resources:

**psych (William Revelle, Northwestern):**
- Current CRAN release: documented through May 2026. Actively maintained (Revelle & Condon, 2025 cited in recent docs).
- Functions: `alpha()` (Cronbach's), `omega()` / `omegaSem()` (McDonald's ωh and ωt), `fa()` (exploratory factor analysis), `ICC()`, `reliability()` (unified function reporting α, ω, and unidimensionality statistic).
- **This is the gold standard for McDonald's omega** — no Python equivalent of comparable reliability and peer validation.

**easystats / effectsize (CRAN):**
- Most recent version released March 11, 2026. Actively maintained.
- Provides standardized effect sizes for a wide range of models (Cohen's d, η², ω², R², etc.) with CIs.
- Integrates with lme4 and brms for effect sizes from mixed models and Bayesian models.

**afex (Henrik Singmann, CRAN):**
- Version 1.4-1, documented May 2026. Actively maintained.
- `aov_ez()` / `aov_car()` / `aov_4()`: between, within, and mixed-design ANOVA with correct error terms and effect sizes.
- `mixed()`: mixed models via `lme4::lmer()` with Kenward-Roger or Satterthwaite df corrections — addresses the statsmodels MixedLM limitation on p-values for random-effects models.
- Suggests brms, rstanarm for Bayesian extensions.

**lme4 (Bates et al.):**
- The standard R mixed-effects package. Handles crossed random effects, GLMM (generalized linear mixed models) — both of which statsmodels MixedLM lacks.

**brms (Bürkner):**
- Bayesian multilevel models via Stan. The go-to for complex hierarchical designs where frequentist assumptions are questionable.

**mediation (Tingley et al.) + robmed (Alfons):**
- `mediation`: full causal mediation with sensitivity analysis, binary/ordinal outcomes, moderated mediation.
- `robmed`: robust mediation via the ROBMED algorithm — handles outlier contamination.
- Both exceed Python pingouin's mediation capabilities for non-continuous outcomes or moderation-mediation designs.

**lavaan + semTools:**
- Structural equation modeling, confirmatory factor analysis, path analysis, mediation via path models. `semTools` adds reliability (`compRelSEM()` for omega), measurement invariance testing.

**CRAN Task View: Psychometrics** (maintained, current as of 2026):
- Authoritative catalogue of R packages for psychometric methods — `psych`, `lavaan`, `OpenMx`, `semTools`, `mediation`, `medflex`, `FactoMineR`.

---

### 7. GUI Tools — JASP and jamovi

Both are appropriate to recommend to students for verification of Python-computed results.

**JASP:**
- **Version:** 0.19.3 (current as of mid-2026).
- **License:** Free, open-source; backed by University of Amsterdam.
- **Reliability:** Full suite — Cronbach's α, McDonald's ω (set as *default*), Guttman's λ2, λ6, Greatest Lower Bound — plus Bayesian credible intervals for all five estimators.
- **Mediation:** Supports Hayes Model 4 and 5 (single and multiple mediators); SEM module via lavaan.
- **Bayesian methods:** Classical and Bayesian forms for all standard analyses — a differentiating feature versus SPSS.
- **Student suitability:** High. Dedicated textbook (*Discovering Statistics Using JASP*), video library, annotated output, dynamic results updating.

**jamovi:**
- **Version:** 2.7.12 (released November 3, 2025). Free, open-source.
- **Reliability:** Cronbach's α and McDonald's ω both available in the reliability module (Factor menu).
- **Mediation:** Available via community modules (40+ modules covering mediation, SEM, power analysis, psychometrics).
- **Student suitability:** High. Spreadsheet-style interface, lower barrier to entry than RStudio. Slightly less polished than JASP for Bayesian methods.

**Comparison note:** JASP has forward/backward/stepwise regression; jamovi only supports "enter" method. JASP has stronger Bayesian integration out-of-the-box; jamovi is more extensible via modules. Both are suitable for student verification of Python results; recommend both.

---

### 8. Statistical Power Tools

**G*Power:**
- **Current version:** 3.1.9.7.
- **Status:** No major feature updates since ~2020; minor bug fixes through August 2025. Lacks multilevel modeling power analysis. Free, GUI-based (Windows/Mac).
- **Limitation flagged in literature:** A 2024 medRxiv study found reproducibility and error issues in published sample size calculations using G*Power — users should verify inputs carefully.
- **Appropriate for:** Simple t-tests, ANOVA, correlation, regression power calculations. Students are already familiar with it. Safe to mention as a standard reference for these cases.

**`scipy.stats.power` (Python):**
- Added in SciPy 1.15 (January 2025), extended in 1.17.
- Simulation-based: user supplies any callable test + alternative distribution generators + sample sizes → returns estimated power and p-value distribution.
- Flexible for non-standard tests where closed-form power is unavailable.
- More setup than G*Power for standard tests; appropriate for reproducible scripted workflows.

**`statsmodels.stats.power`:**
- Established sub-module. Provides closed-form power for t-tests (one-sample, two-sample, paired), ANOVA, chi-square, z-tests, proportions tests.
- `TTestPower`, `FtestPower`, `ChisquarePower` classes.
- Simpler API than `scipy.stats.power` for standard cases — already in the skill's prescribed stack.

**R `pwr` package:** Standard closed-form power for t-tests, ANOVA, correlation, regression, chi-square. Useful reference for students using R verification path.

---

## Established vs. Contested

### Established (high confidence, stable)
- statsmodels 0.14.6: robust SEs (HC0–HC3, HAC), mediation (Imai framework), OLS/GLM — production-ready.
- scipy.stats: core tests (t-test, ANOVA, Shapiro-Wilk, Levene, chi-square, correlations) — highly stable; `scipy.stats.power` is new (1.15, Jan 2025) but in stable release.
- pyreadstat 1.3.5: SPSS SAV reading with labeled values — actively maintained, institutional backing.
- pingouin 0.6.1: effect sizes + CIs from `ttest()`, `anova()`, `rm_anova()` — well-tested; `cronbach_alpha()` returns CI. Active development.
- JASP 0.19.3 and jamovi 2.7.12: both free, open-source, actively maintained — safe to recommend.
- R `psych::omega()`: gold standard for McDonald's omega — no peer in Python currently.

### Contested or Uncertain
- **McDonald's omega in Python:** The `reliabiliPy` package covers omega but maintenance status and peer validation are unclear (PyPI fetch failed; niche package). Do not prescribe confidently — point to R psych instead.
- **pingouin's "heavy development" disclaimer:** The creator explicitly warns of potential hidden bugs. Results should be cross-checked against statsmodels or R for high-stakes outputs.
- **pingouin mediation for non-continuous outcomes:** Not supported; the R `mediation` package is superior for binary/ordinal DVs. Contested whether Python has a reliable alternative.
- **statsmodels MixedLM sandwich SEs:** Documented absence — if a user needs robust SEs for a mixed model, there is no clean Python solution in statsmodels. R `lme4` + `clubSandwich` or `brms` are the gap-fillers.
- **G*Power reproducibility:** The 2024 medRxiv evaluation found errors in published G*Power calculations — sufficient reason to add a verification note when citing it.

---

## Sources

All URLs listed below were accessed 2026-07-02.

1. [statsmodels · PyPI](https://pypi.org/project/statsmodels/) — version 0.14.6, Dec 5 2025 release date; Python 3.9–3.14 support.
2. [Statistics stats — statsmodels 0.14.6](https://www.statsmodels.org/stable/stats.html) — robust SEs, mediation, RLM capabilities.
3. [Addressing Heteroskedasticity with Robust Standard Errors in Python (Medium)](https://medium.com/@matt.lucich/addressing-heteroskedasticity-in-time-series-modeling-with-robust-standard-errors-in-python-937317490370) — HC1–HC3 usage in statsmodels.
4. [GitHub — raphaelvallat/pingouin](https://github.com/raphaelvallat/pingouin) — version 0.6.1, March 28 2026; 1,285 commits; maintenance status; feature list.
5. [pingouin — Installation (0.6.1 docs)](https://pingouin-stats.org/) — confirmed Python 3.10+ requirement; current version.
6. [pingouin.mediation_analysis — 0.6.1 docs](https://pingouin-stats.org/generated/pingouin.mediation_analysis.html) — limitations: continuous outcomes only; bootstrap p-value caveat; refers to R mediation/PROCESS for complex cases.
7. [pyreadstat · PyPI / GitHub (Roche)](https://pypi.org/project/pyreadstat/) — version 1.3.5, May 19 2026; labeled values; `apply_value_formats`, `user_missing`; Otto Fajardo maintainer.
8. [GitHub — Roche/pyreadstat](https://github.com/Roche/pyreadstat) — active maintenance confirmed; 48 releases; polars support.
9. [SciPy 1.15.0 Release Notes](https://scipy.github.io/devdocs/release/1.15.0-notes.html) — `scipy.stats.power` added; `chatterjeexi`; `fisher_exact` extension; new distribution infrastructure.
10. [SciPy 1.17.0 Release Notes](https://docs.scipy.org/doc/scipy/release/1.17.0-notes.html) — `quantile()` weights; vectorized tests; `scipy.stats.power` Array API extension.
11. [Statistical functions — SciPy v1.18.0 Manual](https://docs.scipy.org/doc/scipy/reference/stats.html) — current stable API reference.
12. [scipy.stats.power — SciPy dev Manual](https://scipy.github.io/devdocs/reference/generated/scipy.stats.power.html) — simulation-based power analysis documentation.
13. [reliabiliPy · PyPI](https://pypi.org/project/reliabiliPy/) — omega total/hierarchical/asymptotic + Cronbach's α in Python; niche package.
14. [CRAN Task View: Psychometrics](https://cran.r-project.org/web/views/Psychometrics.html) — authoritative R psychometrics catalogue: psych, lavaan, mediation, semTools.
15. [Package 'effectsize' — CRAN, March 11 2026](https://cran.r-project.org/web/packages/effectsize/effectsize.pdf) — easystats effectsize; lme4/brms integration; March 2026 CRAN release.
16. [CRAN: Package afex](https://cran.r-project.org/package=afex) — version 1.4-1, May 2026; aov_ez, mixed() with KR/Satterthwaite df.
17. [JASP — A Fresh Way to Do Statistics](https://jasp-stats.org/) — version 0.19.3; free, open-source; University of Amsterdam.
18. [Internal reliability in JASP — YouTube tutorial](https://www.youtube.com/watch?v=2nNDYkHHRyg) — confirms JASP supports Cronbach's α, McDonald's ω (default), Guttman's λ2, λ6, GLB, Bayesian credible intervals.
19. [Guest Post: 2025 Showdown on Stats Software for Teaching — JASP blog](https://jasp-stats.org/2025/06/10/guest-post-the-2025-showdown-on-stats-software-for-teaching/) — JASP version 0.19.3; teaching suitability comparison with jamovi; free, open-source confirmed.
20. [jamovi — open statistical software](https://www.jamovi.org/) — free, open-source; version 2.7.12 (Nov 3 2025); reliability module with α and ω; 40+ community modules.
21. [Reliability analysis — jamovi documentation](https://www.jamovi.org/jmv/reliability.html) — Cronbach's α and McDonald's ω confirmed.
22. [G*Power — OARC Stats UCLA](https://stats.oarc.ucla.edu/other/gpower/) — version 3.1.9.7; stable reference.
23. [An evaluation of reproducibility and errors in G*Power — medRxiv 2024](https://www.medrxiv.org/content/10.1101/2024.07.15.24310458.full.pdf) — reproducibility issues in published G*Power calculations.
24. [psych package — CRAN (psych.pdf, May 2026)](https://cran.r-project.org/web/packages/psych/psych.pdf) — William Revelle; omega/omegaSem; Revelle & Condon (2025) cited; active maintenance.
25. [Using R and the psych package to find ω — Revelle vignette](https://cran.r-project.org/web/packages/psychTools/vignettes/omega.pdf) — McDonald's ωh and ωt computation in R.
26. [Mediation analysis in Python Statsmodels — kshedden workshop](https://github.com/kshedden/mediation_workshop) — Imai et al. implementation details; potential-outcomes framework.
27. [pingouin.mediation_analysis — 0.5.5 docs](https://pingouin-stats.org/build/html/generated/pingouin.mediation_analysis.html) — additional mediation limitation detail.
28. [Pyreadstat documentation 1.3.4](https://ofajardo.github.io/pyreadstat_documentation/_build/html/index.html) — `variable_value_labels`, `apply_value_formats`, `user_missing` API.

---

## Implications for the Skill

> Tags: [CORE] = should trigger a change in SKILL.md or reference files; [CONTEXT] = useful background for reasoning, no immediate file change required.
> Affected file noted where relevant.

### [CORE] Add pyreadstat to the Tool Usage table — SKILL.md
The current Tool Usage table says `pandas with skiprows=[1,2]` for survey data reading but does not mention pyreadstat. For SPSS `.sav` files (Qualtrics exports, existing SPSS datasets), pyreadstat 1.3.5 is the correct and actively maintained tool. The `variable_value_labels` metadata and `user_missing=True` parameter are directly relevant to catching the N/A-coded-as-1 trap described in Step 1. Add a row: `SPSS .sav ingestion | pyreadstat (read_sav) | Use metadata.variable_value_labels to cross-check numeric codes; user_missing=True to preserve SPSS missingness coding`.

### [CORE] Add pingouin to the Tool Usage table — SKILL.md
pingouin 0.6.1 provides effect sizes + CIs + power in a single call that statsmodels does not. The current Tool Usage table lists only `scipy.stats`, `statsmodels`, `numpy`, `pandas`. For the skill's mandate to always report effect size and CI (Step 4), pingouin should be prescribed alongside statsmodels, with the caveat to double-check critical values. Add: `Effect sizes, CIs, power | pingouin | ttest(), anova(), rm_anova() return Cohen's d/η² with 95% CI and power in one call; cross-check against statsmodels for high-stakes results`.

### [CORE] Add reliability computation guidance — references/audit-checklist.md or SKILL.md
Cronbach's alpha: use `pingouin.cronbach_alpha()` — it returns CI, which statsmodels does not provide directly.  
McDonald's omega: no reliable Python-native solution. The skill should explicitly state this gap and recommend R `psych::omega()` or JASP/jamovi reliability module (both report ω by default). This directly addresses Pitfall #9 in the skill's checklist ("Missing reliability for single items" / promised Cronbach's α).

### [CORE] Document statsmodels MixedLM limitations — references/test-selection.md
Add a note in the decision tree: if the design requires crossed random effects, GLMM, or robust (sandwich) SEs for mixed models, statsmodels MixedLM is insufficient. Recommend R `lme4` + `afex` (Kenward-Roger df) or `brms` (Bayesian). This prevents a user from silently running a misspecified model.

### [CORE] Document pingouin mediation limitations — SKILL.md Step 4 or references/test-selection.md
pingouin `mediation_analysis()` handles simple A→M→B with continuous outcomes well. For binary/ordinal DVs, moderated mediation, or sensitivity analysis, point users to R `mediation` package or PROCESS macro (SPSS/R/Python via pyprocessmacro). Add this to the mediation analysis workflow note.

### [CORE] Add scipy.stats.power and statsmodels.stats.power to power analysis guidance — SKILL.md Step 3
Step 3 says "Compute post-hoc power if the sample is small" but gives no tooling. Prescribe:  
- `statsmodels.stats.power` for closed-form power (t-test, ANOVA, chi-square, proportions).  
- `scipy.stats.power` (added SciPy 1.15, Jan 2025) for simulation-based power for non-standard tests.  
- G*Power 3.1.9.7 for GUI verification (note: no major updates since ~2020; verify inputs carefully per 2024 reproducibility study).

### [CORE] Add JASP and jamovi to the skill's verification recommendations — SKILL.md
Currently no GUI verification path is mentioned. Add to Interaction Style or Tool Usage: "For student verification, JASP 0.19.3 and jamovi 2.7.12 are free, open-source, and cover all standard analyses including Cronbach's α, McDonald's ω (ω is the *default* in JASP), mediation (Hayes models), and effect sizes with CIs. Both are appropriate to recommend as a second opinion on Python-computed results."

### [CONTEXT] scipy.stats Welch ANOVA `equal_var` / vectorized tests — SKILL.md
scipy.stats has gained a simulation-based power function, vectorized Levene/Kruskal/Anderson, and the Xi correlation coefficient. These improve the skill's assumption-checking pipeline (Levene for homogeneity, Step 3) but do not require workflow changes — they are drop-in improvements in scipy ≥ 1.15–1.17.

### [CONTEXT] R easystats ecosystem — references/test-selection.md
If pointing users to R for effect sizes from complex models (mixed models, multivariate), the `effectsize` package from easystats (CRAN, March 2026) is the modern recommendation over manual calculation. Mention alongside `psych` in the "when to use R" guidance.

### [CONTEXT] Pingouin "hidden bugs" disclaimer
Add a sentence to any skill section prescribing pingouin: "pingouin is actively developed; the maintainer recommends cross-checking results against another package for critical findings." This is not a dealbreaker but sets appropriate expectations for students.

---

*Sources accessed: 2026-07-02. Version numbers are time-sensitive — re-verify at next skill upgrade cycle.*
