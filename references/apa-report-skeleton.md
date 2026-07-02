# APA 7 Report Skeleton with JARS-Quant Extensions

Use this scaffold for every full report produced in Analyze, Audit & Reproduce, or Plan mode.
The 12-section outline below is the baseline. Extended fields added by this upgrade are marked
**[JARS-Quant]** or **[Extended]**. Statistical notation rules and a condensed JARS-Quant
checklist follow the skeleton.

---

## Report Structure

```
Title Page
Abstract
Introduction / Literature Review
Method
  Participants
  Measures
  Procedure
  Data Analysis                          [JARS-Quant]
Results
  Audit Summary (Audit & Reproduce mode) [Extended]
  Descriptive Statistics
  Assumption Checks
  Primary Analyses
  Secondary Analyses
  Exploratory / Supplementary Analyses
Discussion
  Interpretation
  Practical Implications
  Limitations
  Future Research
References
Appendices / Supplementary Materials     [Extended]
```

---

## Section Details

### Title Page

Include: study title, author(s), institutional affiliation, date. For student papers: course
name and instructor. For manuscripts: author note with funding source, data availability
statement, and correspondence information.

---

### Abstract (150–250 words)

Cover: (1) purpose and design, (2) participants (*N*, key demographics), (3) primary measures,
(4) main findings with effect sizes, (5) conclusions and practical implications. Do not report
bare p-values in the abstract — include at minimum one effect size for the primary finding.

---

### Introduction / Literature Review

State the theoretical framework, review relevant prior work (cite using web-verified sources
only — never cite from memory), identify the gap, and state your research questions or
hypotheses. Label each hypothesis as primary, secondary, or exploratory before presenting it.
**[JARS-Quant]**

---

### Method

#### Participants — Recruitment Flow **[JARS-Quant]**

Follow this sequence:

1. **Recruited N:** Total number approached, solicited, or enrolled. State the recruitment
   method (convenience sample, MTurk, university panel, etc.) and any eligibility criteria.
2. **Excluded *n* (with reasons):** For each exclusion criterion, report the number removed and
   the criterion used. Example: "27 were excluded for failing ≥1 attention check; 4 for
   completing in < 30 seconds; 3 for duplicate ResponseId." Each exclusion must trace to a
   code statement with before/after row counts.
3. **Final analytic N:** The sample retained for analysis. State whether this N differs across
   analyses (listwise deletion) and report per-analysis *n* in the Results tables.
4. **Demographics:** *M* and *SD* for age; percentages for gender, race/ethnicity, education.
   Note restricted range or skew that limits generalizability.
5. **Preregistration statement:** "This study was [preregistered at OSF (URL) on DATE / not
   preregistered]. Analyses not specified in the preregistration are labeled exploratory."
   **[JARS-Quant required]**

#### Measures

For every scale or item: (a) construct name, (b) source (author, year), (c) number of items,
(d) actual response scale with endpoints spelled out — not "Likert scale" but "1 (*Never*) to
5 (*Always*)," (e) Cronbach's α on the current sample with 95% CI via `pingouin.cronbach_alpha()`,
(f) whether any items were reverse-coded, and (g) composite construction method (mean vs. sum).
Do not cite only published α values — compute α for the current sample.

Note McDonald's ω as the preferred reliability index for non-essentially-tau-equivalent scales;
compute via R `psych::omega`, JASP, or jamovi if available. When only α is available, report it
with the caveat that it is a lower bound under congenerity.

#### Procedure

Describe data collection: setting, platform (e.g., Qualtrics), protocol, and any
counterbalancing. For Qualtrics data, note that exports include a 3-row header (field IDs /
question text / ImportId) and that `skiprows=[1, 2]` in `pd.read_csv()` preserves field IDs as
column headers while skipping the description and ImportId rows.

#### Data Analysis **[JARS-Quant — required subsection]**

Include all of the following:

1. **Software and versions:** State the platform and package versions used, e.g., "Analyses were
   conducted using Python 3.14 with pandas 2.x, scipy 1.x, statsmodels 0.x, and pingouin 0.6.x
   (as of 2026-07)." Print exact versions at runtime: `import scipy; print(scipy.__version__)`.
