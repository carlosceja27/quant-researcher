# Expanded Audit Checklist — 20 Items with Remediation Steps

Read this before finalizing any audit. Each item has a **Check**, **Why it matters** (the
mechanism, not just a label), and **Remediation**. Severity tags are defined at the bottom.
Use the Critique-mode section at the end when you have no raw data.

---

## Severity Tag Definitions

- **[CRITICAL — changes conclusions]** The error affects the direction, significance, or magnitude
  of at least one primary finding. Fix before reporting.
- **[MODERATE — changes numbers, not conclusions]** The error alters precision, secondary findings,
  or the strength of an effect without reversing it. Document and correct.
- **[MINOR — cosmetic]** Reporting inconsistency, style deviation, or limitation note that does
  not affect inference.

Lead every Audit Summary with CRITICAL items. Do not let MODERATE items disappear behind
boilerplate.

---

## Items 1–10: Expanded Original Pitfalls

### 1. N/A coded as a response value [CRITICAL if affects the DV or primary IV]

**Check:** Inspect the frequency distribution of value 1 (or the lowest numeric code) on every
frequency, use, or attitude variable. Does the count plausibly represent "Never / Rarely" — or
does it represent respondents who do not use the thing being measured at all?

**Why it matters:** Qualtrics assigns recode values sequentially by creation order. When an N/A
or "Not Applicable" option is listed first, it receives code 1; substantive responses begin at 2.
Treating non-users as low-frequency users artificially deflates the group mean and inflates group
differences. There is no warning in the export; the data look normal.

**Remediation:** Compare the numeric export against the labeled export (or the original survey
instrument). If 1 maps to N/A, recode it as `np.nan` before any analysis:
`df['freq_clean'] = df['freq'].replace({1: np.nan})`. Print value counts before and after.
Report the number of affected cases. Severity depends on whether the variable is a primary IV/DV
— if it is, this is [CRITICAL].

---

### 2. Online behavior counted in an offline DV [CRITICAL]

**Check:** List every item used to construct the DV. Verify that each item describes behavior
matching the construct name. "Offline Political Engagement" must contain only offline behaviors;
"Social Media Use" must not include face-to-face contact.

**Why it matters:** Construct-indicator mismatch inflates or deflates the DV through item
contamination, making the regression target conceptually invalid. The effect may still reach
significance but the interpretation is wrong.

**Remediation:** Remove the mismatched item(s). Recompute the composite and re-run all analyses.
If removing items drops the scale below 3 items, discuss scale viability with the user before
proceeding. Note the change in the Methods section.

---

### 3. Phantom scales — multi-item measures that do not exist [CRITICAL]

**Check:** Cross-reference every scale named in the Methods section against the actual columns in
the dataset. A "five-item Satisfaction scale" that corresponds to a single column is a phantom
scale.

**Why it matters:** Phantom scales produce false reliability claims (α cannot be computed for
one item), misspecified composites, and misleading Methods sections that do not describe what was
actually measured.

**Remediation:** If the extra items are missing from the export, check whether they were included
in the survey or whether a labeled-export mismatch is hiding them. If they genuinely do not
exist, correct the Methods section: rename the scale a single-item measure, remove the α claim,
and note that single-item reliability cannot be estimated. Flag as [CRITICAL] if the scale is
the primary DV or IV.

---

### 4. Scale misdescription — reported range does not match actual values [MODERATE]

**Check:** For every scale, run `df[col].min()` and `df[col].max()`. Compare to what the Methods
section reports (e.g., "1–7 Likert scale" but export shows 1–5, or shows 2–7 if N/A is code 1).

**Why it matters:** Midpoint misidentification biases interpretation of mean scores. A reported
mean of 3.8 on a "1–7 scale" reads as near-neutral; on the true 2–6 scale it is the midpoint.
Direction of bias interpretation reverses.

**Remediation:** Correct the Methods section scale description to match observed values. Recheck
all mean interpretations. If the discrepancy suggests an N/A-as-1 problem, apply Item 1
remediation first.

---

### 5. Suppression effect misread as a real predictor [CRITICAL]

