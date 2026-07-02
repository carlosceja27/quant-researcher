# Dataset Auditing Best-Practice Brief
**Domain:** Survey dataset auditing — missingness, outliers, careless responding, measurement checks, codebooks, Qualtrics export format  
**Prepared for:** `quant-researcher` skill upgrade — affects SKILL.md Steps 1–2  
**Access date:** 2026-07-02  

---

## Findings by Topic

---

### 1. Missingness Patterns and Diagnosis (MCAR / MAR / MNAR)

#### 1.1 The three mechanisms

- **MCAR (Missing Completely at Random):** No relationship between missingness and any observed or unobserved value. Listwise deletion is unbiased under MCAR but reduces power.
- **MAR (Missing at Random):** Missingness is systematically related to *observed* variables but not to the unobserved value itself. Multiple imputation and maximum likelihood are valid under MAR.
- **MNAR (Missing Not at Random):** Missingness is related to the unobserved value (e.g., the sickest patients drop out; the lowest-income respondents skip income questions). The Analysis Factor (theanalysisfactor.com) notes: "The only true way to distinguish MNAR from MAR is to measure some of that missing data." This is frequently impossible, requiring substantive judgment.

*Confidence: Established — taxonomy is foundational; source: theanalysisfactor.com, accessed 2026-07-02.*

#### 1.2 Little's MCAR test — what it does and what it cannot do

Little's (1988) test produces a chi-squared statistic testing the null hypothesis that data are MCAR. It is implemented in R as `naniar::mcar_test()` (which returns statistic, df, p-value, and missing-patterns count; source: rdrr.io/github/njtierney/naniar/man/mcar_test.html, accessed 2026-07-02) and in SPSS natively.

