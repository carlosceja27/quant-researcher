# WORKORDER — final (orchestrator-approved)

Synthesized by gpt-oss:120b from 6 audits + 6 research briefs; reviewed, corrected, and
extended by the orchestrator (Fable 5). Corrections to the machine draft are logged at the
bottom and in RUNLOG. Implementation agents: work ONLY on your assigned files; follow the
PRESERVE contract in RUNLOG.md §Phase 1 absolutely.

## Final file layout (decision)

```
SKILL.md                                (lean core — target ≤300 lines, currently 235)
references/test-selection.md            (NEW — test decision tree + assumption triage + designs)
references/audit-checklist.md           (NEW — expanded ~20-item audit checklist + remediation)
references/apa-report-skeleton.md       (NEW — APA/JARS report scaffold + notation rules)
references/effect-sizes-and-power.md    (NEW — effect-size reference card + power analysis)
references/reporting-language.md        (NEW — approved/prohibited phrasing + labels)
README.md                               (refresh)
CHANGELOG.md                            (NEW — orchestrator writes)
examples/                               (NEW — Phase 7 E2E run artifacts)
```
No `references/notation.md` (folded into apa-report-skeleton.md). No scripts/ dir (cross-platform
constraint — note the rationale in README).

---

## CORE items — SKILL.md (Agent A)

- **A1 EXTEND frontmatter**: Trim `description:` to ≤50 words keeping core triggers (survey
  data CSV/XLSX/SAV, statistical tests, p-values/effect sizes, Likert/Qualtrics/SPSS, audit-and-
  reproduce default). Do NOT add a version field (orchestrator does that).
  [audit-architecture W4]
- **A2 EXTEND Step 0**: Add a fifth intake row: design/power question with no data yet →
  **Plan** mode — a-priori power & sample-size planning; point to
  `references/effect-sizes-and-power.md`. [audit-scope-ux W1]
- **A3 ADD after Step 0**: Compact "Critique mode path" note: when no data is provided, Steps
  1–4 are replaced by: extract every reported statistic → recompute internal consistency (df
  plausibility, p-vs-statistic agreement) → run the text-accessible pitfall scan → explicitly
  list what cannot be verified without raw data. 4–6 lines max; deeper guidance lives in
  audit-checklist.md. [audit-scope-ux G4]
- **A4 EXTEND Step 1**: Add compact data-integrity bullets: duplicate-respondent check on the
  ID column; out-of-range check of min/max vs documented scale; missingness beyond counting —
  per-variable rates, missingness-indicator correlations (MAR reasoning), and the three-tier
  rule (<5% & MCAR-plausible → listwise with note; 5–30% MAR-plausible → MI via statsmodels
  MICE (or R mice) with m ≥ 20; >30% → major limitation flag). Little's MCAR test: name it,
  note it's R-native (naniar) and cannot prove MCAR. Keep each bullet 1–2 lines; deep detail
  goes to audit-checklist.md. [audit-reproducibility W3/G1/G3; brief-methods-depth 7;
  brief-dataset-auditing C5/C6]
- **A5 EXTEND Step 2**: Add: reverse-coded item verification (item-total correlations);
  careless-responding screen (longstring, intra-individual variability, Qualtrics Duration);
  minimal codebook requirement (variable name, question text, value labels, missing codes —
  reconstruct and confirm with user if absent); ordinal/Likert rule (single items = ordinal →
  Spearman/ordinal models; composites of ≥4 items may be treated as interval); reliability =
  Cronbach's α with CI via pingouin, note ω needs R psych::omega / JASP / jamovi. Keep tight;
  detail in audit-checklist.md. [audit-reproducibility G2/G4/G5; audit-statistical-correctness
  G4/G5; brief-dataset-auditing C7/C8; brief-tooling 3]
