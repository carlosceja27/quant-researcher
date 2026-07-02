# Audit: Scope, UX, and Gaps — quant-researcher skill

Critic lens: **Scope, UX, and gaps vs. what a real analyst/researcher needs.**
Auditor: Claude Sonnet 4.6 | 2026-07-02

---

## Strengths

**S1. Mode-switching intake table is genuinely useful.**
The four-mode grid (Audit & Reproduce / Analyze / Critique / Consult) covers the dominant real-world entry points and avoids asking the user to self-classify through dialogue. Requiring the agent to announce the mode before proceeding creates a legible contract.

**S2. Qualtrics trap is named and mechanised.**
The N/A-coded-as-1 problem is called out with a mechanism ("artificially deflates the mean and inflates group differences"), not just a label. This is the difference between a checklist item and genuine protection.

**S3. Suppression-effect warning is unusually good.**
Most statistical-workflow prompts ignore suppression entirely. The skill defines it, flags the diagnostic signature (near-zero bivariate r, significant in regression), and demands theoretical justification rather than silent acceptance.

**S4. Hard guardrails are concrete and non-negotiable.**
The seven hard rules — code-only arithmetic, reject/fail-to-reject language, no causal language for cross-sectional data, direction + magnitude mandatory, honest limitations, correct CI phrasing, flag-don't-fix — are stated as absolutes. A checklist approach with softer language would be routinely ignored; these aren't.

**S5. Audience-scaling instruction is well-placed.**
The interaction-style section distinguishes researcher (full technical), student (explain each decision), and business stakeholder (bottom line first). This matches how the skill will actually be used.

**S6. APA report skeleton is complete and appropriately structured.**
The six-level outline matches JARS-Quant requirements closely enough for social-science use without overspecifying.

---

## Weaknesses

**W1. Post-hoc-only power analysis creates a false safety net.** [MEANINGFUL]

The description frontmatter (and the trigger phrase "power analysis") implies the skill handles power analysis as a first-class task. User 2 (researcher planning a study) will trigger the skill, reach Step 0, be assigned Consult mode, and then hit Step 3, which says only: "Compute post-hoc power if the sample is small." There is no workflow branch for a priori sample-size planning — the primary use of power analysis for anyone who hasn't collected data yet. The skill therefore overpromises and underdelivers to the pre-data user.

**Concrete fix (SKILL.md):** Add a fifth intake mode — `**Plan**` — triggered by "no data, no paper; user states a design intent or asks how many participants are needed." In Plan mode, Steps 1–2 are skipped; Step 3 becomes the primary step and includes: specify alpha, target power (default 0.80), expected effect size with source (pilot study, meta-analytic estimate, or SESOI), and test family; then compute and report required n with sensitivity analysis across effect-size assumptions. Document this in SKILL.md under Step 0 and add a row to the intake table.

---

**W2. No decision path when user disagrees with a flagged error.** [MEANINGFUL]

The skill is authoritative by design ("be direct about problems"). But a user who pushes back — "I intentionally included N/A responses because they represent low engagement in our theoretical model" — has no guided path. The current instruction set gives the agent no script for: (a) documenting the user's justification, (b) running the analysis both ways as a sensitivity check, or (c) deferring to user judgment while preserving the flag in the report. Without this, the agent either caves silently (violating the flag-don't-fix guardrail) or repeats its objection in a loop.

**Concrete fix (SKILL.md):** Add a subsection under "Interaction Style" titled "When the user disputes a flag." Three-step protocol: (1) restate the statistical concern and what it would mean for conclusions; (2) offer to run the analysis both ways and present both results side-by-side in the report; (3) if user still prefers their coding, proceed but include a mandatory "Researcher Notes" callout box in the Results section documenting the disputed decision and its potential direction of effect. This is standard practice in registered reports and does not require removing the user's data; it makes the disagreement visible to readers.

---

**W3. Assumption failure has no actual decision path — just "consider alternatives."** [MEANINGFUL]

Step 3 says: "note the violation and consider nonparametric alternatives or robust methods." That is not a decision path; it is a placeholder. User 3 (messy-data analyst) will run Shapiro-Wilk, get p < .05, and be told to "consider" something without guidance on when to accept the OLS result anyway (mild violation, n > 100, CLT applies), when to use robust standard errors (heteroscedasticity without severe non-normality), when to switch to nonparametric tests (ordinal DV, severe skew), and when a transformation is appropriate (log-normal distribution pattern). The skill currently provides no triage logic.

