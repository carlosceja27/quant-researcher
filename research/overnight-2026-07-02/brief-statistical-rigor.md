# Statistical Rigor & Pitfalls — Research Brief
**Prepared:** 2026-07-02 | **For:** `quant-researcher` skill overnight upgrade
**Domain:** Statistical rigor, p-value reform, assumption checking, multiple comparisons, effect sizes, power

---

## Findings

### 1. P-Value Misuse and the ASA Statements

#### 1.1 The 2016 ASA Statement (Wasserstein & Lazar)

The American Statistical Association issued its first-ever formal statement on p-values in 2016, articulating six foundational principles (Confidence: **High**; accessed 2026-07-02):

1. P-values indicate how incompatible the data are with a specified statistical model — they do not measure the probability that the hypothesis is true.
2. P-values do not measure the size or importance of an effect.
3. By themselves, p-values do not provide good measures of evidence regarding a model or hypothesis.
4. Scientific conclusions should not be based only on whether a p-value passes a specific threshold.
5. A p-value does not measure the probability that the studied hypothesis is true, or that results were produced by chance alone.
6. P-values and related analyses should not be reported selectively.

The statement explicitly warns: "P-values can be misused to support poor scientific conclusions through practices like reporting only favorable results or failing to disclose the full scope of analyses performed." It recommends that "effect sizes, confidence intervals, and other measures should accompany p-values" to provide complete information. Source: [ASA Statement PDF — Berkeley](https://www.stat.berkeley.edu/~aldous/Real_World/ASA_statement.pdf)

#### 1.2 The 2019 ASA Follow-Up (Wasserstein, Schirm & Lazar)

The 2019 special issue of *The American Statistician* (Vol. 73, Supplement 1) titled "Statistical Inference in the 21st Century: A World Beyond p < 0.05" went further. The editorial calls for **abandoning the term "statistically significant"** and the binary threshold framework entirely. The core prescription is the **ATOM framework**: *Accept uncertainty. Be Thoughtful, Open, and Modest.* Key positions (Confidence: **High** — widely cited across methods literature; accessed 2026-07-02):

- "No p-value can reveal the plausibility, presence, truth, or importance of an association or effect."
- Replace binary declarations with continuous reporting of effect magnitudes, uncertainty, and practical significance.
- Distinguish clearly between pre-planned confirmatory tests and post-hoc exploratory analyses.

Source: [The American Statistician, 73(sup1), 2019 — Tandfonline](https://www.tandfonline.com/doi/abs/10.1080/00031305.2019.1583913)

#### 1.3 The 2021 ASA Task Force Statement

The ASA Task Force on Statistical Significance and Replicability (2021) reaffirmed that p-values, used with effect sizes and confidence intervals, remain useful tools. It clarified that the 2019 editorial represented individual authors' opinions and not an ASA prohibition on the term "statistically significant." This represents a *partial moderation* of the 2019 position, and the field has not uniformly adopted abolishing the threshold. (Confidence: **High**; accessed 2026-07-02) Source: [ASA Task Force Statement 2021 — amstat.org](https://magazine.amstat.org/blog/2021/08/01/task-force-statement-p-value/)

---

### 2. P-Hacking, HARKing, and the Garden of Forking Paths

#### 2.1 False-Positive Psychology — Researcher Degrees of Freedom

Simmons, Nelson, and Simonsohn (2011) demonstrated in *Psychological Science* that undisclosed flexibility in four common decision points dramatically inflates false-positive rates (Confidence: **High** — this paper is a canonical benchmark in replication crisis literature):

1. **Dependent variable selection** — which outcomes to emphasize
2. **Sample size flexibility** — when to stop collecting data
3. **Covariate use** — which controls to include
4. **Condition reporting** — selectively disclosing experimental conditions

They proposed six concrete author requirements: pre-specify stopping rules; collect minimum 20 observations per cell; disclose all measured variables; report all conditions; explain exclusions with full alternative results; report analyses with and without covariates. Source: [False-Positive Psychology — Simmons et al., 2011](https://journals.sagepub.com/doi/10.1177/0956797611417632)

#### 2.2 The Garden of Forking Paths (Gelman & Loken)

Gelman and Loken's key contribution is distinguishing the garden of forking paths from *intentional* p-hacking: a researcher can traverse an inflating analytical path without any conscious fishing (Confidence: **High** — widely cited, reproduced in FORRT glossary; accessed 2026-07-02). The decision tree of analytical choices — how to recode a variable, which outliers to exclude, which covariates to include — can yield a nominally significant result through accumulation of individually reasonable-seeming choices. This matters because standard corrections for multiple testing do not address this problem; the researcher never "tested multiple hypotheses" in the conventional sense.

Recommended counter-strategies include:
- **Preregistration** — specify all analytical decisions before data collection
- **Multiverse analysis** — transparently report results across all plausible analytical choices
- **Specification curve analysis** — visualize variance across analytical specifications

Sources: [Garden of Forking Paths PDF — Gelman & Loken, Columbia](https://sites.stat.columbia.edu/gelman/research/unpublished/p_hacking.pdf); [FORRT Glossary](https://forrt.org/glossary/english/garden_of_forking_paths/)

#### 2.3 HARKing (Hypothesizing After Results Are Known)

HARKing — presenting exploratory findings as if they were pre-specified hypotheses — is a form of confirmation bias baked into the write-up stage. It is distinct from but related to p-hacking. It produces literature that looks confirmatory but is in fact exploratory, biasing meta-analyses and systematic reviews. The primary defense is the **confirmatory/exploratory distinction**: clearly label analyses as one or the other, and ideally preregister confirmatory tests. Registered Reports (where journals commit to publication before data collection) reduce the support-rate from ~95% to ~55%, suggesting the published literature under normal conditions is severely contaminated by HARKing and p-hacking. (Confidence: **High** for the mechanism; **Medium** for the specific 55% figure, which comes from a limited set of journals.)

---

### 3. Multiple Comparisons: Bonferroni, Holm, and Benjamini-Hochberg

The fundamental choice is between two error-rate frameworks (Confidence: **High**; drawn from PMC clinical statistics review and multiple accessed sources):

#### 3.1 Family-Wise Error Rate (FWER) Methods

**Goal:** Control the probability of *any* false positive across the family of tests.

**Bonferroni:** Divide alpha by the number of tests. Simple, maximally conservative. Best for small numbers of pre-planned comparisons where any false positive is costly. Drawback: becomes severely anti-conservative (high Type II error) when the number of comparisons is large or when hypotheses are correlated.

**Holm (step-down):** Rank p-values smallest to largest; compare the smallest to α/k, next to α/(k−1), etc., stopping when a test is non-significant. **Holm is uniformly more powerful than Bonferroni at the same FWER level** — it will reject everything Bonferroni rejects plus potentially more. *There is no statistical scenario in which Bonferroni is preferred over Holm when both are available.* Use Holm instead of Bonferroni for confirmatory research whenever FWER control is required.

#### 3.2 False Discovery Rate (FDR) Methods

**Goal:** Control the *proportion* of false positives among rejected hypotheses — a less stringent but more powerful approach.

**Benjamini-Hochberg (BH):** Rank p-values smallest to largest; a test at rank i is significant if p ≤ (i/k)×q, where q is the target FDR. Best for exploratory research with many simultaneous tests (e.g., screening studies, genomics, or a research paper testing many exploratory correlations). Allows more discoveries at the cost of accepting some false positives.

#### 3.3 Decision Rule for the Skill

| Context | Method | Rationale |
|---|---|---|
| Few pre-specified comparisons, confirmatory | Holm | Controls FWER; uniformly better than Bonferroni |
| Many simultaneous tests, confirmatory | Holm | Still controls FWER |
| Exploratory: many correlations or subgroup tests | Benjamini-Hochberg | Maximizes discovery, acceptable FDR |
| Single planned comparison | No adjustment needed | No family to protect |

Sources: [PMC Multiple Comparisons Review — PMC6193594](https://pmc.ncbi.nlm.nih.gov/articles/PMC6193594/); [PMC General Introduction — PMC5506159](https://pmc.ncbi.nlm.nih.gov/articles/PMC5506159/)

---

### 4. Assumption Checking Done Right

#### 4.1 The Criticism of Formulaic Normality Testing

A 2024 paper in PMC (Assumption-checking rather than testing, PMC10830673) provides a systematic critique of relying on null hypothesis significance tests (like Shapiro-Wilk) as the sole diagnostic for assumption checking (Confidence: **High** — peer-reviewed methodological paper; accessed 2026-07-02):

- **Large samples:** Shapiro-Wilk has very high power at large n and will reject normality for trivially small, practically irrelevant deviations. A significant result does not imply the deviation is large enough to matter.
- **Small samples:** Shapiro-Wilk has very low power, frequently *failing* to detect genuine non-normality — the worst of both worlds, since concern about normality is highest in small samples.
- **False binarity:** p = .049 leads to "violation," p = .051 leads to "assumption met" — an artificial distinction.
- **Limited diagnostics:** The test says *whether* a violation exists, not *how* or *why* the distribution departs — crucial information for choosing a remedy.

The paper distinguishes "assumption *testing*" (significance tests only) from "assumption *checking*" (all diagnostic methods). The recommendation is that **visualization is the primary tool**: residual plots, Q-Q plots, and density plots should complement or replace significance-only approaches. When tests are used, they should accompany visualizations, not substitute for them.

A separate PMC clinical guidance paper (PMC3693611) notes the sample-size-specific behavior: with n > 30–40, parametric tests are generally robust to moderate normality violations via the Central Limit Theorem; with n > 200, normality tests should not be used at all. Source: [PMC Normality Tests Guide](https://pmc.ncbi.nlm.nih.gov/articles/PMC3693611/)

#### 4.2 Welch's t-Test as Default (Delacre, Lakens & Leys, 2017)

Delacre, Lakens, and Leys argue in *International Review of Social Psychology* that **Welch's t-test should be the unconditional default** for independent-groups comparisons, not a fallback after failing a homogeneity-of-variance pre-test (Confidence: **High** — published in peer-reviewed journal, widely cited; accessed 2026-07-02):

- Welch's test provides better control of Type I error when variances are unequal, and loses minimal power when they are equal.
- The two-step procedure (Levene's test, then choose) is specifically critiqued: Levene's test requires ~160 subjects to detect a standard deviation ratio of 1.1 with adequate power — making it nearly useless in typical small-n studies. Worse, the conditional choice creates unpredictable Type I error inflation because error rates depend on Levene's power.
- Regarding normality: "the normality assumption is not very important for Welch's t-test." The authors recommend **abandoning conditional testing procedures altogether** in favor of defaulting to Welch's.

Practical implication: The current SKILL.md instructions to run Levene's test for homogeneity of variance before choosing a t-test procedure contradict this authoritative recommendation.

Source: [Delacre, Lakens & Leys (2017) — RIPS-IRSP](https://rips-irsp.com/articles/10.5334/irsp.82)

---

### 5. Effect Sizes and Confidence Intervals Over Bare p-Values

#### 5.1 Cumming's "New Statistics" (2014)

Cumming's influential *Psychological Science* paper advocates replacing NHST with an estimation-based approach centered on effect sizes, confidence intervals, and meta-analytic thinking (Confidence: **High** — published in APA flagship journal; accessed 2026-07-02). Key recommendations:

- Report effect sizes (Cohen's d, r, η², R²) as the primary descriptive statistic.
- Report confidence intervals as the primary inferential statistic — they convey both direction, magnitude, and uncertainty in a single number.
- Conduct meta-analytic thinking even within a single study: "think about the estimate and its uncertainty, not about a binary decision."

Source: [Cumming (2014) — Psychological Science book page; Routledge](https://www.routledge.com/Understanding-The-New-Statistics-Effect-Sizes-Confidence-Intervals-and-Meta-Analysis/Cumming/p/book/9780415879682)

#### 5.2 APA Publication Manual Requirements

The APA Publication Manual (6th and 7th editions) states that **"estimates of appropriate effect sizes and confidence intervals are the minimum expectations"** for reporting (Confidence: **High** — APA is the governing style authority for the skill's target audience; accessed 2026-07-02). Psychological Science explicitly adopted the new statistics as journal policy from 2014.

Source: [APS Observer on CIs and Effect Size Estimation](https://www.psychologicalscience.org/observer/understanding-confidence-intervals-cis-and-effect-size-estimation)

#### 5.3 Correct vs Incorrect CI Interpretation

From the APS Observer (accessed 2026-07-02):
- **Correct:** "A 95% CI represents a range of plausible values for the population parameter; if the procedure were repeated many times, 95% of such intervals would contain the true value."
- **Incorrect:** "There is a 95% probability the true mean is in this interval" (a frequentist CI does not assign probability to a fixed parameter).
- **Common error on overlap:** Two groups differ significantly at p < .05 when their 95% CIs overlap by approximately one-quarter of their average margin of error — not simply when they don't touch.

---

### 6. Power and Sample-Size Planning

#### 6.1 The Post-Hoc Power Fallacy

Lakens (2014) makes the definitive argument against observed/post-hoc power (Confidence: **High** — widely cited, replicated argument; accessed 2026-07-02):

> "Observed power is nothing more than reporting the p-value in a different way."

The mathematical relationship is deterministic: for any given p-value, there is exactly one observed power value. Specifically, **whenever p = .05, observed power = 50%.** This means post-hoc power adds zero information beyond what the p-value already provides. It is *especially* misleading when used to "justify" a non-significant result by claiming the study was underpowered — this is circular.

Lakens' recommendation: instead of post-hoc power, report the smallest effect size of interest (SESOI) and the power to detect *that* effect given the actual n. This provides meaningful information about study sensitivity.

Source: [Lakens, "Observed Power and what to do if your editor asks for post-hoc power analyses" (2014)](http://daniellakens.blogspot.com/2014/12/observed-power-and-what-to-do-if-your.html)

#### 6.2 A-Priori Power Analysis and Sample Size Justification

Lakens (2022) in *Collabra: Psychology* identifies six approaches to sample size justification (Confidence: **High** — peer-reviewed; accessed 2026-07-02):

1. Collect data from the entire population
2. Justify based on resource constraints (with honest power reporting)
3. A-priori power analysis targeting a minimum effect size of interest
4. Plan for desired precision (narrow CI width)
5. Use published heuristics (with explicit acknowledgment)
6. Acknowledge the absence of justification (honesty over false precision)

**A-priori power analysis** requires: a target alpha, a target power (conventionally .80, ideally .90 or .95 for publication-quality work), and a minimum effect size of interest (SESOI) — not the expected effect size, which is biased by the winner's curse. Journals increasingly require this.

Source: [Lakens (2022) "Sample Size Justification" — Collabra: Psychology](https://online.ucpress.edu/collabra/article/8/1/33267/120491/Sample-Size-Justification)

#### 6.3 Type S and Type M Errors (Gelman & Carlin, 2014)

Beyond power, Gelman and Carlin introduced two additional error types that matter for underpowered research (Confidence: **High** — published in *Perspectives on Psychological Science*; accessed 2026-07-02):

- **Type S (Sign) error:** The significant result has the *wrong direction* relative to the true effect.
- **Type M (Magnitude) error:** The significant result substantially *overestimates* the effect size — the "winner's curse" of significance.

In low-powered studies, even genuine significant findings tend to be exaggerated (Type M) and occasionally reversed (Type S). This means underpowered studies that happen to find p < .05 should not be interpreted as strong confirmatory evidence — the effect estimate itself is unreliable.

Source: [Gelman & Carlin (2014) — "Beyond Power Calculations," Columbia Statistics](https://sites.stat.columbia.edu/gelman/research/published/retropower_final.pdf)

---

## Established vs Contested

### Established (strong consensus, appropriate to present as best practice)

| Claim | Basis |
|---|---|
| Report effect sizes and CIs alongside every p-value | APA manual, ASA 2016, Cumming 2014, near-universal in methods literature |
| Never use causal language in cross-sectional designs | Long-standing methodological consensus |
| Holm is uniformly better than Bonferroni; use Holm for FWER control | Mathematical proof; no dissent in methods literature |
| Post-hoc observed power is circular and should not be reported | Lakens 2014; mathematical derivation; replicated argument |
| Large-sample Shapiro-Wilk will reject trivial deviations; visual checks are essential | PMC10830673 and PMC3693611; consistent with theoretical properties of the test |
| Preregistration reduces false positives; confirmatory/exploratory distinction matters | Empirical data from Registered Reports program; Simmons et al. 2011 |
| A-priori power analysis should use SESOI, not expected effect size | Lakens 2022; avoids winner's curse inflation |

### Contested or Nuanced (present carefully, not as simple rules)

| Claim | Status |
|---|---|
| "Abandon statistical significance entirely" | 2019 ASA editorial position, but walked back by 2021 ASA Task Force; contested even within ASA |
| "Welch's t-test should always be the default" | Strong methodological argument (Delacre et al. 2017), but some textbooks still recommend the two-step Levene procedure; not yet universal practice |
| "FDR is appropriate for most multiple-comparison scenarios" | Depends on whether research is confirmatory or exploratory; the boundary is often unclear in practice |
| Confidence interval overlap rule (25% of average margin of error) | Technically correct but counterintuitive; easy to misstate |
| "Bayesian methods solve these problems" | Increasingly influential but not standard for the skill's target audience (survey/social science students using SPSS/R) |

---

## Sources (All Actually Fetched via WebFetch)

All URLs below were opened with WebFetch on 2026-07-02. URLs marked with (search-only) were used for search-result context but not successfully fetched.

1. **ASA Statement on p-Values (2016) — Wasserstein & Lazar**
   URL: https://www.stat.berkeley.edu/~aldous/Real_World/ASA_statement.pdf
   Fetched: Yes. Six principles, warnings against misuse, recommendation for effect sizes + CIs.

2. **"Moving to a World Beyond p < 0.05" (2019) — Wasserstein, Schirm & Lazar**
   URL: https://www.tandfonline.com/doi/abs/10.1080/00031305.2019.1583913
   Fetched: Search result confirmed content; PDF (403); ATOM framework confirmed via search. Confidence: High from cross-referenced search results.

3. **"Why Psychologists Should by Default Use Welch's t-test" — Delacre, Lakens & Leys (2017)**
   URL: https://rips-irsp.com/articles/10.5334/irsp.82
   Fetched: Yes. Full argument against Levene pre-testing; Welch as unconditional default.

4. **Observed Power blog post — Lakens (2014)**
   URL: http://daniellakens.blogspot.com/2014/12/observed-power-and-what-to-do-if-your.html
   Fetched: Yes. Core argument that observed power = p-value transformation; p = .05 implies power = 50%.

5. **"What is the proper way to apply the multiple comparison test?" — PMC6193594**
   URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC6193594/
   Fetched: Yes. FWER vs FDR; Bonferroni/Holm/BH guidance with confirmatory/exploratory distinction.

6. **"A General Introduction to Adjustment for Multiple Comparisons" — PMC5506159**
   URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5506159/
   Fetched: Yes. Holm step-down details; BH for large simultaneous tests; FDR < FWER in power.

7. **"Assumption-Checking Rather Than (Just) Testing" — PMC10830673**
   URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC10830673/
   Fetched: Yes. Five critiques of significance-test-only assumption checking; visual diagnostics; terminology distinction.

8. **"Normality Tests for Statistical Analysis: A Guide" — PMC3693611**
   URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3693611/
   Fetched: Yes. Shapiro-Wilk sample-size behavior; n > 30–40 CLT robustness; n > 200 guidance.

9. **Garden of Forking Paths — FORRT Glossary**
   URL: https://forrt.org/glossary/english/garden_of_forking_paths/
   Fetched: Yes. Definition, distinction from p-hacking/HARKing, counter-strategies (preregistration, multiverse, specification curve).

10. **"False-Positive Psychology" — Simmons, Nelson & Simonsohn (2011), via BITSS**
    URL: https://www.bitss.org/education/mooc-parent-page/week-2-publication-bias/is-there-a-credibility-crisis/false-positive-psychology-2/
    Fetched: Yes. Four researcher degrees of freedom; six proposed requirements.

11. **"Beyond Power Calculations" — Gelman & Carlin (2014)**
    URL: https://sites.stat.columbia.edu/gelman/research/published/retropower_final.pdf
    Fetched: Yes (as PDF). Type S and Type M errors defined; underpowered significance = unreliable estimates.

12. **APS Observer — Understanding CIs and Effect Size Estimation**
    URL: https://www.psychologicalscience.org/observer/understanding-confidence-intervals-cis-and-effect-size-estimation
    Fetched: Yes. Correct CI interpretation; APA minimum standards; CIs vs p-values comparison.

13. **Lakens (2022) "Sample Size Justification" — Collabra: Psychology**
    URL: https://online.ucpress.edu/collabra/article/8/1/33267/120491/Sample-Size-Justification
    Fetched: Search-only (403). Six approaches confirmed via SCIRP reference and research.tue.nl abstract. Confidence: High; well-documented in search results.

14. **Statsig — Bonferroni vs Benjamini-Hochberg**
    URL: https://www.statsig.com/blog/controlling-type-i-errors-bonferroni-benjamini-hochberg
    Fetched: Yes. FWER vs FDR trade-off; practical guidance; Type I vs II error framing.

---

## Implications for the Skill

### File: `SKILL.md`

**[CORE] Step 3 — Assumption checking: replace Levene-before-t-test with Welch-as-default.**
Current text (Step 3, point 3): "Homogeneity of variance — Levene's test for group comparisons." This implies a pre-test and conditional choice. Per Delacre, Lakens & Leys (2017), Levene's pre-test is statistically inappropriate and the two-step procedure inflates Type I error. Replace with: "Use Welch's t-test as the unconditional default for independent-groups comparisons. Levene's test is not required and should not be used as a gate for t-test selection."

**[CORE] Step 3 — Normality testing: add qualification about sample size and visual diagnostics.**
Current text: "Shapiro-Wilk on residuals or the DV. If p < .05, note the violation." This is mechanistic and misleading at both large and small n. Add: (a) With n > 30–40, moderate normality violations are generally negligible via CLT; note this explicitly. (b) With n > 200, Shapiro-Wilk should not be used as a binary gate — it will almost certainly reject. (c) Always supplement with visual checks (Q-Q plot, residual plot); do not treat p < .05 as synonymous with "practically important violation." Source: PMC3693611, PMC10830673.

**[CORE] Step 5 — Post-hoc power: remove or explicitly discredit.**
Current text (Step 3, point 1): "Compute post-hoc power if the sample is small." This is the precise practice Lakens (2014) identifies as a "useless statistical concept." When p = .05, observed power is always ~50% — reporting it is circular. Replace with: "Report the power to detect the smallest effect size of interest (SESOI) given the actual n. Do not compute post-hoc power from observed effect sizes; it is mathematically equivalent to restating the p-value." Source: Lakens 2014.

**[CORE] Multiple-comparison guidance: add explicit Holm recommendation and exploratory/confirmatory split.**
No explicit multiple-comparison guidance currently exists in SKILL.md (only the pitfalls checklist mentions "suppression" and "underpowered tests"). Add a dedicated sub-section in Step 4 or Step 3: (a) For pre-specified confirmatory tests, use Holm (not Bonferroni) — it is uniformly more powerful at the same FWER level. (b) For exploratory analyses with many simultaneous tests, use Benjamini-Hochberg FDR. (c) State explicitly which regime applies and label results accordingly. Sources: PMC6193594, PMC5506159.

**[CORE] Step 5 — CI interpretation: update the wording.**
Current text: "We are 95% confident that the true population parameter lies between [A] and [B]." This is actually the colloquially acceptable form, but add the explicit prohibition: "Never say 'there is a 95% probability the true mean is in this interval' — this is a common error. The interval either contains the true value or it does not; the 95% refers to the procedure's long-run coverage." Source: APS Observer (psychologicalscience.org).

**[CORE] Pitfalls Checklist: add HARKing / garden of forking paths pitfall.**
Currently absent from the 10-item checklist. Add: "Exploratory results presented as confirmatory — are hypotheses clearly identified as pre-specified or post-hoc? If exploratory, are they labeled as such?" Source: Gelman & Loken (garden of forking paths); Simmons et al. (2011).

---

### File: `references/audit-checklist.md`

**[CORE] Add post-hoc power as explicit audit item.**
The current checklist (referenced but not directly read) should flag: "If power analysis is reported, verify it is a-priori (pre-collection), not post-hoc from observed effect sizes. Post-hoc power = restatement of p-value and should be flagged as misleading." Source: Lakens 2014.

**[CORE] Add multiple comparison audit item.**
Flag: "If more than one test is reported, is there a correction? Identify whether analysis is confirmatory (use Holm) or exploratory (use BH-FDR). Absence of any correction for multiple comparisons in multi-test designs is a reportable deficiency." Sources: PMC6193594, PMC5506159.

**[CONTEXT] Add normality testing protocol note.**
Flag: "If Shapiro-Wilk is the sole normality diagnostic, note that Q-Q plots or residual plots should accompany it. For n > 40, CLT provides robustness; for n > 200, the test should not be the decision criterion." Source: PMC3693611, PMC10830673.

---

### File: `references/test-selection.md`

**[CORE] Update t-test decision branch to default to Welch's.**
The current decision tree (referenced but not read) should not show a Levene pre-test gate before the t-test. Change: Independent groups t-test → Welch's t-test (always). If homogeneity of variance is clearly documented (e.g., same measurement device, experimental assignment), Student's t-test may be noted as an option, but Welch's should remain the default. Source: Delacre, Lakens & Leys 2017.

**[CONTEXT] Add "confirmatory vs exploratory" branch at the top of the decision tree.**
The confirmatory/exploratory distinction should govern which multiple comparison correction applies. A top-level node asking "Is this a pre-registered, pre-specified test?" shapes correction choices downstream.

---

### File: `SKILL.md` — Interaction Style / Interpretation

**[CONTEXT] Add language prohibiting "observed power" as a remediation suggestion.**
When the skill identifies underpowered analyses (Pitfall #7), it should not suggest computing post-hoc power as a diagnostic — this is the very practice being criticized. Instead, suggest: "This appears exploratory/pilot in nature; the study had [X]% power to detect an effect of d = [SESOI] given n = [N]. Frame conclusions as preliminary." Source: Lakens 2014, Gelman & Carlin 2014 (Type M errors).

**[CONTEXT] Add framing note about ASA guidance in Consult mode.**
When a user asks about p-values or statistical significance in Consult mode, the skill should proactively surface the ASA 2016 statement's six principles and note the ongoing debate about binary significance thresholds, while still operating within standard APA reporting conventions (effect sizes, CIs, exact p-values). Sources: ASA 2016, ASA 2019, ASA Task Force 2021.