**Check:** For every regression predictor, compare its bivariate correlation with the DV to its
partial regression coefficient. A variable with *r* ≈ 0 that becomes significant in the model
is a suppressor, not a substantive predictor.

**Why it matters:** A suppressor variable inflates the apparent significance of other predictors
by partialing out shared irrelevant variance. Its own coefficient does not reflect a real
association with the DV; it reflects a mathematical artifact of multicollinearity. Reporting it
as a finding is a misinterpretation.

**Remediation:** Compute the bivariate correlation matrix before regression. Flag all variables
where |*r*| < .10 but |*β*| > .15 in the model. Describe the pattern in the Results section
with the suppression mechanism explained. Do not present suppressor coefficients as predictors
unless you can provide strong theoretical justification.

---

### 6. Causal language in cross-sectional data [MODERATE to CRITICAL]

**Check:** Search the draft for: drives, causes, produces, leads to, impacts, results in, makes,
determines. Each occurrence in a cross-sectional design context is a flag.

**Why it matters:** Cross-sectional data cannot establish temporal precedence or rule out
confounding. Causal language overstates the inferential scope of the design, misleads readers,
and violates APA 7 reporting standards.

**Remediation:** Replace with association language: "is associated with," "predicts (statistically),"
"correlates with." Add a design-scope statement before the interpretation: "This is a
cross-sectional design; inferential scope is limited to association." See `references/reporting-language.md`
for the full replacement table.

---

### 7. Underpowered tests reported as definitive findings [MODERATE to CRITICAL]

**Check:** Compute sensitivity analysis: the smallest effect detectable at 80% power given the
achieved N, using `statsmodels.stats.power`. If observed effects are smaller than the detectable
minimum, the study is underpowered to reliably detect the effects found.

**Why it matters:** Underpowered studies have high false-negative rates (failure to find real
effects) and, when significant results do emerge, the observed effect sizes are upwardly biased
(type M error). Presenting results as definitive misrepresents the evidentiary weight.

**Remediation:** Label all results from underpowered analyses as "exploratory" or "preliminary."
Do not state post-hoc power — it is a deterministic function of *p* and adds no information.
Instead, report the sensitivity analysis: "Given *N* = 47, the study can detect effects of *d* ≥
0.41 at 80% power (two-tailed α = .05)."

---

### 8. Influential observations unreported [MODERATE to CRITICAL]

**Check:** Compute Cook's Distance D > 4/*n* for all OLS models. For multivariate screening,
use robust Mahalanobis distance via MCD (see Item 14). With small N (< 50), one influential
case can flip sign, significance, or direction.

**Why it matters:** Influential observations are not necessarily outliers on any single variable;
they can be leverage points that dominate the regression fit. Silent deletion inflates Type I
error (John et al., 2012: 38% of surveyed researchers admitted deciding to
exclude data after looking at the impact of doing so).

**Remediation:** Refit the model with and without flagged cases. Report both. If results differ
in significance or direction, the analysis is sensitive to those observations — say so explicitly.
Never delete without preregistered or a priori justification. See Item 19 for code requirements.

---

### 9. Reliability claimed for single-item measures [MODERATE]

**Check:** Count the items in each measure. For any measure described as a "scale" with α
reported, verify that ≥ 2 items exist in the data. If α is cited from a previous study for a
measure that is single-item in this dataset, flag it.

**Why it matters:** Cronbach's α is undefined for single items. Citing prior-study α for a
single-item adaptation implies measurement precision that does not transfer. Single-item measures
carry irreducible measurement error with no internal consistency estimate available.

**Remediation:** Correct the Methods section: relabel as a single-item measure, remove the α
claim, and add a limitation noting that internal consistency cannot be estimated and measurement
error is unquantifiable. For multi-item scales, compute α on the current sample using `pingouin`:
`pg.cronbach_alpha(data=df[scale_cols])`. Report as "In the current sample, α = .82, 95% CI
[.77, .86]." Do not only cite published α values.

---

### 10. Non-normal or count DV modeled with OLS [MODERATE to CRITICAL]

**Check:** For every DV, inspect its distribution. Count variables (number of times, events),
bounded proportions (0–1), binary outcomes, and heavily right-skewed variables violate OLS
assumptions and may yield biased estimates.