**Concrete fix (references/test-selection.md):** This is exactly the kind of content that belongs in the references/ file the skill already points to (and which doesn't yet exist — see RUNLOG Phase 1, Defect #1). The test-selection file should include an assumption-violation triage table: rows = assumption violated (normality / homoscedasticity / independence / linearity); columns = condition (mild vs. severe, small vs. large n, continuous vs. ordinal DV); cells = recommended action with rationale. SKILL.md Step 3 should be updated to say "consult the violation triage table in references/test-selection.md" rather than the vague "consider alternatives."

---

**W4. Paired/within-subjects designs are invisible in the workflow.** [MEANINGFUL]

The entire workflow — from variable summary table (IVs, DVs, mediators) to Levene's test for group comparisons — reads as a between-subjects, cross-sectional design. A user with pre-post data, a repeated-measures ANOVA, or a paired t-test will find no guidance on: sphericity assumption (Mauchly's test), Greenhouse-Geisser correction, change-score vs. ANCOVA approaches for pre-post designs, or how to structure the variable summary for within-person measurements. The Cook's D and VIF checks are also between-subjects-centric (they apply to OLS; mixed models require different influence diagnostics).

**Concrete fix (SKILL.md):** In Step 1, add a prompt: "Identify study design: between-subjects, within-subjects, mixed, or longitudinal. For within-subjects and repeated-measures designs, note that Steps 3 and 4 require sphericity testing (Mauchly's W) in addition to the standard checks; Cook's D and Levene's are replaced by appropriate mixed-model diagnostics." In Step 3, add a condition branch: if repeated-measures, add Mauchly's test to the assumption checklist. In the Pitfalls table, add a row for "Sphericity ignored in repeated-measures designs."

---

**W5. Severity triage is absent — all errors look equally serious.** [MEANINGFUL]

The skill flags a wide range of issues — from scale misdescription in the Methods section (cosmetic) to N/A-coded-as-score (conclusion-reversing). A user reading an audit will experience every flag at the same weight. There is no mechanism for distinguishing "this changes your main conclusion" from "this is a reporting inaccuracy with no effect on inference." This undercuts communication with the very stakeholder audiences the skill claims to address.

**Concrete fix (SKILL.md):** In Step 5 (Interpret and write up), add an instruction: "When reporting audit findings, tag each issue with a severity: [CRITICAL] — affects the direction, significance, or magnitude of at least one primary finding; [MODERATE] — affects interpretability, effect-size precision, or threatens one secondary finding; [MINOR] — reporting inconsistency, style deviation, or limitation not affecting conclusions. Lead the Audit Summary with CRITICAL items." In the APA report skeleton, add "Audit Summary (Severity-Stratified)" as the first subsection of Results for Audit & Reproduce mode.

---

**W6. Non-survey / experimental / A/B-test data has no acknowledged entry path.** [MEANINGFUL]

The skill's description says "statistical tests (t-tests, ANOVA, regression, mediation, chi-squared)" but the entire data-inspection step is written for Qualtrics survey exports — metadata rows, response scales, N/A codes, Likert composites. An analyst handed a product A/B-test CSV (binary outcome, randomization check needed, possible SUTVA violations) or a lab experiment dataset (randomization, counterbalancing, demand characteristics) will find that Step 1 simply doesn't describe their data structure. The Pitfalls checklist is also entirely survey-centric.

**Concrete fix (SKILL.md):** Step 1 should open with a data-source classification prompt (not just format detection): "Identify data provenance: (a) survey/self-report, (b) randomized experiment or A/B test, (c) observational/administrative data, (d) physiological/behavioral trace data. For (b), add a randomization-check step (compare group demographics; report standardized mean differences for all pre-treatment variables). For (b) and (c), replace the Qualtrics N/A callout with the relevant silent-error trap for that data type (e.g., SUTVA violations, survivorship bias, non-compliance)." This extends the skill's coverage without scope-creeping into ML.

---

## Gaps

**G1. Preregistration interaction is unaddressed.** [MEANINGFUL]

A growing proportion of the skill's target audience — grad students and researchers — operate under preregistration norms (OSF, AsPredicted). The skill has no concept of confirmatory vs. exploratory analysis, no guidance on how to flag deviations from a preregistered plan, and no instruction for labeling post-hoc exploratory analyses correctly in the APA write-up. This is not scope creep; it is squarely in the APA/JARS-Quant reporting standard the skill claims to follow.

