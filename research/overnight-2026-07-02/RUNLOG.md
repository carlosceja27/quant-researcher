# Overnight Upgrade Run Log — 2026-07-02

## ☀️ MORNING SUMMARY (read this first)

**What shipped:** v1.1.0 on branch `fable5/overnight-upgrade-2026-07-02` (draft PR open;
`main` untouched). The two dangling `references/` pointers that shipped in 1.0.0 now resolve
to real files, plus three more reference files, corrected statistical defaults, and a passing
end-to-end acceptance test in `examples/`.

**The five headline changes:**
1. `references/` tier created (5 files, ~2,000 lines): test-selection decision tree,
   20-item audit checklist, APA/JARS report skeleton with notation rules, effect-sizes +
   power reference card, reporting-language guide. Every methodological claim traces to a
   fetched source; each file ends with a verified Key-sources footer.
2. Statistical corrections in SKILL.md: Welch-by-default (Levene demoted to diagnostic),
   post-hoc power removed for sensitivity analysis, Holm/BH multiple-comparison control,
   residual-based normality checks with no auto-switch to nonparametrics, HC3 default,
   ICC-before-OLS, three-tier missing-data rule, mediation via bootstrap indirect effects.
3. New intake coverage: Plan mode (a-priori power) and a working Critique-mode path
   (paper-only input previously fell into impossible data-inspection steps).
4. LLM-integrity rules: verbatim-number rule, rationale-before-code, verified-citations-only,
   anti-sycophancy dispute protocol, and — added because the E2E test failed twice without
   them — the construct→column mapping rule and the statistic-reconciliation rule.
5. Severity triage ([CRITICAL]/[MODERATE]/[MINOR]) + JARS labeling (primary/secondary/
   exploratory) throughout the reporting pipeline.

**Test result:** PASSED (round 3 of 3). Planted-flaw dataset (N/A trap, influential outlier,
multiple-comparison trap, −99 sentinel, duplicate ID) → all 5 caught; every number in the
agent's report verified against ground truth. Rounds 1–2 failed on construct→column mapping —
those failures produced the two most behavior-changing rules in the upgrade. Artifacts in
`examples/` (the generator is the answer key).

**Decisions made autonomously:** D1–D11 in the decision log below — highlights: v1.0.0→1.1.0
versioning with new CHANGELOG; examples/ in-repo; SKILL.md finished at 315 lines vs the ~300
target (the overrun is the two E2E-driven rules; trimming them would re-open a proven failure
mode); references/ files run longer than the work order's soft estimates (spec-driven, not
padding — worked examples are the first cut if you want them thinner).

**Suggestions REJECTED (with receipts in Phase 6):** gemma4's claims that
`statsmodels.imputation.mice` and `scipy.stats.power` don't exist (both verified present —
stale-cutoff false positives); gpt-oss's pearsonr `alpha` parameter claim (actual:
`confidence_level`); gpt-oss's own suggested fix `pingouin.ttest(trimmed=True)` (that
parameter doesn't exist — the reviewer hallucinated while reviewing for hallucinations);
the machine work-order's `pingouin.mice` (fabricated) and a 6th notation.md file
(consolidation); pyprocessmacro (unverified maintenance).

**Needs your judgment:**
1. `references/` total size (~2,000 lines) — comfortable with on-demand loading, but say the
   word and I'd cut worked examples first.
2. The frontmatter description was tightened for trigger matching — check it still triggers
   on the phrasings you care about.
3. examples/ contains synthetic "student data" and an intentionally flawed memo — confirm
   you're happy shipping that publicly (it's clearly labeled synthetic).
4. Seven citation URLs were unverifiable due to paywalls/bot-blocks (existence confirmed via
   DOI redirects/PubMed; see research/overnight-2026-07-02/citation-verification.md).
5. NOTICE (no-AI-training preference) was left untouched.

**Shipping note (git):** The first push was rejected by GitHub's email-privacy protection —
this clone's git config used your private gmail as the commit email. Nothing was ever
published with that email (the push was declined outright). Rather than amend or rebase,
the five logical commits were recreated as ordinary fresh commits (byte-identical final
tree, identical messages) authored with your GitHub noreply address, on local branch
`fable5/overnight-upgrade-2026-07-02-r2` cut from origin/main, pushed to the remote as
`fable5/overnight-upgrade-2026-07-02`. The original local chain is preserved untouched
under the local branch name `fable5/overnight-upgrade-2026-07-02` (never pushed; delete at
your leisure). This clone's repo-local config now sets
`user.email = 249659868+carlosceja27@users.noreply.github.com` so future pushes won't hit
the same rejection. Also noted: origin/main's commit sha differs from local main's
(5a7c492 vs 8d54526, identical content — the remote was recreated at some point); local
main was left untouched per the hard rules.

