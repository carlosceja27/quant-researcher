# Design Record — v1.1.0 cross-file consistency

Conventions every file in this release follows; future edits should preserve them.

1. **Progressive disclosure:** SKILL.md holds decisions and 1–2-line rules with pointers;
   references/ files hold mechanisms, tables, templates, and worked examples. SKILL.md
   budget ≤ ~300 lines (shipped at 315 — the overrun is the construct→column mapping rule
   and the reconciliation rule, both added because the E2E test failed without them).
2. **Pointer names are load-bearing:** the five references/ filenames are cited from
   SKILL.md (Steps 0, 3, 4, 5, 6, Interaction Style, Reference Files section). Renaming any
   file requires touching SKILL.md.
3. **Shared vocabulary:** severity tags are exactly `[CRITICAL — changes conclusions]`,
   `[MODERATE — changes numbers, not conclusions]`, `[MINOR — cosmetic]` (defined in
   audit-checklist.md, used in SKILL.md Step 5 and reporting-language.md). Result labels are
   exactly `primary / secondary / exploratory` (JARS). Modes are `Audit & reproduce /
   Analyze / Critique / Consult / Plan`.
4. **Statistical positions taken (do not contradict):** Welch t / Welch ANOVA unconditional
   defaults; no post-hoc/observed power ever (sensitivity analysis instead); no two-stage
   normality→nonparametric switching; HC3 default for OLS inference; Holm for confirmatory
   families, BH-FDR for exploratory; bootstrap B ≥ 5000 for indirect effects; effect-size
   CIs mandatory for primary/secondary; Mann-Whitney described as stochastic-dominance test,
   never "tests medians"; α reported with CI via pingouin, ω honestly deferred to R/JASP/jamovi;
   MI via statsmodels MICE or R mice (no `pingouin.mice` — that function does not exist);
   Little's MCAR test described as R-native and non-probative.
5. **Reproducibility idiom:** `numpy.random.default_rng(seed)` everywhere (never
   `np.random.seed()`); print seed + versions at output top.
6. **Sourcing convention:** every references/ file ends with a "Key sources" footer; URLs
   appear only if a Phase 3 research brief actually fetched them; author-year without URL is
   the fallback for offline classics (Cohen 1988, Hoenig & Heisey 2001). Time-sensitive facts
   (package versions, JASP/jamovi versions) are marked "as of 2026-07".
7. **Voice:** second-person imperative, mechanism-first explanations, tables where they
   compress, no hedging filler. Cross-platform constraint: Markdown only, no shipped scripts
   (all analysis code is generated inline at run time).
7b. **Notation convention:** Latin-letter statistics italicized (*t*, *F*, *p*, *r*, *d*,
   *M*, *SD*, *N*, *n*); Greek symbols (β, η², α, ω) set roman per APA 7 — applied
   consistently across all files.
8. **Versioning:** SKILL.md frontmatter `version:` + CHANGELOG.md are the two version
   surfaces and must move together.