**Concrete fix (SKILL.md):** Add to Step 0 intake: "If the user mentions a preregistration, ask for the preregistration URL or document and operate in **Registered Report** sub-mode: tag every analysis as [CONFIRMATORY] (matched to prereg) or [EXPLORATORY] (deviation or addition) in the Results section." In Step 5, add: "Deviations from preregistered hypotheses, sample sizes, or analysis plans must be disclosed explicitly, following JARS-Quant Table 2."

---

**G2. Garden-of-forking-paths / multiple-comparison problem has no systematic handling.** [MEANINGFUL]

The skill warns about a single suppression effect and inflated R² but has no systematic treatment of multiple comparisons. A user running three hypotheses, five covariates, and two mediators will see no prompt to apply FDR correction or at minimum acknowledge the inflation of familywise error rate. This is the exact scenario of User 1 (grad student with Qualtrics survey and a draft paper) — these papers routinely test every variable against every other without correction.

**Concrete fix (SKILL.md):** Add to Step 4: "Count the total number of significance tests performed. If > 3, report the Bonferroni-corrected alpha threshold alongside uncorrected results, OR apply FDR correction (Benjamini-Hochberg) and report adjusted p-values. State the correction method explicitly. For exploratory analyses, mark each test [EXPLORATORY] and note that corrections are advisory." This keeps it practical (not a blanket false-discovery-rate lecture) and directly serves the target user population.

---

**G3. Intake mode selection is not robust to ambiguous inputs.** [NITPICK]

The intake table is binary along two dimensions (data present / absent, paper present / absent) but real inputs are messier: a user pastes SPSS output tables (structured numbers, not raw data) and asks "are these results right?" — is this Audit & Reproduce or Critique? A user uploads a CSV and says "I haven't written anything yet but I have a hypothesis" — is this Analyze or Consult? The table has no tiebreaker rule.

**Concrete fix (SKILL.md):** Add a row of disambiguation notes below the intake table: "If structured output (tables, SPSS output) is provided without raw data, treat as Critique unless the user explicitly asks for reproduction. If data is present but no analysis has been run yet, default to Analyze regardless of whether a research question has been stated."

---

**G4. The Critique mode (paper only) has no workflow steps.** [MEANINGFUL]

Three of the four intake modes (Analyze, Audit & Reproduce, Consult) have implicit or explicit steps in the workflow. Critique mode — triggered when only a paper is present — has no dedicated path at all. A user submitting a paper for peer-review-style critique will watch the skill enter Critique mode and then... proceed to Step 1 (Inspect the data), which immediately breaks because there is no data. The agent must improvise.

**Concrete fix (SKILL.md):** Add a "Critique mode workflow" block after the intake table, before Step 1. Minimum content: (a) extract all reported statistics and organize them into a table (N, test statistic, df, p, effect size, CI) per hypothesis; (b) apply internal consistency checks (reported df consistent with reported N? Effect size magnitude consistent with reported test statistic?); (c) run through the Pitfalls checklist items that can be assessed from text alone (items 1–9 have textual signals); (d) identify what cannot be verified without data and flag those items explicitly. This is at most 10 lines in SKILL.md; the depth belongs in references/audit-checklist.md.

---

**G5. No guidance on handling multiple candidate analyses (researcher degrees of freedom disclosure).** [NITPICK]

The skill is authoritative on one analysis path but silent on cases where the "right" analysis is genuinely contested — e.g., whether to use ANCOVA vs. change scores for pre-post data, or whether to include a borderline influential observation. Users will make these choices invisibly, and the resulting report will look definitive. The skill should prompt for sensitivity analyses on contested decisions.

**Concrete fix (SKILL.md):** Add to Step 5: "For any analysis where a defensible alternative specification exists (different outlier exclusion rule, covariate inclusion, transformation choice), run the alternative as a sensitivity check and report both. If results differ in significance or direction, treat the analysis as inconclusive and say so. Do not present one arbitrarily chosen specification as the definitive finding."

---

**G6. README "Files" section is stale and misleading.** [NITPICK]

README.md lists only SKILL.md + LICENSE. It omits NOTICE and — after the overnight upgrade lands — will omit the references/ directory entirely. A user reading README to understand repo structure before installing will have an incomplete picture.

**Concrete fix (README.md):** Update the Files section to reflect actual repo contents, including references/ with one-line descriptions of each file once those files are created (per D1 in the PRESERVE contract).

---

*Total items: 6 MEANINGFUL weaknesses, 5 additional gaps (3 MEANINGFUL, 2 NITPICK).*