**Why it matters:** OLS residuals for count DVs are heteroscedastic by construction. Poisson or
negative-binomial regression is the appropriate model. Using OLS produces biased coefficient
estimates and incorrect standard errors.

**Remediation:** For count DVs, fit Poisson regression; check dispersion (Pearson χ²/df > ~1.5
→ negative binomial). For binary DVs, use logistic regression. For bounded proportions, consider
beta regression. Document the model choice in Methods with a brief rationale.

---

## Items 11–20: Extended Checks

### 11. Duplicate respondents included [CRITICAL if duplicates are substantial]

**Check:** Run `df.duplicated(subset=['ResponseId']).sum()` (or the relevant unique-ID column).
Also check for identical response patterns across all items: `df.duplicated().sum()`.

**Why it matters:** Browser back-button resubmits, test responses left in the export, and
panel-recruitment double-entries inflate *n*, reduce variance, and distort every test statistic.
A 5% duplicate rate with *n* = 100 is a meaningful distortion.

**Remediation:** Flag immediately. Do not proceed until a deduplication rule is agreed with the
user (keep-first, keep-last, or drop-all). Record which rows were removed and why, as code.
Print before/after row counts. If duplicates are > 5% of the sample, note as a limitation.

---

### 12. Out-of-range values [CRITICAL if systematic]

**Check:** For every numeric variable, run `df[col].min()` and `df[col].max()`. Compare to the
declared scale range (from the codebook or survey instrument). Flag any value below the scale
minimum or above the maximum.

**Why it matters:** Out-of-range values are silent data corruption — import errors, manual entry
errors, or skip codes that look like responses. A single value of 7 on a 1–5 scale inflates the
mean and SD for that variable.

**Remediation:** Do not treat out-of-range values as missing without user confirmation of the
source. Ask the user: Is this a legitimate code (e.g., -99 = refused) or an import error? If
confirmed as error or sentinel code, recode to `np.nan` with an explicit mapping in code.

---

### 13. Reverse-coded items not verified [MODERATE to CRITICAL]

**Check:** Identify reverse-coded items for each scale. Compute item-total correlations for the
uncleaned data. A negative item-total correlation on an item that should be positively keyed —
or a positive item-total correlation on a reverse-keyed item — signals a missed reversal.

**Why it matters:** An unreversed item suppresses scale reliability and biases the composite
mean. If a 6-item scale has two items that should have been reversed but weren't, the composite
is not measuring the intended construct.

**Remediation:** Reverse the item: `df['item_r'] = (scale_max + scale_min) - df['item']`. Print
item-total correlations before and after. Recompute α. If the corrected α is substantially
higher than the original, document the correction and its impact on all previously reported
scale means and analyses.

---

### 14. Careless responding not screened [MODERATE]

**Check:** Apply the following indices for any multi-item survey data:
- **Longstring (LS):** Maximum run of consecutive identical responses per respondent. Flag LS > 10.
- **Intra-individual Response Variability (IRV):** Within-person SD across all items. Flag
  respondents with IRV < ~0.3 (straight-liners); flag very high IRV as potential random
  responding.
- **Qualtrics Duration:** The `Duration (in seconds)` column. Flag completions below 30 seconds
  or below one-third of the median completion time.
- **Attention checks:** If the survey included instructed-response items, report pass rate.
  Apply a pre-specified exclusion rule (e.g., fail ≥ 1 of 2 attention checks).

Use the R `careless` package for LS and IRV, or implement in Python with `pandas` groupby.

**Why it matters:** Careless responding inflates measurement error, suppresses reliability, and
distorts factor structure. In a 48,448-respondent assessment, a four-index IER battery (MAD,
IRV, longstring, l_z) flagged 36.1% of the sample (Hong et al., 2020); multi-index batteries
reached higher sensitivity than any single index at controlled specificity.

**Remediation:** Report the number flagged by each index and the overlap. Do not automatically
exclude — run a sensitivity analysis. Report results with and without flagged respondents. If
conclusions change, this is [CRITICAL]. **Note:** IRV correlates with latent ability in
heterogeneous samples; low-ability respondents show naturally low variability. Where sample
heterogeneity is high, prefer lz (IRT-based) as the primary random-responding detector.

