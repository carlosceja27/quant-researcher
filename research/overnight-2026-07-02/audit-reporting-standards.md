# Audit Report: Reporting-Standard Compliance
**Lens:** APA 7th Edition Statistical Style + APA JARS-Quant
**Auditor role:** Adversarial critic #N — Reporting Standards
**Date:** 2026-07-02
**Files reviewed:** `SKILL.md`, `README.md`, `research/overnight-2026-07-02/RUNLOG.md`

---

## Strengths

**S1. Report skeleton exists and is structurally coherent.**
Step 6 provides a named APA structure (Title Page → Abstract → Intro → Method → Results → Discussion → References) with meaningful sub-sections inside Results (Descriptive Statistics, Assumption Checks, Primary Analyses, Supplementary/Exploratory Analyses). This is substantially better than a blank-slate agent.

**S2. APA table format is noted.**
The instruction "Tables follow APA format: numbered, titled in italics, notes below" is present and correct in spirit.

**S3. Effect size + direction + magnitude requirement is enforced.**
Step 5 explicitly bans bare p-values and requires direction, β, and a plain-English magnitude label. This is the single most important APA 7 reporting rule for Results sections.

**S4. Correct CI interpretation phrasing is mandated.**
The confidence-procedure phrasing ("We are 95% confident the true population parameter lies between A and B") is explicitly required and the probability-of-parameter error is called out. This is a non-trivial APA 7 / introductory-stats distinction that many skills omit.

**S5. Post-hoc power is prompted.**
Step 3 instructs the agent to compute post-hoc power when the sample is small. Power reporting is encouraged by APA JARS-Quant.

**S6. Effect size families are listed per test.**
Cohen's d, η², R² appear by name alongside their tests. This prevents the common error of reporting only p-values.

---

## Weaknesses

### W1. Statistical notation rules are absent [MEANINGFUL]

APA 7 §6.45–6.48 specifies:
- All inferential statistics are italicized: *t*, *F*, *r*, *p*, *N*, *n*, *M*, *SD*, *df*, *z*, *χ²*, *R²*, *β* (but not Greek letters used as population parameters: μ, σ).
- Leading zero before the decimal for values that cannot exceed 1.0: p = .03, r = .45, η² = .12 — NOT p = 0.03 (verify against source: some style guides prefer 0.03; APA 7 explicitly omits the leading zero for these statistics).
- Exact p-values are preferred over inequalities except when p < .001, in which case report "p < .001" (not "p < .0001", not "p = .000").

SKILL.md contains zero guidance on notation. The write-up example in Step 5 uses β = .42 and p = .044 without leading-zero discussion, and never mentions italics. An agent following SKILL.md will produce un-italicized notation and inconsistent p-value formatting unless the underlying LLM happens to know APA 7.

**Fix:** Add a "Statistical Notation" sub-section inside Step 5 or Step 6 in `SKILL.md` covering: (a) italic symbols, (b) leading-zero rule for r/p/η²/β, (c) exact p except p < .001. Optionally move to `references/notation.md` and cite it from SKILL.md — consistent with the progressive-disclosure architecture.

---

### W2. Effect-size confidence intervals are not required [MEANINGFUL]