**Established criticisms** (source: diversification.com/term/little's-mcar-test, accessed 2026-07-02):

| Limitation | Detail |
|---|---|
| Cannot identify which variable drives violation | Test gives a single omnibus result; does not name the auxiliary variable |
| Low power in small samples or weak relationships | May fail to detect MAR/MNAR when relationship is subtle |
| Cannot prove MCAR | Non-significant result does not confirm MCAR; only fails to reject |
| Cannot distinguish MAR from MNAR | Rejection means "not MCAR" — could be either mechanism |
| Misses covariance-based violations | Assumes common covariance matrix across missingness patterns; covariance-based departures are invisible |
| Normality assumption | Results are unreliable for non-normal variables in small samples |

**Practical supplement:** Create binary dummy indicators (1 = missing, 0 = observed) and correlate them with observed variables (t-tests, chi-square). If missingness on variable X correlates with the value of variable Y, X is at least MAR on Y — and MNAR cannot be ruled out without external data (theanalysisfactor.com).

#### 1.3 Visualizing missingness

The `naniar` R package (Tierney) provides a tidy-data-compatible grammar of missingness built on ggplot2. Key functions (source: cran.r-project.org/web/packages/naniar/vignettes/getting-started-w-naniar.html, accessed 2026-07-02):

- `vis_miss()` — binary heatmap of all missing cells across the dataset; reveals column-level and row-level clustering  
- `gg_miss_var()` — bar chart ranking variables by % missing  
- `gg_miss_upset()` — UpSet plot showing which variables tend to be missing *together* (co-occurrence matrix)  
- `geom_miss_point()` — scatter plot that makes NAs visible by plotting them 10% below the minimum; reveals whether missingness on Y correlates with values of X  
- `gg_miss_fct()` — stratified heatmap by a factor variable; reveals whether missingness is higher in one demographic group  

*Confidence: Established — naniar is a CRAN-stable, peer-reviewed package with documented methodology.*

---

### 2. Outlier and Influence Detection

#### 2.1 Univariate outliers

Standard approach: flag values beyond ±3 SD from the mean, or use interquartile range (IQR) fences (Q1 − 1.5×IQR, Q3 + 1.5×IQR). For highly skewed variables (e.g., count DVs), use log-scale or robust alternatives.

**The danger of routine deletion:** Simester et al. / Leys et al. confirm that ad hoc post-hoc outlier deletion inflates Type I error. John et al. (cited in the PMC outlier article, pmc.ncbi.nlm.nih.gov/articles/PMC4114807, accessed 2026-07-02) found 38% of researchers admitted to deciding on exclusions after observing results. In 41% of articles claiming no exclusions, sample size discrepancies in degrees-of-freedom suggested unreported removal had occurred. The remedy is preregistered, criterion-based exclusion rules defined before data collection.

#### 2.2 Multivariate outliers — classical vs. robust Mahalanobis distance

Classical Mahalanobis distance (MD) uses the sample mean and covariance matrix — both are sensitive to the very outliers being detected ("masking": outliers hide each other; "swamping": clean points are falsely flagged).

**Robust alternative — Minimum Covariance Determinant (MCD):** Finds the subset of *h* observations whose covariance matrix has the smallest determinant, yielding robust location and scatter estimates. The Robust Variant Mahalanobis Distance (RVMD; Leys et al.) uses MCD. Recommended chi-square cutoff for flagging: χ²(0.975, p) or the adapted cutoff χ²₀.₉₅,ₚ × median(RMD) / χ²₀.₅,ₚ (source: pmc.ncbi.nlm.nih.gov/articles/PMC12035934, accessed 2026-07-02).

In the context of careless responding, Mahalanobis D flags multivariate outliers who are unusual *across all items simultaneously* — a different signal than longstring (which catches same-response patterns). See Section 3 below for how MD fits within the multi-index approach.

*Confidence: Established — MCD and RVMD are well-validated in psychometric literature; Leys et al. (2018) is widely cited in social/survey science.*

#### 2.3 Cook's Distance and influential observations

Cook's Distance D > 4/n flags cases that exert disproportionate leverage on regression estimates. With small N (< 50), a single influential case can flip sign, significance, and direction of a coefficient. This check belongs in Step 3 (assumption checks), before finalizing results — the skill's SKILL.md already includes this at Step 3, line 99. Key addition: **always report which cases were flagged and what happened when they were removed** (sensitivity analysis), rather than silently deleting and re-running.

*Confidence: Established.*

---

### 3. Careless / Insufficient-Effort Responding (IER)

#### 3.1 Why it matters

Careless responding inflates measurement error, reduces reliability, and distorts factor structure. One study found 36.1% of real survey respondents flagged by a four-method IER detection battery (pmc.ncbi.nlm.nih.gov/articles/PMC7047258, accessed 2026-07-02). Removal of flagged respondents substantially improved predictive validity (bias/RMSE reductions from 0.150 to < 0.025) but had inconsistent effects on reliability coefficients.

#### 3.2 Detection indices — established

**Meade & Craig (2012)** — "Identifying Careless Responses in Survey Data," *Psychological Methods*, 17(3), 437–455 (psycnet.apa.org/record/2012-10015-001) — is the canonical reference. They identified two distinct response patterns: **random** (low consistency) and **nonrandom** (systematic but content-ignoring, e.g., all same response).

Indices and their targets (primary reference: pmc.ncbi.nlm.nih.gov/articles/PMC7047258; R package `careless` on CRAN):

| Index | What it detects | Notes |
|---|---|---|
| **Longstring (LS)** | Maximum run of consecutive identical responses | Best at detecting same-response patterns; 100% sensitivity when ≥50% of items are affected |
| **Intra-individual Response Variability (IRV)** | Standard deviation of responses within person | Low IRV = straight-lining; high IRV = random noise; detects both ends of the distribution |
| **Even-Odd Consistency (EO)** | Within-scale agreement between odd and even items | Requires scale structure; sensitive to psychometric-level inattention |
| **Psychometric Antonyms (PA)** | Agreement with conceptually opposite item pairs | Flags respondents who endorse contradictory items at rates above chance |
| **Psychometric Synonyms (PS)** | Consistency across conceptually similar items | — |
| **Mahalanobis Distance (MD)** | Multivariate outliers across all items | Useful as complementary check; overlaps with IRV signal |
| **Standardized Log-Likelihood (lz)** | IRT-based person-fit statistic | Best single detector for random responding; recommended cutoff z < −2.326 |
| **Response Time** | Total or per-page completion time | Too-fast completion suggests inattention; non-linear relationship with careless responding; Meade & Craig (2012) found it did not load cleanly onto a careless-responding factor |

**Bot detection in online panels:** reCAPTCHA, response-time filters (e.g., < 30 minutes total for a long survey), attention check items (instructed-response items), and IP/geolocation deduplication are established first-line defenses. These are platform-level, not post-hoc analysis indices.

#### 3.3 Best-subset recommendation

Rather than applying all indices ("kitchen sink"), the best-subset approach combining **MAD + IRV + LS + lz** maintains specificity ≥ 0.95 while achieving comparable sensitivity to using all six indices. PA and MD provide redundant flagging in most conditions (pmc.ncbi.nlm.nih.gov/articles/PMC7047258).

**Important caveat (contested):** IRV correlates with latent ability/trait level — low-ability respondents have naturally low response variability. For heterogeneous-ability samples, `lz` is preferred over IRV as the primary detector.

Recent work (Schroeders et al., 2022, journals.sagepub.com/doi/full/10.1177/00131644211004708; Behavior Research Methods 2024, pmc.ncbi.nlm.nih.gov/articles/PMC11525390) extends detection to machine learning methods and confirms that indirect indices generally outperform direct measures (attention checks) in accuracy.

*Confidence: Established for LS, EO, lz as reliable individual indicators. Contested: optimal threshold values and best-subset composition depend on instrument length and careless-response type.*

---

### 4. Distributional and Measurement Checks

#### 4.1 Floor and ceiling effects / restricted range

A floor effect occurs when scores cluster at the bottom of the scale; a ceiling effect when they cluster at the top. Both reduce variance and attenuate correlations with other variables — a form of restricted range that suppresses true effect sizes. Common diagnostic threshold: **≥ 10–15% of respondents at the lowest or highest response option** signals a potential effect (researcherslife.com/ceiling-and-floor-effect; methods.sagepub.com/ency/edvol/the-sage-encyclopedia-of-communication-research-methods, both accessed 2026-07-02).

Consequences:
- Reduced variance → attenuated correlations → effects appear smaller than they are
- Non-normality of residuals → OLS assumptions violated
- Restricted range limits generalizability

Diagnosis: examine frequency distributions for the DV and each Likert-scale IV before running any test. Skewness and kurtosis statistics flag non-normality formally; visual inspection (histogram, boxplot) catches ceiling/floor faster.

Remedy: note explicitly in the Methods and Limitations; consider ordinal/robust regression; do not treat a heavily right-skewed frequency count as normally distributed.

*Confidence: Established — ceiling/floor effects are a foundational measurement concept.*

#### 4.2 Scale misdescription

The skill's SKILL.md already flags "phantom scales" (Pitfall #3) and "scale misdescription" (Pitfall #4). The related measurement check: verify that the *response options as exported* match the *response scale described in the Methods section*. Common discrepancy: author describes a "1–7 Likert scale" but the export shows values 1–5 because the question was a 5-point scale (or because Qualtrics recoded choices with N/A as 1 and substantive answers at 2–6).

---

### 5. Data Leakage Concepts in Survey Analysis

In the statistical-analysis context (not ML pipelines), the relevant form of data leakage is **selection/peeking effects**:

- **Outcome-contingent exclusion:** Removing participants after observing their effect on results (addressed in Section 2.3 above; John et al., 38% admission rate).
- **Specification search / garden of forking paths:** Running multiple model specifications and reporting only the one that is significant. Gelman & Loken (2013) describe this as inflating α beyond the nominal level even without formal p-hacking.
- **Auxiliary variable contamination:** Including variables in a regression that were selected because they improved fit in the current sample — a form of over-fitting that inflates R² and biases coefficients.

The remedy for all three is **preregistration** of exclusion criteria, model specification, and variable selection rules before data analysis begins. For secondary data analysis (when preregistration before collection is impossible), researchers should document any prior analyses conducted and treat the current analysis as confirmatory only if it was not informed by the data (pmc.ncbi.nlm.nih.gov/articles/PMC7079740, accessed 2026-07-02).

*Confidence: Established for the peeking/selection problem; the "garden of forking paths" framing is well-accepted though contested in exact prevalence estimates.*

---

### 6. Data Dictionaries and Codebooks

#### 6.1 What a minimal good codebook records (DDI-informed)

The DDI (Data Documentation Initiative) Codebook (v2) is the international standard for documenting static survey datasets. DDI Lifecycle (v3) covers the full data lifecycle. Source: formpl.us/blog/ddi-standard-specification-for-surveys-a-complete-guide (accessed 2026-07-02); dcc.ac.uk/resources/metadata-standards/ddi-data-documentation-initiative (accessed 2026-07-02).

**Minimum required fields per variable** (DDI Codebook-aligned):

| Element | Example |
|---|---|
| Variable name | `SMF_freq` |
| Variable label | "Social media frequency of use (past week)" |
| Variable definition | Narrative description of the construct measured |
| Source question text | Exact wording of the survey item as presented to respondents |
| Data type | Numeric / String / Date |
| Response scale / value labels | 1 = Never, 2 = Rarely, 3 = Sometimes, 4 = Often, 5 = Always |
| Missing value codes | Blank = not shown to respondent; -99 = seen but not answered; 99 = refused |
| Universe / filter logic | "Asked only of respondents who answered Q3 = Yes" |
| Unit of measurement | Occurrences per week / years / $ |
| Notes on recoding | "N/A option (original code 1) recoded to system missing before analysis" |

Crystal Lewis's practical guide (cghlewis.com/blog/survey_data, accessed 2026-07-02) adds: build the data dictionary *before* building the survey; rename variables from Q1/Q2 to meaningful names in Qualtrics *before* data collection; and document all recode decisions at the time they are made, not after analysis.

*Confidence: Established — DDI Codebook is an ISO-endorsed international standard.*

---

### 7. Qualtrics Export Format Specifics

#### 7.1 CSV header row structure

Official Qualtrics documentation (qualtrics.com/support/…/understanding-your-dataset/, accessed 2026-07-02) confirms:

> CSV/TSV exports contain **3 header rows** before respondent data begins on row 4.

| Row | Contents |
|---|---|
| Row 1 | Internal Qualtrics field IDs (e.g., `EndDate`, `Q1`, `Q2_1`) |
| Row 2 | Human-readable field names / question text (e.g., "End Date", "How often do you use…?") |
| Row 3 | **Import IDs** — technical identifiers used to re-import data back into Qualtrics |
| Row 4+ | Respondent data (one row per respondent, oldest first) |

**In Python/pandas:** `pd.read_csv(..., skiprows=[1, 2])` preserves Row 1 as the header and skips Rows 2–3 (the description and ImportId rows). This is already documented in the skill's SKILL.md Tool Usage table.

**Recent platform change:** For surveys created after June 8, 2026, embedded data fields with names longer than 45 characters receive a hashed internal ID in the ImportId row (Row 3) rather than the first 45 characters of the field name.

#### 7.2 Metadata columns (system variables, rows 4+)

Before question responses, each row includes system variables: `StartDate`, `EndDate`, `Status`, `IPAddress`, `Duration (in seconds)`, `Finished`, `Progress`, `RecordedDate`, `ResponseId`, `RecipientLastName`, `RecipientFirstName`, `RecipientEmail`, `ExternalDataReference`, `LocationLatitude`, `LocationLongitude`, `DistributionChannel`, `UserLanguage`. These are not survey responses and must be excluded from any scale computation.

`Duration (in seconds)` is the primary source for response-time-based IER screening (Section 3.2).

#### 7.3 Choice recode gotchas

*Source: qualtrics.com/support/…/recode-values/ and cghlewis.com/blog/survey_data/, both accessed 2026-07-02.*

1. **Default recode:** Qualtrics assigns recode values sequentially by creation order — first choice = 1, second = 2, etc.
2. **Post-launch freeze:** Once data collection begins, recode values freeze. If an answer choice is deleted and a new one added, the new choice receives the *next sequential number* (e.g., if Yellow is deleted from a 1-3 list and Orange is added, Orange = 4, leaving a gap). The exported data may contain non-sequential codes that look like Likert responses but aren't.
3. **N/A / "Not applicable" options:** When an N/A option is included as the first answer choice, it is assigned recode value **1** by default. Substantive responses are then coded 2, 3, 4, … The exported numeric data will show 1s that mean "N/A" alongside 2–6 that mean low-to-high frequency. **This is the Qualtrics trap documented in the skill's SKILL.md.** There is no automatic warning in the export; detection requires comparing the numeric export against the labeled export, or reading the survey instrument.
4. **"Don't know" exclusion:** Qualtrics can automatically exclude "don't know" or "prefer not to answer" choices from the export (treating them as missing) unless the researcher explicitly unchecks that option. This means their missingness is invisible unless the labeled export is compared.
5. **Recode changes affect all future exports retroactively.** If a researcher changes recode values after collection (allowed), all re-downloads will reflect the new values — creating a version-control risk if the change is undocumented.
6. **Scoring columns (SC0, SC1, …):** These are sum scores Qualtrics computes based on recode values, not averages. If a researcher uses these instead of computing composites from raw items, and N/A responses are not excluded, N/A-as-1 inflates the sum.

*Confidence: Established — sourced from official Qualtrics documentation.*

---

## Established vs. Contested

### Established (strong consensus, stable guidance)

- Three-mechanism taxonomy of missingness (MCAR/MAR/MNAR) and associated imputation strategies
- naniar visualization workflow as best practice for missingness exploration
- Little's test as a supporting — not definitive — diagnostic tool
- Longstring and EO consistency indices as reliable IER detectors
- Robust Mahalanobis (MCD-based) outperforming classical MD for multivariate outlier detection
- Preregistration of exclusion criteria as the standard remedy for outcome-contingent deletion
- DDI Codebook as the international standard for survey variable documentation
- Qualtrics CSV three-row header structure and sequential recode defaults
- N/A-as-1 coding trap in Qualtrics exports
- Floor/ceiling effects threshold (~10–15%) as a practical diagnostic

### Contested or context-dependent

- **Little's test p-value interpretation:** Some methodologists treat non-significance as evidence of MCAR; this is incorrect (cannot prove the null). Treat as one data point only.
- **Optimal IER detection thresholds:** Parametric bootstrap thresholds from Curran (2016) depend on instrument length (27/54/108 items); cannot be applied blindly to arbitrary surveys.
- **IRV as an IER index:** Correlates with latent ability in heterogeneous samples — low-ability respondents show naturally low variability, producing false positives.
- **Outlier deletion effect on reliability:** Removal of careless responders sometimes inflates and sometimes deflates Cronbach's α depending on the proportion and type of IER; no universal direction.
- **MAR vs. MNAR distinction in practice:** Entirely determined by substantive knowledge and domain theory; statistical tests cannot resolve it.

---

## Sources

All URLs actually fetched (access date 2026-07-02 for all):

1. Qualtrics — "Understanding Your Dataset": https://www.qualtrics.com/support/survey-platform/data-and-analysis-module/data/download-data/understanding-your-dataset/
2. Qualtrics — "Export Formats": https://www.qualtrics.com/support/survey-platform/data-and-analysis-module/data/download-data/export-formats/
3. Qualtrics — "Recode Values": https://www.qualtrics.com/support/survey-platform/survey-module/question-options/recode-values/
4. Qualtrics — "Exporting Response Data": https://www.qualtrics.com/support/survey-platform/data-and-analysis-module/data/download-data/export-data-overview/
5. The Analysis Factor — "How to Diagnose the Missing Data Mechanism": https://www.theanalysisfactor.com/missing-data-mechanism/
6. naniar — mcar_test function reference: https://rdrr.io/github/njtierney/naniar/man/mcar_test.html
7. naniar — Getting Started vignette (CRAN): https://cran.r-project.org/web/packages/naniar/vignettes/getting-started-w-naniar.html
8. Little's MCAR test — term definition with criticisms: https://diversification.com/term/little's-mcar-test
9. Meade & Craig (2012) — "Identifying Careless Responses in Survey Data," *Psychological Methods*: https://psycnet.apa.org/record/2012-10015-001
10. Curran (2016/PMC) — "Methods of Detecting Insufficient Effort Responding: Comparisons and Practical Recommendations": https://pmc.ncbi.nlm.nih.gov/articles/PMC7047258/
11. `careless` R package — IRV function documentation: https://rdrr.io/cran/careless/man/irv.html
12. Schroeders et al. (2022) — "Detecting Careless Responding Using Stochastic Gradient Boosting": https://journals.sagepub.com/doi/full/10.1177/00131644211004708
13. Behavior Research Methods (2024) — "Careless responding detection revisited": https://pmc.ncbi.nlm.nih.gov/articles/PMC11525390/
14. PMC — "Outlier Removal and Reporting Errors in Psychology": https://pmc.ncbi.nlm.nih.gov/articles/PMC4114807/
15. PMC — "Recommendations for Transparency of Analysis of Preexisting Data Sets": https://pmc.ncbi.nlm.nih.gov/articles/PMC7079740/
16. PMC — "Robust distance-based multidimensional outlier detection": https://pmc.ncbi.nlm.nih.gov/articles/PMC12035934/
17. SAGE Encyclopedia — "Errors of Measurement: Ceiling and Floor Effects": https://methods.sagepub.com/ency/edvol/the-sage-encyclopedia-of-communication-research-methods/chpt/errors-measurement-ceiling-floor-effects
18. ResearchersLife — "Ceiling and Floor Effect": https://researcherslife.com/ceiling-and-floor-effect/
19. Crystal Lewis — "How to export analysis-ready survey data": https://cghlewis.com/blog/survey_data/
20. Formpl.us — "DDI Standard & Specification For Surveys": https://www.formpl.us/blog/ddi-standard-specification-for-surveys-a-complete-guide
21. DCC — "DDI Data Documentation Initiative": https://www.dcc.ac.uk/resources/metadata-standards/ddi-data-documentation-initiative
22. UN Stats — "Standards and Good Practice for Survey Data Documentation" (ISWGHS PDF): https://unstats.un.org/iswghs/documents/ISWGHS-metadata-20221123.pdf

---

## Implications for the Skill

### [CORE] — Directly strengthens Steps 1–2 of SKILL.md

| # | Implication | Affected file | Change type |
|---|---|---|---|
| C1 | **Qualtrics 3-row header structure is confirmed.** Rows 1–3 are internal IDs / question text / ImportId; row 4 is first respondent. The skill's `skiprows=[1, 2]` guidance (SKILL.md Tool Usage table) is correct. Add explicit note: "this yields Row 1 (Q1, Q2…) as column headers and skips the human-readable text and ImportId rows." | SKILL.md Step 1 | Clarifying note |
| C2 | **N/A-as-1 Qualtrics trap is mechanistically confirmed.** Default recode assigns 1 to the first answer choice. If N/A is the first choice, it gets code 1; substantive responses start at 2. Add to Step 1: *check whether the frequency distribution of value 1 is plausibly a "Never" group or is an N/A group by comparing to the labeled export or the survey instrument.* | SKILL.md Step 1, Pitfall #1 | Expand existing trap description |
| C3 | **"Don't know" silent exclusion.** Qualtrics can silently treat "don't know" responses as missing in numeric exports. Step 1 audit should explicitly check: do N-respondents in the labeled export match N in the numeric export? A discrepancy indicates silent exclusion of a substantive response category. | SKILL.md Step 1 | New check |
| C4 | **Post-launch recode freeze + version risk.** Recode values freeze at first response. Add a check: compare the column count and recode structure in the export to what the codebook or survey instrument describes. Non-sequential codes (e.g., 1, 3, 4 on a "3-option scale") indicate post-launch edits. | SKILL.md Step 1 | New check |
| C5 | **Missingness visualization before imputation decisions.** Steps 1–2 should include `vis_miss()` / `gg_miss_var()` / `gg_miss_upset()` from naniar (or equivalent Python `missingno` library) to reveal column-level and co-occurrence patterns before any decision about listwise deletion vs. imputation. | SKILL.md Step 1 | New sub-step |
| C6 | **Little's MCAR test: use as one signal, not a verdict.** The skill should state explicitly: "Little's test cannot prove MCAR, cannot distinguish MAR from MNAR, and has low power for subtle violations. Supplement with dummy-variable correlation tests: create 0/1 missingness indicators for each variable with >5% missing and correlate them with other observed variables." | SKILL.md Step 1 or audit-checklist.md | New guidance |
| C7 | **IER detection indices belong in Step 2 codebook audit.** Before constructing composites, flag careless responders using at minimum: (a) longstring — max consecutive identical response; (b) IRV — within-person SD across all items; (c) response time (`Duration` column, always present in Qualtrics exports). Recommend flagging threshold: IRV < 0.3 or longstring > 10 consecutive identical responses as soft flags warranting inspection. Report how many respondents were flagged and whether including/excluding them changes conclusions. | SKILL.md Step 2 | New sub-step |
| C8 | **Minimal codebook elements for Step 2 audit.** When auditing a dataset without a codebook, the skill should note what is missing and what is needed: variable name, variable label, source question text, value labels (all numeric codes mapped to text), missing value codes, and any filter/universe logic ("asked only if Q3 = Yes"). A dataset without these elements cannot be audited without the original survey instrument. | SKILL.md Step 2 | Expand existing guidance |
| C9 | **Floor/ceiling check in Step 2.** Add a distributional check for each IV and DV: report the % of respondents at the minimum and maximum response. If ≥ 15% are at either extreme, flag it with the consequence (attenuated correlations, restricted range, non-normality). | SKILL.md Step 2 | New check |
| C10 | **Robust Mahalanobis (MCD-based) preferred over classical MD.** The skill's Step 3 already mentions Cook's D and influential observations. For pre-analysis multivariate outlier screening (before regression), recommend robust MD over classical MD, noting: classical MD is corrupted by the outliers it is trying to detect (masking effect). In Python, `sklearn.covariance.MinCovDet` implements MCD. | SKILL.md Step 3 | Enhancement to existing Cook's D guidance |

### [CONTEXT] — Background knowledge the skill can apply situationally

| # | Implication | Affected file |
|---|---|---|
| X1 | **MAR vs. MNAR distinction is a judgment call, not a statistical test.** When writing limitations for a study with > 5% missing on any variable, the correct framing is: "We cannot rule out MNAR; multiple imputation assumes MAR, which cannot be verified." | SKILL.md Step 5 (Interpret) |
| X2 | **Preregistration as gold standard for exclusion decisions.** When auditing student work, check whether outlier exclusion criteria were defined before analysis. If not, flag the risk of outcome-contingent exclusion even if it was not intentional. | SKILL.md Pitfall #8, audit-checklist.md |
| X3 | **Outcome-contingent deletion underreported.** 41% of articles claiming no exclusions showed evidence of unreported removal (degrees-of-freedom mismatch). The skill should cross-check reported N against degrees of freedom in every table as part of the audit. | SKILL.md audit-checklist.md |
| X4 | **IRT-based lz is the best single IER detector for random responding** but requires IRT model fitting; not always practical for one-time surveys. For pragmatic audits, LS + IRV + response time covers the most common IER types with minimal infrastructure. | SKILL.md Step 2 |
| X5 | **DDI Codebook v2 is the reference standard** for survey documentation in archival and replication contexts. For student researchers: the practical floor is source question text + value labels + missing value codes for every variable used in analysis. | SKILL.md Step 2 |
