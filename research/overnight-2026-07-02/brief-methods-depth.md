# Methods Depth Brief — quant-researcher Skill
**Prepared:** 2026-07-02  
**Domain:** Methods depth (robust statistics, bootstrapping, Bayesian estimation, multilevel models, GLMs, regression diagnostics, causal-inference caveats, missing data, mediation)  
**Skill file audited:** `/Users/carlosceja/Documents/Career/github uploads/quant-researcher/SKILL.md`

---

## Findings by Topic

### 1. Robust Statistics: Welch, Trimmed Means, and When to Prefer Over Rank-Based Nonparametrics

**Core recommendation: Welch's t-test should be the default, not Student's.**  
Delacre et al. (2017, _International Review of Social Psychology_) demonstrated in simulation that Student's t-test produces severely biased Type I error rates when sample sizes are unequal and variances differ — precisely the realistic scenario in social-science survey research. Welch's test controls error adequately at n ≥ 10 per group and costs minimal power even when variances are equal. The common two-step procedure (run Levene's, then decide) is also problematic: Levene's test is underpowered (requires ~120 subjects to detect an SD ratio of 1.5 at 80% power), and the resulting error rates are unknowable combinations of both tests' errors.

**Trimmed means (Yuen's t-test):** Applies 20% symmetric trimming before applying Welch's procedure. More robust to heavy tails and outliers than ordinary Welch. However, for skewed distributions the non-trimmed effect may be larger — Welch can outperform Yuen when the trim removes information asymmetrically. MedCalc documents Yuen-Welch as a peer-reviewed procedure for small to moderate samples.

**Nonparametric tests (Mann-Whitney U / Wilcoxon):** A persistent misconception is that Mann-Whitney is assumption-free. It is not. Mann-Whitney tests whether one distribution is stochastically greater than another — which is equivalent to a mean test only if the shape (including variance) is identical across groups. With unequal variances, Mann-Whitney can reject for dispersion differences rather than location differences, making its result ambiguous. The recommendation from Delacre et al. is explicit: when variances may be unequal, Welch dominates Mann-Whitney for the purpose of comparing means.

**Rule of thumb for the skill:**  
- Default group comparisons: Welch's t-test (or one-way Welch ANOVA for k > 2 groups)  
- Heavy tails or documented outliers: Yuen's trimmed-means test  
- Nonparametric (Wilcoxon, Kruskal-Wallis): appropriate when the research question is about ranks or stochastic dominance, not when the goal is to sidestep normality violations in a means comparison

**Confidence:** High (multiple published simulation studies; Delacre et al. is a methodological authority; West 2021 in _Annals of Clinical Biochemistry_ independently corroborates)

---

### 2. Bootstrapping: Percentile vs BCa, Iteration Counts, When Appropriate

**Current state of evidence is surprisingly nuanced.** Theoretical statistics has long advocated BCa (bias-corrected and accelerated) on grounds of second-order accuracy, but simulation studies reveal a more mixed picture:

- Pustejovsky (2024 blog post based on systematic comparison): "BCa does not do nearly as well and is worse than the regular percentile interval." Percentile intervals demonstrated shorter average width AND better coverage at n ≈ 25.
- A 2024 comparative simulation (arXiv:2404.12967): The studentized (bootstrap-t) method achieved the highest coverage rates, especially in small samples. BCa and percentile were similar in practice. Bootstrap-t produced much wider intervals — not always desirable.
- The GSCA comparison (Frontiers in Psychology 2019, PMC6797821): Coverage vs. balance trade-off — percentile gives better coverage, BCa gives less imbalanced tails. Neither dominates unconditionally.

**Practical guidance:**  
- For mediation indirect effects (the skill's main bootstrap use case): percentile is adequate and more reliable in small samples; BCa is theoretically preferred but can underperform. Report whichever is used and note the B= count.
- Iteration count: The methodological literature uses B = 1,000–5,000 as standard for applied social science. The 2024 simulation used B = 100 (adequate for comparison, insufficient for applied work). Hayes PROCESS default is 5,000. Recommend B ≥ 5,000 for final analyses.
- When bootstrap is appropriate: non-normal sampling distributions, small-n indirect effects, any statistic without a clean analytic SE formula. Not a panacea — bootstrap cannot fix a biased estimator.
- Bootstrap + FIML for mediation with missing data: raises Type I error when effect sizes and sample sizes are small (Pesigan & Cheung, 2023 via PMC11625877). Monte Carlo CI with MI is preferred.

**Confidence:** Moderate-high (multiple simulation studies available; some contradictory; BCa theoretical superiority is well-established but small-sample behavior is contested)

---

### 3. Bayesian Estimation and Bayes Factors: Honest Pointer

The skill is explicitly frequentist-first, serving survey/social-science students. The honest pointer is:

**What Bayes factors add that NHST cannot:**  
- Evidence _for_ the null (NHST can only fail to reject it). A BF01 > 3 provides positive evidence that an effect is absent — important for null results in communication research.
- Continuous quantification of evidence. BF10 = 10 means the data are 10× more likely under H1 than H0. BF between 1/3 and 3 = inconclusive, not "no effect."
- Sequential designs: monitoring accumulating evidence and stopping when a threshold is crossed (reduces required N by ~50%).

**Misinterpretations to warn against (Keysers et al. 2020, PMC7610527):**  
- Posterior odds ≠ Bayes factor. Posterior odds depend on prior beliefs about H1 vs H0 that differ between researchers.
- A large BF tells you an effect exists, not how big it is. Report credible intervals alongside any BF.
- Non-significant p-value ≠ BF01 > 1. p-values do not accumulate evidence for the null; Bayes factors do.
- Two-tailed BF tests make null evidence harder to establish; use one-tailed when theory is directional.

**Misuse in practice (Tendeiro et al. 2024, SAGE Open Psychology):** Researchers routinely confuse posterior odds and BF, use arbitrary thresholds without acknowledgment, and ignore prior sensitivity. The paper calls for default Jeffreys-Zellner-Siow priors (Cauchy scale 0.707 for t-tests) with explicit robustness checks.

**Honest pointer for the skill:** When a frequentist result is borderline (e.g., p = .06 or a null result the analyst wants to interpret), offer a Bayes factor as additional evidence, using a default prior (JASP, BayesFactor R package, or pingouin in Python). Report BF10, CI, and note that interpretation depends on prior specification. Do not replace NHST with BF; use both and note where they diverge.

**Confidence:** High for what BFs can do; Moderate for practical implementation (prior choice remains subjective and contested)

---

### 4. Multilevel / Mixed Models: When Nesting Demands Them

**The core problem:** If survey data has clustered structure — students within schools, employees within organizations, repeated measures within persons, or panel data — treating observations as independent violates the IID assumption and produces:  
- Underestimated standard errors → inflated Type I error rates  
- Invalid p-values for between-cluster predictors

**ICC (intraclass correlation coefficient) guidance:**  
The design effect formula DEFF = 1 + (m − 1) × ICC (where m = mean cluster size) quantifies how much clustering inflates variance. Even a "low" ICC of 0.05 with cluster size 20 gives DEFF = 1.95 — doubling effective variance. There is no ICC threshold below which clustering can be ignored: what matters is ICC × m. As a practical screen: if ICC > 0.05 AND clusters have more than 5 observations each, multilevel modeling is needed (or at minimum cluster-robust standard errors).

**Python/statsmodels reality:** `statsmodels.regression.mixed_linear_model.MixedLM` implements random intercepts and random slopes following the Lindstrom-Bates approach (same as R's lme4). Syntax:
```python
import statsmodels.formula.api as smf
model = smf.mixedlm("outcome ~ pred", data, groups=data["cluster_id"])
```
Limitations vs lme4: statsmodels MixedLM does not handle crossed random effects (only nested); for complex random structures or GLMMs (logistic/Poisson with random effects), consider R's lme4 or Python's `pymer4` wrapper, or `bambi`/`brms` for Bayesian MLMs.

**When to flag for the skill:** Single-level OLS on data with known group structure (e.g., a Qualtrics survey collected from multiple organizations or classroom groups) is a latent assumption violation. The skill should detect and flag this even when the user does not mention it.

**Confidence:** High (ICC/DEFF framework is standard; statsmodels documentation confirmed)

---

### 5. GLMs for Non-Normal DVs: Logistic, Poisson, Negative-Binomial

**Logistic regression:** For binary outcomes (voted/didn't, bought/didn't). OLS with a 0/1 DV ("linear probability model") produces predicted probabilities outside [0,1] and heteroscedastic errors by construction. Logistic regression via `statsmodels.formula.api.logit` is the appropriate default. Report odds ratios with 95% CIs; note that OR ≠ risk ratio and is less interpretable for common outcomes (prevalence > 10%).

**Count DVs (Poisson and Negative-Binomial):**  
The skill already flags Pitfall #10 (OLS on count/skewed DVs), but the remediation guidance should be more specific:

1. **Fit Poisson first.** Check the Pearson chi-squared dispersion statistic (deviance / df). Value near 1 = adequate fit.
2. **If dispersion >> 1, switch to negative binomial.** Variance in Poisson is constrained to equal the mean; NB adds a free dispersion parameter. Overdispersed Poisson inflates test statistics and underestimates SEs.
3. **Practical rule:** Start with NB as your default for count DVs. If NB fails to converge, use Poisson (convergence failure usually indicates variance ≈ mean). Plot standardized deviance residuals; most should fall within ±2.
4. **Zero-inflation:** If the count DV has excess zeros beyond what Poisson/NB predicts, consider zero-inflated or hurdle models (`statsmodels` has `ZeroInflatedPoisson` and `ZeroInflatedNegativeBinomialP`).

**Python:** `statsmodels.formula.api.glm` with `family=sm.families.Poisson()` or `family=sm.families.NegativeBinomial()`. Always inspect `model.pearson_chi2 / model.df_resid` as a quick overdispersion check.

**Confidence:** High (standard GLM theory; overdispersion check is textbook)

---

### 6. Regression Diagnostics Beyond VIF/Cook's: HC3 as Default

**The case for HC3 robust SEs:**  
HC3 (MacKinnon & White 1985; advocated by Long & Ervin 2000) is the recommended heteroscedasticity-consistent estimator because:  
- It applies a jackknife-like leverage adjustment that outperforms HC0–HC2 in small to moderate samples  
- Produces valid inference at n as small as 25  
- Efficiency loss when homoscedasticity holds is ~5% — negligible  
- Cost of using ordinary SEs when heteroscedasticity is present: invalid inference

The broader field (econometrics, applied economics, and increasingly social science) has converged on HC3 as default. The advice from Long & Ervin 2000 (via statstest.com): "Use HC3 robust SEs whenever n > 50; with caution and consider bootstrap below n = 30–50."

**For survey data specifically:** If data has clustering structure (respondents within groups), escalate to cluster-robust SEs and specify the cluster level in reporting. `statsmodels` supports this via `cov_type='cluster'`.

**Critical caveat:** Robust SEs fix inference but do not fix a misspecified model. If the conditional mean is wrong (omitted quadratic term, confounder, interaction), HC3 gives valid SEs for the wrong coefficients. Heteroscedasticity should first prompt model inspection (residual plots, added variable plots), not just a switch to robust SEs.

**The skill already instructs Cook's D (D > 4/n).** Gaps to add:  
- Leverage (hat values > 2(k+1)/n are high-leverage)  
- DFFITS and DFBETAS for small samples  
- Scale-location plot for non-constant variance (complement to Breusch-Pagan/White tests)

**Python:** `result.get_robustcov_results(cov_type='HC3')` in statsmodels.

**Confidence:** High (Long & Ervin 2000 is the methodological authority; reproduced across multiple simulation studies)

---

### 7. Causal-Inference Caveats for Observational Data

**This is the area where the skill is most exposed.** Survey data is almost always observational and cross-sectional. The skill already prohibits causal language, but lacks a positive framework for what analysts should do and say.

**Key framework (DAG-based thinking):**  
- A confounder (common cause of X and Y) biases association estimates and should be adjusted for.
- A mediator (on the causal path from X to Y) should NOT be adjusted for in an analysis of the total effect.
- A collider (variable caused by both X and Y) should NEVER be adjusted for — conditioning on a collider opens a spurious association (collider bias). This is a common error: analysts often control for everything available, inadvertently conditioning on colliders.

**Practical guidance from current literature (Rohrer 2024, _Social and Personality Psychology Compass_; regression adjustment BMJ 2025):**  
- Draw or sketch a DAG before selecting covariates. Ask: is each covariate a confounder, mediator, or collider?
- "Adjusting for everything" is not conservative — it can increase bias via collider paths.
- Post-hoc analyses with large covariate sets carry elevated false-positive risk; pre-registration is the structural solution.
- When causality cannot be established: Use the triangulation principle — findings are more credible when they replicate across multiple design types (experiments, longitudinal, instrumental variable).

**Required caveat language for the skill:**  
> "This analysis used cross-sectional observational data. Associations reported cannot establish causal direction. Unmeasured confounders may account for some or all of the association between [X] and [Y]. The analyst adjusted for [list covariates] based on theoretical grounds; adjusting for different sets of variables may produce materially different results."

**Confidence:** High for confounding and collider concepts (established); Moderate for specific DAG recommendations in applied social-science practice (implementation varies)

---

### 8. Missing Data: Why Listwise Deletion Biases, MI vs FIML, Python Practical

**Listwise deletion:** Valid (unbiased) only under Missing Completely At Random (MCAR) — a strong assumption that usually fails in survey data, where missing responses are related to substantive variables (e.g., non-response to income items correlates with income). Under MAR (data missing in a way that depends on observed variables but not the missing values themselves), listwise deletion biases estimates.

**Multiple Imputation (MI):**  
- Creates m = 20–50 complete datasets (older guideline of m = 5 is now considered insufficient when fraction missing is >5–10%)  
- Analyzes each dataset separately, then pools results using Rubin's Rules  
- Assumes MAR  
- Advantage: flexible across model types; allows sensitivity analyses for MNAR  
- Python: `miceforest` (MICE via LightGBM, recommended for mixed data types); `sklearn.impute.IterativeImputer` (simpler MICE approximation)  
- **Critical limitation:** PROCESS macro uses listwise deletion by default. PMC11625877 (2024) explicitly states: "We do not recommend [PROCESS] when there is substantial missing data or when power is a concern."

**FIML (Full Information Maximum Likelihood):**  
- Uses the full likelihood of observed data without imputing missing values  
- Assumes MAR  
- More efficient than MI in large samples (asymptotically minimum variance)  
- Cleaner: single analysis, no pooling variability  
- Limitation: requires software with FIML support (SEM packages: lavaan in R, Mplus; Python: semopy for structural models)  
- For mediation with missing data: Monte Carlo CIs + FIML preferred over bootstrap + FIML (bootstrap + FIML inflates Type I error at small n and small effect sizes, per Pesigan & Cheung 2023)

**Practical recommendation for the skill:**  
1. Always report the missingness mechanism assumed and test MCAR (Little's test) if possible  
2. For < 5% missing and MCAR plausible: listwise deletion is acceptable with a note  
3. For 5–30% missing and MAR plausible: MI with `miceforest` (m ≥ 20) or FIML if using SEM  
4. For > 30% missing or MNAR suspected: flag as a major limitation; sensitivity analysis required  
5. Never use PROCESS when meaningful missingness exists

**Confidence:** High for the listwise-deletion-under-MAR problem; Moderate for the m ≥ 20 guideline (evolving literature)

---

### 9. Mediation Analysis: Modern View of Baron-Kenny vs Bootstrap Indirect Effects

This is the area of sharpest methodological tension relevant to the skill's advertised mediation capability.

**Baron-Kenny (1986): the legacy procedure.**  
The causal-steps approach requires: (a) X → Y significant; (b) X → M significant; (c) M → Y significant controlling X; (d) X → Y reduced. Problems:  
- Lacks a direct significance test of the indirect effect ab  
- Requires X → Y to be significant before testing mediation (false; indirect effects can be significant even when the total effect is not — "inconsistent mediation")  
- The test of each individual path conflates parameter estimation with hypothesis testing

**Modern consensus: test the indirect effect directly.**  
- Use the product of coefficients (a × b) with a bootstrap CI or Monte Carlo CI  
- Baron-Kenny step (a) is unnecessary: mediation does not require a significant total effect  
- Sobel test is still sometimes used but underestimates power (assumes normality of the indirect effect sampling distribution, which is typically skewed)

**Cross-sectional mediation — the deep problem:**  
PMC4833088 and PMC10368791 are unequivocal:  
> "It is almost never appropriate to conduct mediation analysis using cross-sectional data in which all variables are measured at the same time."

The fundamental issue: if X, M, and Y are all measured simultaneously, temporal precedence (X causes M causes Y) cannot be established. Cross-sectional "mediation" estimates are consistent with M → X, Y → M, or any reverse-causal path. Cole & Maxwell (2003) showed cross-sectional estimates of mediation can be biased in sign and magnitude relative to the true longitudinal process. The skill's student users almost universally have cross-sectional data.

**Required caveat language for the skill:**  
> "Mediation was estimated using bootstrap indirect effects (B = 5,000) with [percentile/BCa] confidence intervals. All variables were measured cross-sectionally; temporal precedence cannot be established. The indirect effect estimate should be interpreted as a preliminary association-based estimate, not a causal mediation pathway. Longitudinal data with at least three waves would be required to support causal mediation inference."

**PROCESS + missing data:** PROCESS uses listwise deletion. When missing data is present, use lavaan + semTools (R) or semopy + miceforest (Python) for MI-based mediation.

**Confidence:** High for bootstrap over Sobel; High for the cross-sectional criticism (multiple methodological authorities); Moderate for practical thresholds on how much to discount cross-sectional mediation

---

## Established vs. Contested

### Established (high consensus across methodological literature)

| Topic | Established position |
|-------|---------------------|
| Welch's t-test vs Student's | Welch should be default; two-step (Levene → decide) is unreliable |
| HC3 vs OLS SEs | HC3 as default for n > 50 in observational regression |
| Listwise deletion under MAR | Biases estimates; MI or FIML required |
| Bootstrap indirect effect > Sobel test | Sobel assumes normality of sampling distribution; bootstrap does not |
| Cross-sectional mediation is limited | Temporal precedence cannot be established; results should be flagged as preliminary |
| Collider adjustment harms inference | Conditioning on a collider opens spurious paths |
| Count DVs need GLMs not OLS | Poisson/NB is correct model class for counts |
| Overdispersion → Negative Binomial | Pearson dispersion > 1 → NB over Poisson |
| ICC > 0 with clusters → MLM or cluster-robust SEs | Ignoring clustering inflates Type I error |

### Contested or Evolving

| Topic | Contested aspect |
|-------|----------------|
| BCa vs percentile CI | Theoretical advantage of BCa not consistently replicated in small-n simulations |
| Number of imputations | Old guideline (m = 5) is outdated; m ≥ 20 now common but some say m = fraction-missing × 100 |
| ICC threshold for requiring MLM | No universally agreed-upon cutoff; DEFF-based analysis more principled |
| BF prior choice | Default Jeffreys-Zellner-Siow priors are standard but prior sensitivity always exists |
| Bootstrap + FIML for mediation | Increased Type I error in small samples (Pesigan & Cheung 2023) — practical impact debated |
| Yuen's t-test vs Welch | Not uniformly superior; depends on distribution shape and trimming effect |

---

## Sources

All URLs accessed 2026-07-02.

1. Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test instead of Student's t-test. _International Review of Social Psychology, 30_(1), 92–101. https://rips-irsp.com/articles/10.5334/irsp.82

2. West, R. M. (2021). Best practice in statistics: Use the Welch t-test when testing the difference between two groups. _Annals of Clinical Biochemistry, 58_(4), 267–269. https://journals.sagepub.com/doi/10.1177/0004563221992088

3. Pustejovsky, J. E. (2024). Bootstrap confidence interval variations. https://jepusto.com/posts/Bootstrap-CI-variations/

4. Xu, M., et al. (2024). Bootstrap confidence intervals: A comparative simulation study. _arXiv:2404.12967_. https://arxiv.org/html/2404.12967v1

5. Nooraee, N., et al. (2019). Comparison of bootstrap confidence interval methods for GSCA using a Monte Carlo simulation. _Frontiers in Psychology, 10_, 2215. https://pmc.ncbi.nlm.nih.gov/articles/PMC6797821/

6. Keysers, C., Gazzola, V., & Wagenmakers, E.-J. (2020). Using Bayes factor hypothesis testing in neuroscience to establish evidence of absence. _Nature Neuroscience, 23_, 788–799. https://pmc.ncbi.nlm.nih.gov/articles/PMC7610527/

7. Tendeiro, J. N., Kiers, H. A. L., Hoekstra, R., Wong, T. K., & Morey, R. D. (2024). Diagnosing the misuse of the Bayes factor in applied research. _Advances in Methods and Practices in Psychological Science._ https://journals.sagepub.com/doi/10.1177/25152459231213371

8. NumberAnalytics. (2024). Ultimate ICC guide for multilevel modeling. https://www.numberanalytics.com/blog/ultimate-icc-guide-multilevel-modeling

9. StatsTest Blog. (n.d.). Robust standard errors: When to use them (and when to use by default). https://www.statstest.com/robust-standard-errors-when-use-by-default

10. The Analysis Factor. (n.d.). Poisson or negative binomial? Using count model diagnostics to select a model. https://www.theanalysisfactor.com/poisson-or-negative-binomial-using-count-model-diagnostics-to-select-a-model/

11. Causal inference and observational data (2023). _PMC_. https://pmc.ncbi.nlm.nih.gov/articles/PMC10566026/

12. Rohrer, J. M. (2024). Causal inference for psychologists who think that causal inference is not for them. _Social and Personality Psychology Compass._ https://compass.onlinelibrary.wiley.com/doi/10.1111/spc3.12948

13. Nguyen, T. Q., et al. (2023). A brief primer on conducting regression-based causal mediation analysis. _PMC._ https://pmc.ncbi.nlm.nih.gov/articles/PMC10368791/

14. MacKinnon, D. P., et al. (2015). Introduction to the special section on causal inference in cross-sectional and longitudinal mediational models. _PMC._ https://pmc.ncbi.nlm.nih.gov/articles/PMC4833088/

15. Pesigan, I. J. A., & Cheung, S. F. (2023). How and why to follow best practices for testing mediation models with missing data. _PMC11625877._ https://pmc.ncbi.nlm.nih.gov/articles/PMC11625877/

16. Allison, P. D. (n.d.). Maximum likelihood is better than multiple imputation: Part II. Statistical Horizons. https://statisticalhorizons.com/ml-is-better-than-mi/

17. Imbens, G. W. (2024). Causal inference in the social sciences. _Annual Review of Statistics and Its Application._ https://www.annualreviews.org/content/journals/10.1146/annurev-statistics-033121-114601

18. MedCalc. (n.d.). Yuen-Welch test: Robust comparison of independent means. https://www.medcalc.org/en/manual/yuen-welch-test.php

---

## Implications for the Skill

_Tags: [CORE] = should be implemented in SKILL.md or test-selection.md; [CONTEXT] = background knowledge for analyst judgment. Affected file noted._

### [CORE] Step 3 — Assumption Checks: Replace Student's t default with Welch
**File:** `SKILL.md` (Step 3, "Homogeneity of variance")  
The current instruction checks Levene's test and flags violations. Strengthen to: Welch's t-test (or Welch ANOVA) should be the default for group comparisons regardless of Levene's result. Reserve Yuen's trimmed-means test for documented heavy tails or outlier-contaminated data. Warn explicitly that Mann-Whitney is not assumption-free and tests stochastic dominance (not means) when variances differ.

### [CORE] Step 3 — Assumption Checks: Add HC3 as default regression SE
**File:** `SKILL.md` (Step 3, regression diagnostics)  
Add guidance: compute HC3 heteroscedasticity-robust standard errors by default for all OLS regressions with n > 50, using `result.get_robustcov_results(cov_type='HC3')`. If data has known clustering, escalate to `cov_type='cluster'`. Clarify that robust SEs fix inference but not model misspecification — always inspect residual plots first.

### [CORE] Step 3 — Assumption Checks: Add overdispersion check for count DVs
**File:** `SKILL.md` (Step 3, normality check)  
When the DV is a count variable, Pitfall #10 already flags OLS. Add explicit remediation: (1) fit Poisson, check `model.pearson_chi2 / model.df_resid`; (2) if > 1.5, switch to Negative Binomial; (3) check for excess zeros. Provide the statsmodels code pattern.

### [CORE] Step 4 — Run the Analysis: Add MLM/clustering trigger
**File:** `SKILL.md` (Step 4 or Step 1)  
Add a clustering check to Step 1 (Inspect the data): if the data has a group/cluster variable (e.g., school ID, organization ID, repeated-measures participant ID), compute the ICC before proceeding. If ICC > 0.05 and cluster size > 5, flag that single-level OLS will produce inflated Type I error and recommend `statsmodels.MixedLM` (random intercepts) or cluster-robust SEs.

### [CORE] Pitfall #5 addendum: Add cross-sectional mediation warning as a named pitfall
**File:** `references/audit-checklist.md` (new pitfall item) and `SKILL.md` (Common Pitfalls)  
Add Pitfall #11: **Cross-sectional mediation presented as causal.** Check: Does the study measure X, M, and Y at the same time point? If yes, flag that temporal precedence cannot be established and the indirect effect estimate is a preliminary association, not a causal mechanism. Required caveat language provided above (Section 9).

### [CORE] Step 4 — Mediation: Update bootstrap guidance and PROCESS warning
**File:** `SKILL.md` (Step 4, mediation)  
(a) Baron-Kenny causal-steps approach is obsolete — test the indirect effect (a×b) directly with bootstrap CI (B ≥ 5,000). Percentile CI is acceptable; BCa is theoretically preferred but not consistently superior in small samples. (b) PROCESS macro uses listwise deletion — flag when missing data is present; recommend lavaan + semTools (R) or semopy + miceforest (Python) alternatives. (c) When n is small and missing data exists, use Monte Carlo CI + MI rather than bootstrap + FIML to avoid Type I error inflation.

### [CORE] Step 1 — Missing data: Add MAR/MCAR/MNAR decision
**File:** `SKILL.md` (Step 1, missing values)  
Expand the missing data instruction to: (a) report the missing-data mechanism assumed (MCAR/MAR/MNAR); (b) for < 5% missing and MCAR plausible: listwise deletion with a note is acceptable; (c) for 5–30% missing: recommend `miceforest` (MI, m ≥ 20) or FIML if using SEM software; (d) for > 30%: flag as major limitation requiring sensitivity analysis. Explicitly note that PROCESS is not suitable when meaningful missingness exists.

### [CORE] Step 5 — Causal language: Add collider warning
**File:** `SKILL.md` (Step 5, "Never use causal language") and `references/audit-checklist.md`  
Add a covariate-selection heuristic: before including a control variable, ask whether it is a confounder (adjust), mediator (do not adjust if estimating total effect), or collider (never adjust). Provide required caveat language for observational-data limitations (see Section 7 above). Add to the Pitfalls checklist as Pitfall #12: **Collider adjustment:** Did the analyst control for a variable that is caused by both X and Y?

### [CONTEXT] Bayesian estimation: Background pointer for borderline results
**File:** `SKILL.md` (Step 5 or a new Supplementary Methods note)  
When frequentist results are borderline (e.g., p = .04–.06 or important null results), offer a Bayes factor as supplemental evidence. Use JASP or Python `pingouin` (bf.bayesfactor_ttest). Report BF10, note the prior used (default: Jeffreys-Zellner-Siow Cauchy scale 0.707), and note that BF between 1/3 and 3 is inconclusive. Do not replace NHST; report both and note any divergence. Avoid posterior-odds language; report the BF itself.

### [CONTEXT] Multilevel models: Pointer to statsmodels.MixedLM
**File:** `references/test-selection.md`  
Add a decision node: if data contains repeated measures or known clustering (ICC > 0 with cluster size > ~5), branch to MixedLM before OLS. Note statsmodels limitation: MixedLM handles nested random effects but not crossed random effects; for complex GLMMs, R's lme4 or Python's pymer4 is needed.

### [CONTEXT] Bootstrap iteration count
**File:** `SKILL.md` (Step 4, bootstrap mediation)  
Set B ≥ 5,000 as the stated default, consistent with Hayes PROCESS standard and methodological guidance. Note that B = 1,000 is a minimum; increase to 10,000 if intervals are narrow or for publication-level reporting.