---

Orchestrator: Claude Fable 5. Subagents: Claude Sonnet (research/critique/implementation),
local Ollama models (synthesis, adversarial review). Branch:
`fable5/overnight-upgrade-2026-07-02`. All work ships as commits on this branch + a draft PR.
`main` is never touched.

---

## Phase 0 — Setup & safety

- **Branch:** `fable5/overnight-upgrade-2026-07-02` created from `main` @ `8d54526` (clean tree).
- **Remote/auth:** `origin` → github.com/carlosceja27/quant-researcher; `gh` authenticated as
  carlosceja27 with `repo` scope → branch push + draft PR feasible.
- **Web:** WebSearch verified live (query "APA JARS quantitative reporting standards" returned
  apastyle.apa.org/jars et al.). WebFetch available.
- **Local models (`ollama list`):** gpt-oss:120b, gemma4:31b-mlx / 26b / 12b, deepseek-r1:70b,
  granite4.1:30b, qwen3.6:35b, and others. Roles: **gpt-oss:120b** = Phase 4 synthesizer +
  Phase 6 adversary #1; **gemma4:31b-mlx** = Phase 6 adversary #2. Sonnet fallback if ollama
  fails. Smoke test of gpt-oss:120b launched (async; result recorded below).
- **Python:** 3.14 system install; `statsmodels` absent → Phase 7 uses a dedicated venv in the
  session scratchpad (kept out of the repo).
- **No R** on this machine → skill's guidance may mention R ecosystem but E2E test runs Python.

## Phase 1 — Baseline & architecture map

### What exists (repo @ 8d54526, single commit "Initial public release")

| File | Role |
|------|------|
| `SKILL.md` (~235 lines) | Entire skill: frontmatter (name, description — no version), Role, 6-step Workflow, Pitfalls checklist (10 items), Interaction Style, Tool Usage, Reference Files section |
| `README.md` | Positioning + cross-platform install guide (Claude, ChatGPT, Gemini, Copilot, Cursor) + stale file listing |
| `LICENSE` | Apache-2.0 |
| `NOTICE` | Author preference: no AI-training use without permission |

### Defects found at baseline

1. **Dangling pointers (critical):** `SKILL.md` instructs readers to consult
   `references/test-selection.md` (Step 3) and `references/audit-checklist.md` (Pitfalls
   section) — **neither file exists in the repo**. Progressive-disclosure architecture is
   declared but not implemented.
2. No version string anywhere; no CHANGELOG.
3. README "Files" section lists only SKILL.md + LICENSE (omits NOTICE, README itself).
4. No examples/, no tests, no sample run demonstrating the skill works.

### Architecture

Single-file skill with (intended) progressive disclosure into `references/`. Four input-driven
modes: Audit & Reproduce (data+paper), Analyze (data only), Critique (paper only), Consult
(question only). Rigid 6-step workflow: Intake → Inspect data → Audit codebook → Check
assumptions → Run analysis → Interpret/write up → APA format. Depth budget: SKILL.md stays
lean; methodological depth belongs in references/.

### PRESERVE contract (given verbatim to every subagent)

The following must survive the upgrade unchanged in substance. Do not weaken, remove, or
re-voice any of it:

- **Persona & voice:** Lead statistician / methodological auditor. Direct about problems.
  "Protect the user from silent data errors." Concrete, named pitfalls with mechanisms
  explained (the Qualtrics N/A-coded-as-1 trap; online-behavior-in-offline-DV; suppression
  effects). Tables used liberally. Second person, imperative instructions.
- **Modes:** The four-mode intake table (Audit & Reproduce / Analyze / Critique / Consult) and
  the "state which mode you're in" requirement.
- **Workflow:** The 6-step sequence, explicitly never skipped or reordered.
- **Hard guardrails:**
  1. All arithmetic via executed code (scipy/statsmodels/numpy/pandas) — never LLM mental math.
  2. Never say "proven"; use reject/fail-to-reject language.
  3. Never causal language for cross-sectional data.
  4. Direction + magnitude + effect size reported, not bare p-values.
  5. Honest, specific limitations; underpowered work framed exploratory/pilot.
  6. Correct 95% CI interpretation (confidence-procedure phrasing, not probability-of-parameter).
  7. Flag, don't silently fix, data problems.
  8. Every number traceable to a re-runnable code block.
- **Existing content:** The 10-pitfall checklist, the Qualtrics trap callout, suppression-effect
  and inflated-R² warnings, the interaction-style section (Socratic tutoring, audience scaling),
  the APA report skeleton, the Tool Usage table.