APA JARS-Quant (Appelbaum et al., 2018, *Psychological Methods*) explicitly requires CIs around effect sizes (e.g., 95% CI for Cohen's *d*, η²), not just around means or regression coefficients. Step 4 says "Confidence interval where applicable" but this is too vague — it will be interpreted as CIs on means, not on effect sizes. Effect-size CIs are the distinguishing JARS-Quant requirement that most older guidance omits.

**Fix:** In Step 4 of `SKILL.md`, add: "For all effect sizes (Cohen's *d*, η², partial η², *R²*), report a 95% confidence interval. Use `pingouin` or `bootstrapping` via `scipy` for *d* CIs; `statsmodels` for *R²* CIs. Effect-size CIs are required by APA JARS-Quant."

---

### W3. Missing-data reporting is absent from the skeleton [MEANINGFUL]

APA JARS-Quant Method section requires: total sample obtained, exclusions with reasons (not just "n used in this test"), description of missing-data handling (listwise deletion, FIFO, multiple imputation), and the percentage missing per key variable. SKILL.md Steps 1–2 do a good job finding missing data, but the **Method → Participants** sub-section in the Step 6 skeleton has no explicit placeholder for "n excluded and why" or "missing-data strategy."

**Fix:** Expand the `Participants` sub-bullet in the Step 6 skeleton in `SKILL.md` to include: recruited N, excluded n (with reason), final analytic N, and missing-data handling strategy. This is a two-line addition.

---

### W4. Statistical software and version reporting is missing [MEANINGFUL]

APA 7 and JARS-Quant both require reporting the statistical software and version used (e.g., "Analyses were conducted using Python 3.11 with SciPy 1.13.0 and statsmodels 0.14.1"). SKILL.md never instructs the agent to report this, and the Step 6 skeleton has no placeholder for it. The `Procedure` or `Data Analysis` sub-section is the conventional location.

**Fix:** Add to the Step 6 skeleton (under Procedure or as a new `Data Analysis` sub-section): "State: Python version, scipy version, statsmodels version (retrieved via `import scipy; scipy.__version__` etc. at runtime)." Also add a code-level instruction in Step 4 to print package versions before analysis begins.

---

### W5. Preregistration status statement is absent [MEANINGFUL]

APA JARS-Quant requires a preregistration disclosure in the Method section: either citing the registration (OSF, ClinicalTrials.gov, etc.) or explicitly stating "This study was not preregistered." Many student and applied researchers skip this entirely. The skill's skeleton has no prompt for it.

**Fix:** Add a `Preregistration` placeholder line to the Method section of the Step 6 skeleton: "State whether the study was preregistered; if so, provide the registry URL and date. If not, state: 'This study was not preregistered.'"

---

### W6. Participant flow / exclusion criteria are missing from the skeleton [MEANINGFUL]

JARS-Quant requires documenting the full participant flow: how many were recruited, screened, consented, randomized (if applicable), completed, and excluded at each stage — analogous to a CONSORT flow diagram for experiments. The Step 6 `Participants` sub-section contains no such structure.

**Fix:** Expand the `Participants` sub-section in the Step 6 skeleton to prompt: total approached/recruited, eligibility criteria, number screened out, number who completed, number retained for analysis, and any demographic summary.

---

### W7. df reporting format is not specified [MEANINGFUL]

APA 7 requires degrees of freedom for every inferential test, with specific formatting:
- *t* tests: *t*(df) = value
- *F* tests: *F*(df1, df2) = value
- χ² tests: χ²(df, *N* = n) = value

Step 4 says "Test statistic, degrees of freedom, exact p-value" but gives no formatting template. An agent will produce inconsistent df notation across tests.

**Fix:** Add a formatting template table to Step 4 or to `references/notation.md` (once created) showing the APA-7 format string for each test type: *t*, *F*, χ², *r*, *z*.

---

### W8. Descriptive statistics table requirements are under-specified [MEANINGFUL]

APA 7 and JARS-Quant require that a descriptive statistics table include *M*, *SD*, *n*, and ideally skewness and kurtosis for continuous variables used in parametric tests — plus bivariate correlations when regression is reported. The Step 6 skeleton lists "Descriptive Statistics" as a section header but gives no instruction about what the table must contain.

**Fix:** Add a note under the `Descriptive Statistics` bullet in Step 6: "Include *M*, *SD*, *n*, observed range, skewness, and kurtosis for all primary continuous variables. For regression, include a bivariate correlation matrix. Format per APA 7 table rules."

---

### W9. Reporting-standards crosswalk is absent for non-survey designs [NITPICK]

The skill's PRESERVE contract defines it as "a frequentist-first survey/social-science analysis auditor," so full CONSORT/STROBE/PRISMA integration would be scope-creep. However, the Critique mode (paper-only) may encounter RCTs (→ CONSORT) or observational studies (→ STROBE). A brief one-sentence pointer would be appropriate without bloating the skill.

**Fix:** In Step 0 (Intake), add a single line under Critique mode: "If the paper is an RCT, reference CONSORT 2010; if observational, reference STROBE. Do not apply survey-specific audits to experimental designs without noting the design mismatch." This is one sentence and fits the scope boundary.

---

### W10. Table title format instruction is incomplete [NITPICK]

SKILL.md says "Tables follow APA format: numbered, titled in italics, notes below." APA 7 changed table title format from the prior edition: titles are now in title case + italics, placed above the table body (not below the number line). The current instruction omits: (a) title case requirement, (b) that the title appears above the table, (c) that column headings are not italicized, (d) that the table note uses "Note." in italics followed by a period. This is correct enough to avoid serious errors but incomplete for a skill claiming APA compliance.

**Fix:** In Step 6 of `SKILL.md`, expand the table note to: "Tables: number as 'Table 1' (bold), followed on the next line by the title in italic title case, then the table body, then 'Note.' (italicized) for general notes, 'a/b/c' superscripts for specific notes, and '*' for probability notes." (verify the bold/italic hierarchy against APA 7 §7.8–7.21 before shipping).

---

### W11. Figure format requirements are completely absent [NITPICK]

Step 6 mentions tables but says nothing about figures, yet Steps 3–4 instruct the agent to produce box plots, residual plots, and scatterplots. APA 7 has symmetric requirements for figures: figure number (bold), title (italic title case), figure note below. If the skill produces figures via matplotlib/seaborn, they will lack APA-compliant labels.

**Fix:** Add a one-sentence figure format note parallel to the table note: "Figures: number as 'Figure 1' (bold), title in italic title case below the figure number, note below using 'Note.' format. Axis labels should be sentence case."

---

### W12. The example write-up in Step 5 lacks italics on statistics [MEANINGFUL]

The inline example — "Visual consumption was positively associated with engagement (β = .42, p = .044), a medium effect" — is the most concrete APA notation the skill provides. It correctly uses leading-zero format for β and p, and names the effect size. However, β and p are not formatted in italics in Markdown (`*β*`, `*p*`). In a plain-text skill, this may be unavoidable in some renderers, but it should at minimum be flagged as the required format.

**Fix:** Update the example in Step 5 to use Markdown italic markers: "Visual consumption was positively associated with engagement (*β* = .42, *p* = .044), a medium effect (*d* = 0.58, 95% CI [0.12, 1.03])." This simultaneously fixes the notation example and demonstrates effect-size CIs (addressing W2).

---

## Gaps (requirements in scope that are entirely absent)

**G1. No JARS-Quant "Data Analysis" Method sub-section template [MEANINGFUL]**
JARS-Quant requires a dedicated "Data Analysis" sub-section in Method (not just Results) describing: the analysis plan, the primary hypothesis-testing approach, how assumption violations were handled, alpha level used, and whether analyses are confirmatory or exploratory. The Step 6 skeleton has no `Data Analysis` sub-section under Method.

**Fix:** Add `Data Analysis` as a sub-section between `Procedure` and `Results` in the Step 6 skeleton. Prompt content: alpha level (default .05 with justification if otherwise), confirmatory vs. exploratory classification, list of primary tests, assumption-violation handling plan, and software/version (linking to W4).

**G2. No guidance on reporting Cronbach's α or ω [MEANINGFUL]**
The skill's Step 2 and Pitfall #9 address multi-item scales and warn about single-item reliability claims. But when scales do have multiple items, JARS-Quant and APA 7 require reporting internal consistency (α or ω) for the current sample alongside any cited prior values — not just citing the original scale's α. The skill does not instruct the agent to compute α/ω from the current data.

**Fix:** In Step 2 of `SKILL.md`, add: "For multi-item composites: compute Cronbach's α (or McDonald's ω if available via `pingouin`) on the current dataset. Report as 'In the current sample, α = .82.' Do not only cite published α values."

**G3. Partial η² vs. η² distinction is not addressed [MEANINGFUL]**
The skill lists η² as the ANOVA effect size but does not distinguish partial η² (η²p) from total η². These produce different values in factorial designs, and APA 7 recommends reporting partial η² for factorial ANOVA. Mislabeling η²p as η² is a common error in student papers — exactly the kind of silent error the skill is designed to catch.

**Fix:** In Step 4, add: "For ANOVA: distinguish η² (proportion of total variance) from partial η² (proportion of variance not explained by other factors). Factorial ANOVA should report partial η²p. Label clearly — η² and η²p are not interchangeable."

---

## Summary table

| ID | Severity | Location | Fix target |
|----|----------|----------|------------|
| W1 | [MEANINGFUL] | Step 5 / Step 6 | `SKILL.md` or new `references/notation.md` |
| W2 | [MEANINGFUL] | Step 4 | `SKILL.md` |
| W3 | [MEANINGFUL] | Step 6 skeleton | `SKILL.md` |
| W4 | [MEANINGFUL] | Step 4 / Step 6 | `SKILL.md` |
| W5 | [MEANINGFUL] | Step 6 skeleton | `SKILL.md` |
| W6 | [MEANINGFUL] | Step 6 skeleton | `SKILL.md` |
| W7 | [MEANINGFUL] | Step 4 | `SKILL.md` |
| W8 | [MEANINGFUL] | Step 6 skeleton | `SKILL.md` |
| W9 | [NITPICK] | Step 0 | `SKILL.md` |
| W10 | [NITPICK] | Step 6 | `SKILL.md` |
| W11 | [NITPICK] | Step 6 | `SKILL.md` |
| W12 | [MEANINGFUL] | Step 5 inline example | `SKILL.md` |
| G1 | [MEANINGFUL] | Step 6 skeleton | `SKILL.md` |
| G2 | [MEANINGFUL] | Step 2 | `SKILL.md` |
| G3 | [MEANINGFUL] | Step 4 | `SKILL.md` |

---

*All assertions marked "(verify against source)" should be checked against APA 7th Edition Publication Manual §6.44–6.48, §7.8–7.21, and the Appelbaum et al. (2018) JARS-Quant article in Psychological Methods before committing fixes.*