- **A6 EXTEND Step 3 (assumption checks — the big correctness fix)**:
  1. REMOVE post-hoc power; REPLACE with sensitivity analysis ("smallest effect detectable at
     80% power given N", statsmodels.stats.power). [Lakens 2014; Hoenig & Heisey 2001;
     audit-statistical-correctness W4; brief-statistical-rigor 3]
  2. Welch's t / Welch ANOVA as unconditional defaults; Levene is a diagnostic to report, not
     a switch. [Delacre et al. 2017; brief-statistical-rigor 1; brief-methods-depth 1]
  3. Normality: Shapiro-Wilk on RESIDUALS (never the raw DV for regression); pair with Q-Q
     plot; note low power at small n and over-sensitivity at large n (n > ~200: decide
     visually); do NOT auto-switch to nonparametric on p < .05 — prefer robust methods
     (see test-selection.md). [audit-statistical-correctness W1; brief-statistical-rigor 2]
  4. VIF: >5 yellow / >10 red, heuristic not law; say what to DO (report inflated SEs,
     avoid interpreting individual coefficients, consider combining collinear predictors).
     [audit-statistical-correctness W3]
  5. Cook's D: keep 4/n flag; add remediation — refit with and without the case(s), report
     both; never delete without justification. [audit-statistical-correctness W7]
  6. Regression: heteroscedasticity-robust HC3 SEs as default for OLS inference
     (statsmodels get_robustcov_results(cov_type='HC3')). [brief-methods-depth 2]
  7. Clustered/nested data trigger: if a grouping variable exists, compute ICC before
     single-level OLS; ICC > .05 with clusters → mixed model or cluster-robust SEs.
     [brief-methods-depth 4]
  8. Observations-per-predictor: soften to guideline (≥10:1, prefer ≥20:1), warn-not-fail.
     [audit-statistical-correctness W5]
  Point to references/test-selection.md for the full triage tree.
- **A7 EXTEND Step 4**:
  1. Multiple comparisons (NEW subsection): count the tests; pre-specified families → Holm
     (uniformly better than Bonferroni); exploratory sets → Benjamini-Hochberg FDR; label
     results accordingly. [brief-statistical-rigor 4; audit-statistical-correctness G1]
  2. Effect-size CIs mandatory (not "where applicable") for primary/secondary tests; pingouin
     returns d/η²/r with CIs; bootstrap when no closed form. [audit-reporting-standards W2;
     brief-reproducibility C2]
  3. χ² preconditions: ≥80% of expected counts ≥5, none <1; else Fisher's exact / collapse
     categories. [audit-statistical-correctness G7]
  4. Counts/skewed DVs: fit Poisson, check dispersion (Pearson χ²/df > ~1.5 → negative
     binomial). Extends existing Pitfall 10. [brief-methods-depth 3]
  5. Mediation: bootstrap indirect effects (pingouin.mediation_analysis, B ≥ 5000), NOT
     Baron-Kenny causal steps or Sobel; binary/ordinal DV or moderated mediation → R
     (mediation/lavaan) or PROCESS; cross-sectional mediation = association-based, never
     causal pathways. [brief-methods-depth 5/6; audit-code-tooling]
  6. Reproducibility block: np.random.default_rng(seed) for ALL stochastic steps, print the
     seed; print Python + package versions at top of analysis output. [brief-reproducibility
     C5/C6]
  7. LLM-integrity rules (NEW, short): state the test-selection rationale (data level, design,
     assumptions) BEFORE writing code; every number in prose must be copied verbatim from code
     output. [brief-llm-failure-modes CORE-1/CORE-6]
- **A8 ADD between Step 4 and Step 5**: Relocate the pitfalls quick-scan here, retitled
  "Quick-Scan Checklist (run before writing up)". Keep ≤12 rows: existing 10 + #11
  cross-sectional mediation sold as causal pathway + #12 exploratory findings presented as
  confirmatory (HARKing/forking paths). Add one-line cross-check row: "Every number in the
  draft matches code output verbatim?" Expanded version pointer to audit-checklist.md stays.
  [audit-architecture W3; brief-methods-depth 5; brief-statistical-rigor 5;
  brief-llm-failure-modes CORE-2]