---

### 15. Missingness not characterized beyond counting [MODERATE to CRITICAL]

**Check:** For every variable with > 5% missing:
1. Compute per-variable missingness rates.
2. Create binary missingness indicators (1 = missing, 0 = observed) and correlate them with
   observed variables. Correlations > .15 between a missingness indicator and another variable
   suggest MAR on that variable — MNAR cannot be ruled out.
3. Run Little's MCAR test if *n* ≥ 50: in R, `naniar::mcar_test()`. A non-significant result
   does not prove MCAR — it fails to reject MCAR. Treat it as one data point only.
4. Visualize co-occurrence patterns: in Python, `missingno.matrix()` and `missingno.heatmap()`;
   in R, `naniar::vis_miss()`, `gg_miss_upset()`.

**Why it matters:** The choice between listwise deletion, pairwise deletion, and multiple
imputation is not arbitrary. Listwise deletion under MAR or MNAR produces biased estimates.
Multiple imputation (statsmodels MICE, `m` ≥ 20 imputations; or R `mice`) is valid under MAR
but not MNAR. No method corrects for MNAR without external data or strong assumptions.

**Remediation:** Apply the three-tier rule:
- < 5% missing and MCAR plausible → listwise deletion with a note.
- 5–30% missing and MAR plausible → MI via `statsmodels.imputation.mice.MICEData` or R `mice`
  with *m* ≥ 20 imputations. Pool results using Rubin's rules.
- > 30% missing → flag as a major limitation; MI results must be treated as exploratory.

Document which mechanism you assumed and why. Report the number of observations lost per
analysis. State explicitly: "We cannot rule out MNAR; multiple imputation assumes MAR, which
cannot be verified from the data alone."

---

### 16. Floor and ceiling effects ignored [MODERATE]

**Check:** For every IV and DV, report the percentage of respondents at the minimum and maximum
response option. Flag if ≥ 15% cluster at either extreme.

**Why it matters:** Floor and ceiling effects reduce variance and attenuate correlations with
other variables — a form of restricted range that suppresses true effect sizes. Non-normality
from ceiling/floor clustering violates OLS residual assumptions.

**Remediation:** Note explicitly in the Methods and Limitations sections. Consider ordinal or
robust regression. Do not interpret near-zero correlations from a ceiling-floored scale as
evidence of no relationship — the effect may be real but undetectable. If ≥ 30% are at one
extreme, the scale is unlikely to capture meaningful individual differences.

---

### 17. Qualtrics-specific traps not checked [CRITICAL for N/A; MODERATE for others]

**Check:** For every Qualtrics export, verify all four of the following:

**a. Three-row header anatomy.** Row 1 = Qualtrics field IDs (`Q1`, `Q2_1`); Row 2 = question
text; Row 3 = ImportId JSON. Use `skiprows=[1, 2]` in `pd.read_csv()` to preserve Row 1 as
headers and skip Rows 2–3. Verify this is what you have: `df.head(3)` on the raw file before
skipping.

**b. N/A-first → code-1 sequential-recode mechanism.** When an N/A or "Not Applicable" option
is listed first in a Qualtrics question, the default sequential recode assigns it code 1.
Substantive responses start at 2. This is the mechanism behind Pitfall 1 above. Confirm by
comparing the numeric export against the labeled export (or the original survey instrument).

**c. Silent "don't know" exclusion.** Qualtrics can automatically exclude "don't know" or
"prefer not to answer" choices from the numeric export unless the researcher explicitly unchecks
that option. Compare N in the labeled export vs. the numeric export. A discrepancy means
substantive non-answers are treated as missing without documentation.

**d. Post-launch recode freeze → non-sequential codes.** Recode values freeze at first response.
If answer choices were deleted and re-added after launch, the export will contain non-sequential
codes (e.g., 1, 3, 4 on a "3-option" scale). Check for gaps in the numeric codes on every
categorical variable. Non-sequential codes mean the survey was edited post-launch; confirm
with the researcher and re-verify all recodes.

**Why it matters:** Each of these traps is invisible in the numeric export alone. The only
reliable detection method is cross-referencing exports.