2. **Alpha level:** State the criterion used (default *α* = .05) and any adjustment for multiple
   comparisons (Holm correction for confirmatory families; Benjamini-Hochberg FDR for exploratory
   sets).
3. **Confirmatory vs. exploratory designation:** Classify each analysis family as confirmatory
   (pre-specified) or exploratory (post-hoc or unregistered). Unregistered studies default to
   exploratory framing.
4. **Planned tests:** List primary and secondary hypothesis tests with their test families (e.g.,
   independent-samples Welch's *t*-test, OLS regression with HC3 robust SEs).
5. **Assumption-handling strategy:** State how assumption violations will be handled (e.g., "Welch's
   *t* is used unconditionally as the default; normality violations are addressed via robust methods
   rather than switching to nonparametric tests; see `references/test-selection.md`").
6. **Missing-data strategy:** State the mechanism assumed (MCAR / MAR / MNAR), the method used
   (listwise deletion, multiple imputation via statsmodels MICE or R `mice` with *m* ≥ 20), and
   the number of observations affected per analysis.
7. **Stochastic reproducibility:** State the random seed used for any stochastic procedure
   (bootstrap, imputation): `rng = numpy.random.default_rng(SEED_VALUE)`. Report the seed value.

**Data availability statement:** "Data and analysis code [are publicly available at URL with
persistent identifier / are available from the corresponding author upon reasonable request /
cannot be shared due to REASON]. Analysis scripts are self-contained and reproduce all reported
statistics from the raw data file."

---

### Results

#### Audit Summary — Audit & Reproduce Mode Only **[Extended]**

Lead with a severity-stratified table when reporting audit findings:

```
CRITICAL — changes conclusions
  1. [Finding + affected statistic + corrected value]
MODERATE — changes numbers, not conclusions
  2. [Finding]
MINOR — cosmetic
  3. [Finding]
```

Tag each finding with its item number from `references/audit-checklist.md`. State the direction
of effect for every CRITICAL item: "Including N/A-coded-as-1 responses inflated the reported
mean from [corrected *M*] to [original *M*], reducing the correlation from [corrected *r*] to
[original *r*]."

#### Descriptive Statistics

Report *M*, *SD*, observed *min*/*max*, skewness, and kurtosis for all primary continuous
variables. For regression, include a bivariate correlation matrix. Format as a numbered APA
table. Note sample size per variable if listwise deletion produces different *n*s.

#### Assumption Checks

Report each assumption check in its own paragraph, not buried in prose:
- Normality: Shapiro-Wilk *W* on residuals (not the raw DV), with Q-Q plot. For *n* > 200,
  decide visually; Shapiro-Wilk is over-sensitive at large *n*.
- Homoscedasticity: Levene's test *F*(df₁, df₂) = value. Report regardless of outcome; Welch's
  correction is applied unconditionally.
- Multicollinearity: VIF for each predictor. VIF > 5: yellow; VIF > 10: red.
- Influential observations: Cook's D > 4/*n* flagged cases and sensitivity analysis.
- Careless responding: number flagged by each index; sensitivity analysis results.

#### Primary Analyses

Report each primary test as: [Test statistic and df template] = value, *p* = .xxx, [effect size]
= value, 95% CI [lower, upper]. Label each result **[PRIMARY]**.

#### Secondary Analyses

Same format. Label each result **[SECONDARY]**.

#### Exploratory / Supplementary Analyses

Label each result **[EXPLORATORY]**. Apply Benjamini-Hochberg FDR correction and report
adjusted *p*-values. State explicitly: "These analyses were not pre-specified and should be
treated as hypothesis-generating."

---

### Discussion

#### Interpretation

Begin with a mandatory design-scope statement: "This is a [cross-sectional / experimental /
longitudinal] design; inferential scope is limited to [association / causation / within-sample
description]." Then interpret primary findings in order: direction, magnitude, and practical
meaning. Use association language (not causal language) for cross-sectional designs.

#### Practical Implications

Ground implications in the effect sizes, not the p-values. A statistically significant effect
with *d* = 0.12 has different practical importance than *d* = 0.72, even if both are significant.

#### Limitations

State honestly and specifically:
- Sample: size, recruitment method, generalizability limits.
- Design: cross-sectional correlation vs. causation; single-time-point; self-report bias.
- Measurement: single-item measures, any unverified phantom scales, restricted range.
- Missing data: assumed mechanism, proportion missing, sensitivity of conclusions to assumption.
- Careless responding: whether screening was applied and its effect on conclusions.

Do not use generic boilerplate. Each limitation should name the specific variable or decision
it applies to.

#### Researcher Notes Box **[Extended — for disputed flags]**

When the researcher disputes an audit finding, include this box in the Discussion:

> **Researcher Notes:** [Flag description]. The researcher's position: [user's stated rationale].
> Both approaches were analyzed: [summary of corrected analysis] vs. [summary of original
> coding]. [State direction and magnitude of difference.] Readers should interpret [specific
> finding] with this coding decision in mind.

---

### References

Cite only sources verified via web search at the time of analysis. Never cite from memory.
Format per APA 7: hanging indent, DOI where available, access dates for web sources.

---

### Appendices / Supplementary Materials

Include the consolidated analysis script as Appendix A or as a linked code file. The script
must be self-contained: reads from the raw data file, applies all exclusions and recodes (as
code statements), runs all tests in sequence, and prints every number that appears in the report.
Include the full `pip freeze` output or equivalent version block.

---

## Statistical Notation Rules

Follow APA 7 §6.45–6.48 and JARS-Quant notation exactly.

### Italics

Italicize all inferential and descriptive statistical symbols in Markdown using `*symbol*`:

| Symbol | Formatted | Symbol | Formatted |
|---|---|---|---|
| t | `*t*` | F | `*F*` |
| p | `*p*` | r | `*r*` |
| d | `*d*` | β | `*β*` |
| M | `*M*` | SD | `*SD*` |
| N | `*N*` | n | `*n*` |
| R² | `*R*²` | η² | η² (Greek, not italicized) |

Do not italicize Greek letters used as population parameters (μ, σ, α when it means significance
level, ω). Do italicize Latin-letter statistics (*t*, *F*, *p*, *r*, *d*, *M*, *SD*, *N*, *n*).

### Leading-Zero Rule

Omit the leading zero for statistics that are bounded between −1 and 1 (cannot exceed 1.0):

| Correct | Incorrect |
|---|---|
| *p* = .03 | *p* = 0.03 |
| *r* = .45 | *r* = 0.45 |
| η² = .12 | η² = 0.12 |
| *β* = .38 | *β* = 0.38 |

Use a leading zero for statistics that can exceed 1.0 (e.g., *M* = 0.74, *SD* = 1.23).

### p-Value Reporting

Report exact *p* to 2–3 decimal places. Use *p* < .001 as the floor — never *p* = .000 or
*p* < .0001. Never report *p* > .05 as "n.s." — give the exact value.

| Correct | Incorrect |
|---|---|
| *p* = .041 | *p* < .05 |
| *p* = .003 | *p* < .01 |
| *p* < .001 | *p* = .000 |
| *p* = .072 | *p* = n.s. |

### Degrees of Freedom Templates

Use these exact formats for each test type:

| Test | Format | Example |
|---|---|---|
| Independent *t* | *t*(df) = value, *p* = .xxx | *t*(47) = 2.10, *p* = .041 |
| Paired *t* | *t*(df) = value, *p* = .xxx | *t*(29) = −1.83, *p* = .078 |
| One-way *F* | *F*(df₁, df₂) = value, *p* = .xxx | *F*(2, 87) = 4.31, *p* = .016 |
| χ² with N | χ²(df, *N* = n) = value, *p* = .xxx | χ²(3, *N* = 120) = 9.42, *p* = .024 |
| Pearson *r* | *r*(df) = value, *p* = .xxx | *r*(58) = .34, *p* = .007 |
| Regression *β* | *β* = value, *t*(df) = value, *p* = .xxx | *β* = .42, *t*(94) = 3.18, *p* = .002 |

### Effect Size + CI Inline Format

Effect size and its 95% CI are **mandatory** for all primary and secondary tests (JARS-Quant).
Use this format inline:

```
d = 0.52, 95% CI [0.11, 0.93]
η² = .12, 95% CI [.04, .23]
r = .34, 95% CI [.10, .54]
R² = .18, 95% CI [.07, .31]
```

Use `pingouin` for *d*, η², *r* with CIs. Use bootstrap (B ≥ 5,000) when no closed-form CI
exists. Report CIs to 2 decimal places matching the effect size.

Full inline example:
> Visual media consumption was positively associated with engagement (*β* = .42, *t*(94) = 3.18,
> *p* = .002), a medium effect (*d* = 0.52, 95% CI [0.11, 0.93]).

### Table Rules

- **Number:** "Table 1" in bold above the table.
- **Title:** Italic title case on the line immediately below the number, above the table body.
  Example: *Descriptive Statistics for Primary Study Variables*
- **Body:** No vertical rules. Use horizontal rules only at top, below column headers, and
  at bottom. Column headings are not italicized.
- **Note row:** Begin with "*Note.*" in italics followed by a period. Use this row for
  abbreviations, scale ranges, and general clarifications. Use superscripts (a, b, c) for
  cell-specific notes; use asterisks for probability notes (e.g., \* *p* < .05).
- **No vertical lines.**

### Figure Rules

- **Number:** "Figure 1" in bold above the figure.
- **Title:** Italic title case on the line below the number, above the figure.
- **Note:** "*Note.*" below the figure body, same format as table notes.
- **Axis labels:** Sentence case.

---

## Condensed JARS-Quant Checklist

Items an executing agent can satisfy for a standard survey/correlational study. Check each
before finalizing the report.

**Method Section**

- [ ] Total recruited N reported
- [ ] Excluded *n* with reason(s) reported
- [ ] Final analytic *N* stated
- [ ] Eligibility/exclusion criteria stated
- [ ] Preregistration status disclosed (registered + URL, or not registered)
- [ ] All measures described with actual scale ranges (not aspirational)
- [ ] Number of items per scale stated
- [ ] Cronbach's α (with CI) computed on *current* sample for every multi-item scale
- [ ] Missing-data mechanism assumed and strategy stated
- [ ] Statistical software and package versions reported
- [ ] Alpha level stated (*α* = .05 or justified deviation)
- [ ] Confirmatory vs. exploratory designation stated
- [ ] Random seed reported for any stochastic procedure
- [ ] Data and code availability statement included

**Results Section**

- [ ] Test statistic, df, and exact *p* reported for every test
- [ ] Effect size with 95% CI reported for every primary and secondary test
- [ ] Sample size used in each specific test reported (may differ from total *N*)
- [ ] Adjusted *R*² reported alongside *R*² for regression
- [ ] All predictors reported, including non-significant ones
- [ ] Multiple comparisons: correction method stated and applied
- [ ] Every result labeled [PRIMARY], [SECONDARY], or [EXPLORATORY]
- [ ] Assumption checks reported in a dedicated section (not buried in prose)
- [ ] Audit Summary included and severity-tagged (Audit & Reproduce mode)

**Discussion Section**

- [ ] Design-scope statement ("cross-sectional; association, not causation") at opening
- [ ] Limitations address sample, design, measurement, and missing data specifically
- [ ] Underpowered or unregistered findings framed as exploratory/preliminary
- [ ] CI interpretation uses confidence-procedure phrasing (not probability-of-parameter)

---

## Key Sources

1. APA JARS-Quant — Quantitative research design: https://apastyle.apa.org/jars/quantitative
2. APA — Preregistration policy: https://www.apa.org/pubs/journals/resources/preregistration
3. APA — Data sharing requirements: https://www.apa.org/pubs/journals/resources/data-sharing
4. APA — Open Science Badges: https://www.apa.org/pubs/journals/resources/open-science-badges
5. OSF — Create a Preregistration: https://help.osf.io/article/158-create-a-preregistration
6. Scientific Python Blog — NumPy RNG best practices: https://blog.scientific-python.org/numpy/numpy-rng/
7. Transparency and Openness Promotion (TOP) — APA Journals: https://www.apa.org/pubs/journals/resources/transparency-openness-promotion
8. Posit Blog — Reproducible Research with renv, Quarto, GitHub: https://opensource.posit.co/blog/2026-04-13_reproducible-research-renv-quarto-github/