- **A9 EXTEND Step 5**:
  1. Mandatory design statement before interpretation: "This is a [cross-sectional/experimental/
     longitudinal] design; inferential scope is [association/causation]." [brief-llm-failure-modes
     CORE-4]
  2. Covariate-role sanity check: before adjusting, classify each covariate as confounder
     (adjust) / mediator (don't, for total effects) / collider (never); one warning line, detail
     in test-selection.md. [brief-methods-depth 8]
  3. Label every result primary / secondary / exploratory (JARS); unregistered studies default
     to exploratory framing. [brief-reproducibility C1/C4]
  4. Tighten CI rule: also ban "95% probability the parameter is in this interval"; note the
     CI-overlap misconception (overlapping 95% CIs can still differ at p < .05); point to
     reporting-language.md. [brief-statistical-rigor 6]
- **A10 EXTEND Step 6**: Replace the inline APA skeleton (~20 lines) with a 2–3 line callout to
  references/apa-report-skeleton.md (structure, JARS items, notation, tables, availability/
  prereg statements). Add severity triage for Audit & Reproduce mode: findings tagged
  [CRITICAL — changes conclusions] / [MODERATE — changes numbers, not conclusions] /
  [MINOR — cosmetic], with a severity-ordered Audit Summary at the top of Results.
  [audit-architecture W2; audit-scope-ux W5]
- **A11 EXTEND Interaction Style**: "When the user disputes a flag" protocol: restate the
  finding anchored to code output (do not soften); offer side-by-side sensitivity analysis
  (their way vs corrected); if they insist, proceed with a mandatory Researcher Notes box in
  Results documenting the dispute and impact. [audit-scope-ux W2; brief-llm-failure-modes
  CORE-3]
- **A12 EXTEND Tool Usage table**: add rows — pyreadstat for .sav (returns (df, meta);
  meta.variable_value_labels detects the N/A trap; pd.read_spss drops labels); XLSX via
  pd.read_excel with the same Qualtrics skiprows caveat; pingouin (effect sizes + CIs, α with
  CI, Welch ANOVA, mediation); power analysis (statsmodels.stats.power; scipy.stats simulation-
  based power); seeds/versions row; literature citations must be verified via web search before
  inclusion — never cite from memory. Add the no-scripts note if space allows (else README).
  [audit-code-tooling all; brief-tooling 1/2/6; brief-llm-failure-modes CORE-5]

Anti-bloat: A must keep SKILL.md ≤300 lines. Where an item says "detail lives in references/",
write 1–2 lines + pointer, not paragraphs.

## CORE items — references/test-selection.md + effect-sizes-and-power.md (Agent B)

- **B1 ADD test-selection.md**: text decision tree: outcome type (continuous/ordinal/count/
  binary) × design (between/within/mixed; 2 groups/>2; nested?) × assumption status → test.
  Welch t / Welch ANOVA defaults; paired & repeated-measures branch (paired t, RM-ANOVA +
  sphericity/Greenhouse-Geisser, mixed models); ordinal branch (Spearman, Mann-Whitney with its
  real hypothesis — stochastic dominance, not means, and unequal-variance fragility; ordinal
  logistic); counts branch (Poisson → dispersion check → negative binomial; excess zeros note);
  assumption-violation triage table (what failed → robust option → nonparametric option →
  what changes in interpretation); robust toolbox (trimmed means, HC3, bootstrap percentile vs
  BCa, B ≥ 5000 for CIs, ~10000 for percentile stability); clustering/ICC guidance + statsmodels
  MixedLM limits (no crossed random effects/GLMM → R lme4/afex/brms); missing-data decision
  tree (three tiers, statsmodels MICE or R mice, FIML note); mediation path (bootstrap indirect
  effects, pingouin limits — continuous outcomes only, PROCESS listwise-deletion warning, R for
  advanced); covariate roles (confounder/mediator/collider with 2–3-line DAG intuition);
  short Bayesian pointer (estimation complement, JASP/brms — honest 5 lines, not a mode).
  [briefs: methods-depth, statistical-rigor, tooling; audits: statistical-correctness, scope-ux]
- **B2 ADD effect-sizes-and-power.md**: reference card by test family — Cohen's d (pooled vs
  Welch-consistent denominator), Hedges' g small-sample correction, η²/partial η² (difference,
  when they diverge, factorial caveat), ω² less-biased alternative, r/Fisher-z CI, Cramér's V,
  odds ratio; benchmarks table WITH the caveat that field-specific benchmarks beat Cohen's
  defaults; which effect sizes have closed-form CIs vs need bootstrap; Python calls for each
  (pingouin/statsmodels). Power section: a-priori workflow (SESOI → α, power, design → n via
  statsmodels.stats.power, solve_power examples); sensitivity analysis (the post-hoc-power
  replacement — smallest detectable effect at 80% given N); NEVER observed/post-hoc power +
  one-line reason (deterministic function of p); G*Power note (stale but ubiquitous; input
  errors common), JASP/jamovi as free GUI cross-checks. [briefs: statistical-rigor 3,
  methods-depth, tooling 6/7; audit-reporting-standards G3]