**Remediation:** Document all Qualtrics-specific recodes as explicit code with before/after value
counts. Establish a recode-freeze rule: once analysis begins, no further recode changes are
made to the active survey. If the survey was edited post-launch, obtain the complete recode
history from the researcher.

---

### 18. Multivariate outliers detected with classical Mahalanobis only [MODERATE]

**Check:** For pre-analysis multivariate outlier screening, compute robust Mahalanobis distance
using the Minimum Covariance Determinant (MCD) estimator. In Python:
`sklearn.covariance.MinCovDet(support_fraction=0.75).fit(X_scaled)`. Flag points exceeding
χ²(0.975, *p*) where *p* is the number of variables.

**Why it matters:** Classical Mahalanobis distance (MD) uses the sample mean and covariance
matrix, both of which are distorted by the outliers being detected — the masking problem.
Outliers can hide each other (masking) or cause clean points to be falsely flagged (swamping).
MCD finds the subset of *h* observations whose covariance matrix has the smallest determinant,
producing robust location and scatter estimates immune to masking (Leys et al., 2018).

**Remediation:** Use MCD-based robust MD as the primary multivariate screening method. Report
how many cases were flagged. Apply Item 8 logic: refit with and without flagged cases; report
both. Never delete based solely on MD without theoretical review of those cases.

---

### 19. Exclusion decisions not in executable code [CRITICAL for reproducibility]

**Check:** Can every row exclusion be traced to a specific line of code? Prose descriptions such
as "we excluded 4 participants who failed the attention check" are not reproducible. Verify that
each exclusion is expressed as a code statement with before/after row counts printed.

**Why it matters:** Prose-only exclusion records cannot be reproduced — a third party cannot
confirm which rows were dropped or whether the criterion was applied correctly. Bakker &
Wicherts (2014) found that 41% (14 of 34) of the articles they checked contained at least one
discrepancy between the reported sample size and the reported degrees of freedom — evidence of
unreported removal.

**Remediation:** Every exclusion must be a code statement:

```python
n_before = len(df)
df = df[df['att_check_score'] >= 2]
n_after = len(df)
print(f"Excluded {n_before - n_after} rows (failed attention check). N: {n_before} → {n_after}")
```

Post-hoc exclusions (not preregistered) require a sensitivity analysis with the full sample.
Document whether each exclusion was pre-specified or post-hoc.

---

### 20. Codebook absent or unverified [MODERATE to CRITICAL]

**Check:** Does the dataset come with a codebook or data dictionary recording: variable name,
variable label, source question text, value labels (all numeric codes mapped to text), missing
value codes, and any filter/universe logic ("asked only if Q3 = Yes")? If not present, can it
be reconstructed?

**Why it matters:** Without a codebook, all variable-to-construct mappings are unverified
assumptions. Pitfall 1 (N/A-as-score), Pitfall 3 (phantom scales), and Pitfall 4 (scale
misdescription) are undetectable without knowing what each column actually measures. A dataset
without a codebook cannot be fully audited.

**Remediation:** If no codebook is provided, request the survey instrument before proceeding.
If it is unavailable, reconstruct a provisional codebook from column names and labeled exports
and confirm it with the user before running any analysis. Mark all findings as provisional
until the codebook is verified. DDI Codebook v2 minimum fields: variable name, variable label,
source question text, value labels, missing value codes, filter logic.

---

## Critique Mode (No Raw Data Available)

When you are in **Critique** mode (paper only, no dataset), the following checks are
text-accessible. Use them systematically before listing what cannot be verified.

### Text-accessible checks