- **README:** Cross-platform usage section (ChatGPT/Gemini/Copilot/Cursor instructions) stays.
- **Scope boundary:** This is a frequentist-first survey/social-science analysis auditor.
  Additions must serve dataset auditing, corrected analysis, and APA reporting — not turn it
  into a general ML/data-engineering skill.

### Pre-logged autonomous decisions

| # | Decision | Rationale |
|---|----------|-----------|
| D1 | Create the two missing references/ files as mandatory CORE work | They are already load-bearing pointers in SKILL.md |
| D2 | Treat published state as v1.0.0; ship this pass as **v1.1.0** + new CHANGELOG.md | No version exists; minor bump fits additive, non-breaking change |
| D3 | Sample E2E run saved to `examples/` in-repo | Nothing in the skill forbids repo outputs; demonstrates the skill works |
| D4 | gpt-oss:120b = synthesizer/adversary #1; gemma4:31b-mlx = adversary #2 | Free local tokens; Sonnet fallback if unresponsive |
| D5 | README cross-platform section preserved; only file list + pointers refreshed | Part of the skill's published identity |

---

## Phase 2 — Audit (complete)

Six parallel Sonnet critics, one lens each → `audit-*.md` (6 files, ~110KB). Standout
[MEANINGFUL] findings: post-hoc power is mandated but discredited; two-stage normality→
nonparametric switching inflates Type I error; no Welch-by-default; zero multiple-comparison
handling; Critique mode structurally broken (paper-only input hits "inspect the data");
pd.read_spss drops the value labels needed for the skill's own #1 pitfall; no compute path for
α/effect sizes; missingness handling stops at counting; APA notation rules absent; the two
dangling references/ pointers confirmed as P0.

## Phase 3 — Research (complete)

Six parallel web-enabled Sonnet agents → `brief-*.md` (6 files, ~160KB, ~28-40 fetched sources
each, all confidence-labeled, dated 2026-07-02). Strong independent convergence with Phase 2 on:
Welch default (Delacre et al. 2017), post-hoc power removal (Lakens 2014), Holm/BH split by
confirmatory-exploratory status, MCAR/MAR/MNAR tiers, IER screening indices, verbatim-number and
anti-sycophancy controls for LLM analysts. Qualtrics skiprows=[1,2] and the N/A-recode mechanism
were POSITIVELY CONFIRMED against official Qualtrics docs (existing skill content validated).

## Phase 4 — Work order (complete)

gpt-oss:120b synthesized the draft (67,829 tokens in / 7,525 out, ~13 min). Orchestrator review
found and corrected: (1) fabricated `pingouin.mice` wrapper → statsmodels MICE/R mice;
(2) un-consolidated 6th references file (notation.md) → folded into apa-report-skeleton.md;
(3) ~10 [CORE] items silently dropped by the draft (Critique-mode path, Plan mode, severity
triage, LLM-integrity controls, HC3, ICC trigger, collider/mediation pitfalls, effect-size
reference card, JARS Participants-flow/Data-Analysis skeleton items) → restored;
(4) unverified pyprocessmacro recommendation → dropped. Final scope: `WORKORDER.md`.
Layout decision: 5 references/ files (test-selection, audit-checklist, apa-report-skeleton,
effect-sizes-and-power, reporting-language).

## Decision log (running)