## CORE items — references/audit-checklist.md + apa-report-skeleton.md (Agent C)

- **C1 ADD audit-checklist.md**: the promised expanded checklist (~20 items). Each item: what
  to check / why it matters (mechanism, 1–2 lines) / remediation. Cover: the 10 SKILL.md
  pitfalls expanded + duplicates; out-of-range values; reverse-coding verification; careless
  responding (longstring >10 identical, IRV < ~0.3, Duration < ~1/3 median or <30s flag,
  attention checks; report flagged n; sensitivity analysis with/without); missingness pattern
  workup (rates per variable, indicator correlations, Little's test caveats — R-native, can't
  prove MCAR); floor/ceiling (≥15% at an extreme → flag + consequence); Qualtrics-specific:
  three-row header anatomy (header / question text / ImportId JSON), N/A-first→coded-1
  mechanism (sequential recode default), silent "don't know" exclusion (compare labeled vs
  numeric export row counts), post-launch recode freeze (non-sequential codes = edited survey);
  multivariate outliers (robust Mahalanobis via MCD, masking problem with classical MD);
  exclusion decisions must be code with before/after row counts; severity tags
  [CRITICAL]/[MODERATE]/[MINOR] definitions. End with the Critique-mode (no-data) subset:
  which checks are text-accessible (df plausibility, p-vs-statistic recompute via
  scipy.stats.t.sf etc., scale-range consistency, phantom-scale detection) and which are
  impossible without data (state them). [audit-reproducibility; brief-dataset-auditing all;
  audit-scope-ux W5/G4]