| Check | Method |
|---|---|
| **df plausibility** | Does reported df match reported N? For *t*-tests: df = *n*₁ + *n*₂ − 2 (independent) or *n* − 1 (paired). Mismatches reveal unreported exclusions. |
| **p-vs-statistic agreement** | Recompute p from the test statistic and df: `scipy.stats.t.sf(abs(t), df) * 2` for two-tailed. Mismatches reveal copy-paste errors or rounding to significance. |
| **Scale-range consistency** | Does the reported mean fall within the reported scale range? A reported mean of 4.2 on a "1–5 scale" is inconsistent if min/max show a narrower range. |
| **Phantom-scale detection** | Does the Methods section claim a multi-item scale? Check whether α is reported. If α is absent for a claimed multi-item scale, ask whether it is phantom. |
| **Suppression signal** | Does a variable described as weakly correlated with the DV appear as a significant predictor in regression? Check the correlation matrix against the regression table. |
| **Causal language scan** | Search for: drives, causes, produces, leads to, impacts, results in. Each occurrence in cross-sectional data is a flag. |
| **Effect-size magnitude consistency** | Is the reported effect size (d, η², R²) consistent with the reported N and p-value? Use `pingouin.compute_effsize()` or effect-size conversion formulas to cross-check. |
| **Statistic reconciliation (when data ARE available)** | Before declaring any reported statistic irreproducible, hunt for the mapping that produces it: match reported means/SDs to candidate columns, and re-try under plausible-but-flawed choices (N/A codes scored, Student's t instead of Welch, duplicates included, listwise vs. pairwise n). Report the reproducing mapping, then correct it. |
| **CI width plausibility** | Are reported CIs plausibly narrow or wide given the sample size? Suspiciously narrow CIs for small samples warrant a recomputation check. |

### Cannot be verified without raw data (state these explicitly)

- Actual missingness rates and MCAR/MAR/MNAR mechanism
- Qualtrics recode structure (N/A-as-1 trap, post-launch edits)
- Duplicate respondents
- Careless responding prevalence (longstring, IRV, response time)
- Item-level distributions (floor/ceiling effects, out-of-range values)
- Reverse-coding accuracy (item-total correlations)
- Cook's Distance and multivariate outlier status
- Actual scale items (phantom-scale detection is partial from text alone)
- Internal consistency on the current sample (only cited α is available)

State these gaps explicitly in the audit report: "The following checks require raw data and
cannot be completed in Critique mode."

---

## Key Sources

1. Meade & Craig (2012) — Identifying Careless Responses: https://psycnet.apa.org/record/2012-10015-001
2. Hong, M., Steedle, J. T., & Cheng, Y. (2020). Methods of detecting insufficient effort responding: Comparisons and practical recommendations. *Educational and Psychological Measurement, 80*(2), 312–345. https://pmc.ncbi.nlm.nih.gov/articles/PMC7047258/
3. Leys, C., Klein, O., Dominicy, Y., & Ley, C. (2018). Detecting multivariate outliers: Use a robust variant of the Mahalanobis distance. *Journal of Experimental Social Psychology, 74*, 150–156. doi:10.1016/j.jesp.2017.09.011 (author-year citation; page not independently fetched)
3b. Lakshmi, R., & Sajesh, T. A. (2024). A robust distance-based approach for detecting multidimensional outliers. *Journal of Applied Statistics, 52*(6), 1278–1298. https://pmc.ncbi.nlm.nih.gov/articles/PMC12035934/
4. Bakker, M., & Wicherts, J. M. (2014). Outlier removal and the relation with reporting errors and quality of psychological research. *PLoS One, 9*(9), e103360. https://pmc.ncbi.nlm.nih.gov/articles/PMC4114807/
4b. John, L. K., Loewenstein, G., & Prelec, D. (2012). Measuring the prevalence of questionable research practices with incentives for truth telling. *Psychological Science, 23*(5), 524–532. (38% figure verified via its quotation in Bakker & Wicherts, 2014)
5. naniar — mcar_test reference: https://rdrr.io/github/njtierney/naniar/man/mcar_test.html
6. naniar — Getting Started (CRAN): https://cran.r-project.org/web/packages/naniar/vignettes/getting-started-w-naniar.html
7. Qualtrics — Understanding Your Dataset: https://www.qualtrics.com/support/survey-platform/data-and-analysis-module/data/download-data/understanding-your-dataset/
8. Qualtrics — Recode Values: https://www.qualtrics.com/support/survey-platform/survey-module/question-options/recode-values/
9. Crystal Lewis — How to export analysis-ready survey data: https://cghlewis.com/blog/survey_data/
10. The Analysis Factor — How to Diagnose the Missing Data Mechanism: https://www.theanalysisfactor.com/missing-data-mechanism/