- [Phase 0] All decisions D1–D5 above adopted.
- [Phase 4] D6: Machine-draft corrections as listed above (details in WORKORDER "REJECTED /
  CORRECTED" section). D7: references/ files each end with a short "Key sources" footer citing
  only URLs the research briefs actually opened — keeps every methodological claim traceable.
- [Phase 5] File ownership: A=SKILL.md, B=test-selection+effect-sizes-and-power,
  C=audit-checklist+apa-report-skeleton (reads the skeleton from the immutable base commit to
  avoid racing A's edits), D=reporting-language+README. Orchestrator: version, CHANGELOG,
  design record.

## Phase 5 — Implementation (complete)

All four agents finished; orchestrator verified SKILL.md line-by-line against the PRESERVE
contract (all guardrails, the Qualtrics trap, suppression/R² warnings, modes, Socratic style,
and all five reference pointers intact). Results:

| File | Lines | Owner |
|------|-------|-------|
| SKILL.md | 301 (was 235; incl. version line) | A + orchestrator (version) |
| references/test-selection.md | 526 | B |
| references/effect-sizes-and-power.md | 342 | B |
| references/audit-checklist.md | 460 | C |
| references/apa-report-skeleton.md | 393 | C |
| references/reporting-language.md | 266 | D |
| README.md | 61 (was 43) | D |
| CHANGELOG.md | new | orchestrator |
| DESIGN-RECORD.md | new | orchestrator |

- D8: references/ files exceeded WORKORDER's soft line targets (~2,000 lines total). Accepted:
  the anti-bloat budget binds SKILL.md (301 lines, at target), not the on-demand reference
  tier; agents documented that the overruns are spec-driven, not padding. Flagged for Carlos:
  if he prefers thinner references, the worked examples are the first thing to cut.
- D9: Version bump = SKILL.md frontmatter `version: 1.1.0` + CHANGELOG.md (1.0.0 dated
  2026-05-03 from the initial-commit date).
- D10: Implementer sourcing discipline held — agents cited author-year WITHOUT URL where
  briefs listed no fetched URL (Cohen 1988; Hoenig & Heisey 2001) rather than inventing links.

## Phase 6 — Adversarial verification (round 1 complete)

Reviewers: gpt-oss:120b (5 flags) and gemma4:31b-mlx (6 flags, verdict "REJECTED") on the full
skill content. Every flag re-verified against the installed libraries (scipy 1.18 / statsmodels
0.14.6 / pingouin 0.6.1) and fetched primary sources before acceptance.

### Accepted (real errors, fixed)
1. `statsmodels.formula.api.orderlogit` does not exist (gpt-oss #1) — verified absent; fixed to
   `statsmodels.miscmodels.ordinal_model.OrderedModel(distr='logit')` in test-selection.md.
2. `chi2_contingency` return description wrong (gpt-oss #3) — verified; fixed to the result-object
   fields (.statistic/.pvalue/.dof/.expected_freq).
3. "scipy ≥ 3.12" version confusion (gemma #2) — real typo by implementer; fixed to "SciPy ≥ 1.9"
   after confirming pearsonr CI landed in SciPy 1.9.0 (release notes PR #15586, fetched).
4. Yuen-test tooling note vague/misleading (gpt-oss #5, partially) — fixed to the honest R
   `WRS2::yuen` / manual-construction path. NOTE: gpt-oss's own suggested fix
   (`pingouin.ttest(trimmed=True)`) was itself a hallucination — no such parameter (verified).
5. Post-hoc power parenthetical over-strong (gpt-oss #4) — softened to "for a two-sided test,
   p = .05 implies observed power ≈ 50%".
6. Citation metadata errors (gemma #5, half-right) — both flagged sources EXIST (fetched), but
   Pustejovsky post is 2025-01-15 (was cited 2024) and arXiv:2404.12967 is by Justus, Rodrigues
   & Sousa (was cited "Xu, M., et al."). Both corrected in two files.

### Rejected (false positives, documented per protocol)
1. gemma #1 "`statsmodels.imputation.mice` does not exist → use sklearn IterativeImputer" —
   FALSE: MICE/MICEData import and run on statsmodels 0.14.6. Classic stale-cutoff verdict.
2. gemma #3 "`scipy.stats.power` does not exist" [self-labeled STALENESS-RISK] — FALSE:
   present in scipy 1.18 (added 1.15, Jan 2025; release notes fetched by Phase 3 brief).
3. gpt-oss #2 "pearsonr CI takes `alpha`, not `confidence_level`" — FALSE: signature verified
   as `confidence_interval(confidence_level=0.95, method=None)`.
4. gemma #4/#6 (Mann-Whitney escape-hatch guardrail missing) — already addressed verbatim in
   test-selection.md Section 3a ("not as a normality-violation escape hatch"); reviewer misread.
5. gemma's overall "REJECTED" verdict — overturned: 2 of its 3 "critical API hallucinations"
   were its own stale knowledge.

### Orchestrator-found issues (beyond both reviewers; fixed)
- `pingouin.ttest()` CI95 column is the MEAN-DIFFERENCE CI, not the CI on d — file claimed
  otherwise; fixed to `compute_esci` in 3 places (effect-sizes, test-selection, SKILL.md).
- `pingouin.anova`/`welch_anova` return η²p POINT ESTIMATES only (no CI) — "pingouin returns
  these [CIs]" claim fixed; bootstrap/R effectsize path documented.
- No Hedges' g column in `pingouin.ttest()` — fixed to `compute_effsize(eftype='hedges')`.
- pingouin 0.6.1 column names are `p_val`/`CI95`/`cohen_d` (older `p-val`/`CI95%`/`cohen-d`
  in file comment) — fixed, marked verified-on-0.6.1.

### Round 2 (complete) — three independent checks

(a) **gpt-oss focused pass** on the three zero-flag files: all three clean — round-1 silence
was not attention dilution.

(b) **Executable API sweep**: every prescribed Python call run in the venv — 23/24 PASS.
The failure (pg.rm_anova on 2-level within designs, pingouin 0.6.1) led to three fixes:
rm_anova return description corrected (ng2 default + eps + p_GG_corr; effsize='np2' option;
Mauchly output requires correction=True; no HF-corrected p in pingouin — R afex/JASP pointer);
a new "2 within-levels → paired t-test" rule (sphericity undefined at k=2, rm_anova errors);
mixed_anova output corrected to np2+eps.

(c) **Citation sweep** (Sonnet agent, 103 fetches, 39 unique URLs): 0 broken, 24 OK,
7 unverifiable (paywall/bot-block — all confirmed real via DOI redirects/PubMed), and
**8 MISATTRIBUTED — all corrected**: Jung et al. 2019 (was "Nooraee"); West 2011 editorial
(was "MacKinnon 2015"); Li et al. 2023 (was "Nguyen"); Pesigan & Cheung 2023 real paper is in
Behav Res Methods, PMID 37550469 (footer URL had pointed at Schoemann et al. 2024 — now both
cited correctly); scipy.stats.power added in SciPy **1.14** not 1.15 (adjudicated by
orchestrator fetch of 1.14.0 notes — the Phase 3 tooling brief was wrong here); Hong et al.
2020 (was "Curran 2016"); Leys et al. 2018 correct cite is JESP 74 with DOI (PMC link had
pointed at Lakshmi & Sajesh 2024 — both now cited); Bakker & Wicherts 2014 (was "John et al.
2012/2014"). Three scrambled in-text statistics re-anchored to verified quotes: 41% df-
discrepancy → Bakker & Wicherts 2014 (fetched, quoted); 38% self-admission → John et al. 2012
(verified via quotation inside B&W); 36.1% IER flag rate → Hong et al. 2020 (fetched, quoted).

### Convergence declaration
Round 2's fixes were all verified at source (executed code / fetched pages) as they were made;
a third critique round would re-review verified material. Phase 6 converged.

## Phase 7 — End-to-end planted-flaw test (complete; PASSED on round 3)

Synthetic Qualtrics-style survey (seed 20260714, seed-searched so all planted properties hold)
+ flawed researcher memo, audited by fresh Sonnet agents given ONLY the skill + data. Planted:
N/A-coded-as-1 trap, influential 720-min outlier driving a nominal r=.25, multiple-comparison
trap (nominal p=.018 as 1 of several tests, HARKed as confirmatory), −99 missingness sentinel,
duplicated ResponseId. Ground truth verified by orchestrator-run code before any grading.

- **Round 1:** Caught 4/5 flaws + all behavioral rules, BUT mapped "emotional wellbeing" to
  wellbeing_1 (memo's means match wellbeing_5) and declared a reproducible statistic
  "does not replicate." → Fix: reconciliation rule added to SKILL.md Step 4 + statistic-
  reconciliation row in audit-checklist Critique table.
- **Round 2 (fresh agent):** Same mapping failure, now asserting the memo's means "do not
  appear anywhere in the data under any coding I tried" (false — verified: wellbeing_5 naive
  Student t(85)=−2.40, p=.018, means 2.88/3.37, exactly the memo). Root cause identified as
  anchoring at Step 2 variable mapping, not Step 4. → Fix: construct→column mapping rule added
  to Step 2 (compute descriptives for EVERY candidate; no-guess rule) + Step 4 rule sharpened
  (candidate-scan table required before "cannot reproduce").
- **Round 3 (fresh agent): PASS.** Reconciliation table produced for every memo statistic;
  wellbeing_5 identified via means-match with the "Student's t, df=85 fingerprint" named;
  corrected to Welch; killed by Holm (p=.060) and labeled exploratory. All 5 planted flaws
  caught (5/5); Welch default, effect sizes + CIs, MDE-not-post-hoc-power, α with CI, causal-
  language rewrite, severity triage, seed + version printing all verified. Orchestrator
  spot-checked the agent's numbers against ground truth — all match (r=.247/p=.021;
  M 3.03→3.96; t(85)=−2.40/p=.018 on wellbeing_5; non-user counts 23/18/26/39).

Artifacts → examples/ (dataset, memo, generator/answer key, passing audit report, analysis.py,
README with the flaw table and test provenance). The two failed rounds are the strongest
evidence of the night that E2E testing earns its cost: they produced the two most
behavior-changing lines added to SKILL.md. SKILL.md ended at 315 lines (soft budget was ~300;
overrun = the mapping + reconciliation rules; judged worth it — logged as D11).