- **C2 ADD apa-report-skeleton.md**: full APA 7 report scaffold (current Step 6 skeleton as the
  base — copy it verbatim from SKILL.md then extend): Method gains Participants flow (recruited
  → excluded with reasons → final analytic N), a Data Analysis subsection (software + versions,
  α level, confirmatory/exploratory designation, planned tests, assumption-handling strategy,
  missing-data strategy), preregistration statement placeholder ("This study was (not)
  preregistered [+ registry URL]"), data/code availability statement placeholder. Notation
  section: italics for statistical symbols (*t*, *F*, *p*, *r*, *d*, *β*), no leading zero for
  bounded-by-1 quantities (p = .03, r = .45), exact p to 2–3 decimals with p < .001 floor,
  df templates: *t*(47) = 2.10, *F*(2, 87) = 4.31, χ²(3, N = 120) = 9.42; effect size + 95% CI
  inline format: d = 0.52, 95% CI [0.11, 0.93]. Table/figure rules: numbered, italic titles,
  "Note." row, no vertical rules. JARS-Quant checklist (condensed, the items an agent can
  actually satisfy). [audit-reporting-standards all; brief-reproducibility C1–C6]

## CORE items — references/reporting-language.md + README.md (Agent D)

- **D1 ADD reporting-language.md**: find-and-replace pairs table: causal verbs (drives/causes/
  produces/impacts → is associated with / predicts [statistically]); proof language (proves/
  confirms/demonstrates → supports / is consistent with / we reject the null); CI phrasing —
  approved template + the two banned forms ("95% chance the true mean is in this interval",
  "95% probability the parameter lies here") + CI-overlap misconception note; hedging
  vocabulary for underpowered results (exploratory, preliminary, hypothesis-generating);
  hypothesis-classification labels (primary/secondary/exploratory) with example sentences;
  Researcher Notes box template (for disputed-flag cases, per SKILL.md Interaction Style);
  severity-tag phrasing examples; suppression-effect description template. [briefs:
  statistical-rigor 6, reproducibility C1; audit-scope-ux W2/W5]
- **D2 EXTEND README.md**: update Files section to a directory tree including references/,
  CHANGELOG.md, examples/; add 3–5 bullet "What's new in 1.1.0" summary; one-line no-scripts
  rationale ("all analysis code is generated inline at run time — keeps the skill portable to
  platforms without a filesystem"); PRESERVE the cross-platform section and author/license
  sections untouched (update only the file-listing claims within them if stale). Mention that
  references/ files travel with the skill and should be uploaded/pasted alongside SKILL.md on
  non-Claude platforms. [audit-architecture W5/W6; RUNLOG D5]

## Orchestrator-only items (no agent)

- **O1**: `version: 1.1.0` in SKILL.md frontmatter after Agent A finishes.
- **O2**: CHANGELOG.md (Keep-a-Changelog style; 1.0.0 = initial release, 1.1.0 = this pass).
- **O3**: Design-record note in research/overnight-2026-07-02/ for cross-file consistency.

## CONTEXT items (do if room; all agents)

- **X1** (A): skiprows caveat — verify what the first rows actually contain before skipping
  (legacy exports may have 2 rows, not 3). [brief-dataset-auditing C1]
- **X2** (C): missingness visualization pointer (missingno in Python, naniar in R). [C5]
- **X3** (B): JASP 0.19.3 / jamovi 2.7.12 versions dated 2026-07 with re-verify note. [tooling]
- **X4** (A): save-the-analysis-script guidance — offer a consolidated .py/.qmd artifact at the
  end so numbers stay traceable after the session. [audit-reproducibility W5]
- **X5** (D): reporting-language — add "measured vs anecdotal" hedge examples for citing prior
  literature.

## REJECTED / CORRECTED from the machine draft (logged)

1. **`pingouin.mice` wrapper (draft C18) — FABRICATION.** pingouin has no MICE. Corrected to
   statsmodels MICE (statsmodels.imputation.mice) or R mice.
2. **`references/notation.md` as a 6th file (draft C35/X14)** — rejected for consolidation;
   notation lives in apa-report-skeleton.md.
3. **Draft omitted [CORE] items** now restored: Critique-mode path (A3), Plan mode row (A2),
   severity triage (A10/C1), verbatim-number + cross-check + citation-verification + rationale-
   before-code controls (A7/A8/A12), HC3 default (A6), ICC trigger (A6), collider/mediation
   pitfalls (A8/A9), effect-sizes reference card (B2), Participants-flow + Data-Analysis
   subsection in skeleton (C2).
4. **`pip freeze | grep` row (draft X8)** — dropped as duplicate of the version-print rule.
5. **pyprocessmacro recommendation (draft C28)** — dropped (maintenance status unverified);
   R mediation/lavaan/PROCESS pointer retained.
6. **Draft C6 rationale** misattributed the no-scripts note to the PRESERVE contract — content
   kept (README), rationale corrected to audit-architecture W5.

## Contradictions, gaps & cautions

- Little's MCAR test: dataset-auditing brief recommends it with caveats; no maintained Python
  implementation — guidance must name the R route and the indicator-correlation fallback, not
  pretend a Python one-liner exists.
- ω (McDonald's omega): recommended by JARS-era guidance but no validated Python path —
  the honest fix is α-with-CI in Python + explicit R/JASP pointer for ω (both audits agree).
- Package versions cited (pingouin 0.6.1, pyreadstat 1.3.5, JASP 0.19.3, jamovi 2.7.12, scipy
  1.15 power) are time-sensitive → mark "as of 2026-07" wherever stated in references/.
- Mann-Whitney "tests medians" is a common misstatement — test-selection.md must state the
  stochastic-dominance interpretation precisely.
- Anti-bloat: total ADDs are large but confined to references/; SKILL.md net growth must stay
  ≤65 lines (235 → ≤300) after the ~25-line skeleton/description removals.
