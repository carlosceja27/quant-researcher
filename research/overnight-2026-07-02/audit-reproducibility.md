# Audit Report: Reproducibility & Dataset-Audit Rigor
**Lens:** Reproducibility and dataset-audit completeness  
**Auditor role:** Adversarial critic #N (of 6) — overnight upgrade run, 2026-07-02  
**Files reviewed:** `SKILL.md`, `README.md`, `research/overnight-2026-07-02/RUNLOG.md`  
**Scope:** Survey / social-science data auditing; frequentist-first. No ML/data-engineering scope.

---

## Strengths

1. **Per-test n reporting is explicitly mandated.** Step 4 requires "Sample size used in that specific test (which may differ from total N if there is listwise deletion)." This is the single most important reproducibility hook for multi-item scales with partial missingness, and the skill gets it right.

2. **Flag-don't-fix rule is enforced.** The Interaction Style section ("If anything looks wrong, flag it immediately — do not silently fix and move on") and the Common Pitfalls checklist both treat undisclosed analyst decisions as primary dangers. This directly supports audit trails.

3. **Code-over-arithmetic guardrail.** The hard constraint that all arithmetic runs through Python (`scipy.stats`, `statsmodels`, `numpy`, `pandas`) — never LLM mental math — is stated twice (Step 4 and Tool Usage table) and is enforced in the PRESERVE contract. This is the strongest reproducibility anchor in the skill.

4. **Effect sizes and CIs are required for every test.** Step 4's reporting list (test statistic, df, exact p-value, effect size, CI, per-test n) is complete by conventional standards and matches APA JARS requirements. This prevents the "significant p, no magnitude" failure mode.

5. **Qualtrics metadata-row handling is specific and actionable.** The `skiprows=[1,2]` guidance in the Tool Usage table and the Qualtrics trap callout (Step 1) are concrete enough for a third party to reproduce the exact row-exclusion logic.

6. **Suppression and inflated-R² warnings are explicit.** Both are named mechanisms, not vague "be careful" caveats, and carry specific detection criteria (near-zero bivariate r + significant partial; n/k < 10 threshold).

7. **APA report skeleton mandates an "Assumption Checks" subsection.** Burying assumption results in running prose is a common reproducibility failure; the required structure prevents it.

8. **"Every number traceable to a re-runnable code block" is in the PRESERVE contract.** This is stated as a hard guardrail, not aspirational guidance.

---

## Weaknesses

### W1 — No random-seed requirement [MEANINGFUL]

**Problem:** The skill mandates Python execution but never requires setting a random seed before any stochastic step (bootstrap CIs, permutation tests, train/test splits if any, Shapiro-Wilk on large N via sampling). A third party re-running the code will get numerically identical results only for exact deterministic procedures; any stochastic step silently breaks reproducibility.

**Fix:** Add one sentence to Step 4, immediately after the "Execute all computations in Python" sentence:

> At the top of every analysis script, set `numpy.random.seed(42)` (or document whatever seed you choose). Record the seed in the code header comment and in the Methods section so a third party can reproduce stochastic results exactly.

**File:** `SKILL.md` (Step 4).

---

### W2 — No package-version capture requirement [MEANINGFUL]

**Problem:** Step 4 specifies the libraries but not their versions. `scipy.stats` pinning requirements changed between 1.x and 1.10+; `statsmodels` OLS standard errors changed defaults in 0.14. A report that lists "Python 3.14, scipy, statsmodels" cannot be reproduced if the reader installs current versions a year later and gets different numerical output.

**Fix:** Add to the Tool Usage table or Step 4 close:

> At the end of any analysis session, run `pip freeze | grep -E 'scipy|statsmodels|numpy|pandas'` and paste the version block into the report's Methods or a supplementary code comment. Minimum required: Python version + the four core libraries.

**File:** `SKILL.md` (Step 4 or Tool Usage table).

---

### W3 — Missingness handling stops at counting; no MCAR/MAR/MNAR reasoning required [MEANINGFUL]

**Problem:** Step 1 requires "count missing values and identify how missingness is encoded." This is necessary but insufficient for reproducibility and for valid analysis decisions. The choice between listwise deletion, pairwise deletion, and multiple imputation is consequential — and currently undocumented. A reader who gets the same raw file cannot know which observations were excluded or why.

Specifically missing:
- Little's MCAR test (or at minimum a descriptive comparison of completers vs. non-completers on key variables)
- Explicit documentation of which missing-data mechanism was assumed and why
- A count of observations lost to listwise deletion per test (distinct from per-test n, which is already required)
- A sensitivity note if > 5% of cases on any analysis variable are missing

**Fix (SKILL.md, Step 1, after the missingness encoding bullet):**

> After counting, assess the missingness pattern: (a) Are missing values distributed randomly across subgroups, or concentrated (e.g., one condition, one demographic)? (b) Run Little's MCAR test if n ≥ 50. (c) Document which mechanism you're assuming (MCAR / MAR / MNAR) and why. (d) If > 5% of cases on any variable are missing, report the consequence for each affected test: how many observations were dropped by listwise deletion, and whether a sensitivity check (pairwise deletion or simple imputation) changes the conclusion.

**File:** `SKILL.md` (Step 1).

---

### W4 — No requirement to document exclusion decisions as re-runnable code [MEANINGFUL]

**Problem:** The skill correctly requires flagging problems (don't silently fix), but it never requires that exclusion decisions be expressed as executable code rather than prose descriptions. A statement like "we excluded 4 participants who failed the attention check" cannot be reproduced without knowing *which* rows were dropped and by what criterion. An analyst who writes `df = df[df['att_check'] == 1]` is reproducible; one who drops rows interactively is not.

**Fix:** Add to Step 2 (Audit codebook) or Step 4 (Run the analysis):

> Every exclusion must be a code statement, not just a prose note. Document: (a) the variable and threshold used (`df = df[df['att_check_score'] >= 2]`), (b) how many rows were removed (print before/after shapes), and (c) whether the exclusion was pre-specified or post-hoc. Post-hoc exclusions require a sensitivity analysis with the full sample.

**File:** `SKILL.md` (Step 2).

---

### W5 — No requirement to save or export the analysis script [MEANINGFUL]

**Problem:** The PRESERVE contract says "every number traceable to a re-runnable code block," but the skill never tells the analyst to *save* the script. In a chatbot session, code blocks disappear when the session closes. A third party reading the APA report cannot reproduce the analysis if the code only ever lived in a chat window.

**Fix:** Add to Step 6 (Format the output) or the Tool Usage table:

> Before delivering the final report, collect all code blocks into a single `.py` script (`analysis.py`) and include it as an appendix or supplementary file. The script must be self-contained: it reads from the raw data file, applies all exclusions and recodes, runs all tests in sequence, and prints every number that appears in the report.

**File:** `SKILL.md` (Step 6 or Tool Usage table).

---

## Gaps

### G1 — No duplicate-respondent check [MEANINGFUL]

**Problem:** Step 1 inspects shape, dtypes, and missingness, but never checks for duplicate survey responses. In Qualtrics and similar platforms, duplicate rows arise from: browser back-button resubmits, test responses left in the export, accidental double-entry in panel recruitment. Including duplicates inflates n and distorts variance estimates. There is no instruction to check `df.duplicated()` on any identifier column.

**Fix:** Add to Step 1 (after the Qualtrics metadata row check):

> Check for duplicate respondents: `df.duplicated(subset=['ResponseId']).sum()` (or equivalent unique-identifier column). If duplicates exist, flag immediately and do not proceed until a deduplication rule is agreed with the user (keep-first, keep-last, or drop-all). Record which rows were removed and why.

**File:** `SKILL.md` (Step 1).

---

### G2 — No straight-lining / careless-responding detection [MEANINGFUL]

**Problem:** Step 1 and Step 2 audit coding decisions but not response quality. Straight-liners (respondents who select the same option for every item in a scale) produce internally consistent-looking data that suppresses true variance and biases reliability estimates upward. This is a well-documented threat to survey data validity (Meade & Craig, 2012), and it is completely absent from the skill's audit steps and the 10-pitfall checklist.

**Fix:** Add to Step 2 (Audit codebook and variable construction), under a new "Response quality" bullet:

> For multi-item scales with ≥ 5 items, compute within-respondent variance across scale items. Flag respondents with zero or near-zero variance (straight-liners). Separately, if the survey included attention-check items (instructed-response items), report the pass rate and exclude failures using a pre-specified rule. Document both checks as code.

**Fix (reference file):** Add to `references/audit-checklist.md` once created: straight-lining detection (IQR of per-respondent SD on each scale), attention-check exclusion criteria, and the consequence of not excluding careless responders on effect sizes.

**Files:** `SKILL.md` (Step 2); `references/audit-checklist.md`.

---

### G3 — No out-of-range value detection [MEANINGFUL]

**Problem:** Step 1 counts missingness and examines response scales, but never explicitly requires a range check: values outside the declared scale range (e.g., a 7 where the scale is 1–5, a negative age) are silent data corruption that none of the six steps would catch under the current instructions. This is a basic data-integrity check standard in any audit context.

**Fix:** Add to Step 1 (after the missingness bullet):

> For every numeric variable, print `df[col].min()` and `df[col].max()` and compare against the declared scale range. Flag any out-of-range values immediately. Do not treat them as missing without user confirmation of the source (import error, manual entry error, legitimate skip code).

**File:** `SKILL.md` (Step 1).

---

### G4 — Reverse-coded items have no audit requirement [MEANINGFUL]

**Problem:** Step 2 documents composite construction (mean vs. sum, non-applicable exclusions) but never requires verifying that reverse-coded items were actually reversed before computing scale means. Failure to reverse-code is one of the most common and hardest-to-detect errors in student research — a scale with two reversed items that are never flipped will have suppressed alpha and a biased mean. The skill's existing alpha discussion (Pitfall #9) notes single-item scales cannot produce alpha, but never checks whether multi-item scale alpha is plausible given the coding.

**Fix:** Add to Step 2:

> For every multi-item scale, identify any items that were presented in reverse valence. Confirm in code that those items were recoded before computing the composite (`df['item_r'] = (scale_max + scale_min) - df['item']`). Print the item-total correlations for each item; a negative item-total correlation on a supposedly positive-direction item is a flag for a missed reversal.

**File:** `SKILL.md` (Step 2).

---

### G5 — No data-dictionary / codebook verification step [MEANINGFUL]

**Problem:** Step 2 says to document variable construction, but it assumes the analyst *knows* what each variable means. In practice, users frequently upload data with no codebook, or with a codebook that diverges from the actual export. The skill never instructs the analyst to ask for a data dictionary when one is absent, nor to cross-reference the column names against the survey instrument. Without this, the Qualtrics trap callout and the construct-definition checks in Step 2 rest on analyst assumption rather than verification.

**Fix:** Add to Step 2 (opening paragraph):

> If a data dictionary, codebook, or survey instrument is not provided alongside the data, request it before proceeding. Do not assume column names match construct labels. If no codebook is available, reconstruct one from the column names and first non-header rows, show it to the user for confirmation, and treat any unconfirmed mapping as provisional until verified.

**File:** `SKILL.md` (Step 2).

---

### G6 — No guidance on archiving outputs so report numbers trace to a specific run [NITPICK]

**Problem:** The "every number traceable to a re-runnable code block" guardrail covers the code, but not the outputs. If the code produces slightly different output on re-run (due to floating-point non-determinism, library version differences, or a seed not set — see W1/W2), there is no instruction to save the printed output alongside the script. This is a minor gap compared to W1–W5 but worth noting for archival reproducibility.

**Fix:** One sentence in Step 6: "Save the console output of the analysis script (or redirect stdout to `analysis_output.txt`) so the exact numbers submitted in the report can be verified against a specific run."

**File:** `SKILL.md` (Step 6).

---

### G7 — No guidance on documenting recode mappings as code rather than prose [MEANINGFUL]

**Problem:** Related to W4 but distinct: the skill identifies coding errors (Pitfall #1: N/A coded as a score; Pitfall #2: online behavior in offline DV) but never requires that the corrected recode be expressed as a code statement with the original → new mapping explicit. An analyst who writes "we recoded 1 to missing on the frequency variable" has not provided enough information for a third party to confirm whether values of 1 on *every* frequency variable were recoded, or only one. Recode mappings need to be expressed as explicit dictionaries or conditional statements.

**Fix:** Add to Step 2 (end of IVs bullet):

> Any recode must be expressed as an explicit mapping in code: `df['freq_clean'] = df['freq'].replace({1: np.nan})`. Prose descriptions of recodes ("we excluded the N/A category") are not sufficient for reproduction. Print value counts before and after each recode to confirm the transformation was applied correctly.

**File:** `SKILL.md` (Step 2).

---

## Summary of tags

| ID | Tag | One-line description |
|----|-----|----------------------|
| W1 | [MEANINGFUL] | No random-seed requirement for stochastic steps |
| W2 | [MEANINGFUL] | No package-version capture |
| W3 | [MEANINGFUL] | Missingness stops at counting; no MCAR/MAR/MNAR reasoning |
| W4 | [MEANINGFUL] | Exclusion decisions not required as re-runnable code |
| W5 | [MEANINGFUL] | No requirement to save/export the analysis script |
| G1 | [MEANINGFUL] | No duplicate-respondent check |
| G2 | [MEANINGFUL] | No straight-lining / careless-responding detection |
| G3 | [MEANINGFUL] | No out-of-range value detection |
| G4 | [MEANINGFUL] | Reverse-coded items have no audit requirement |
| G5 | [MEANINGFUL] | No data-dictionary verification step |
| G6 | [NITPICK] | No guidance on archiving console output alongside script |
| G7 | [MEANINGFUL] | Recode mappings not required as executable code |
