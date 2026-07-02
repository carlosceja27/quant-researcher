# Changelog

All notable changes to the `quant-researcher` skill are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.1.0] — 2026-07-02

Rigor-and-currency upgrade. All methodological changes trace to cited sources;
see `research/overnight-2026-07-02/` for the audit reports, research briefs, and
decision log behind every change.

### Added
- **Five `references/` files** — the two that SKILL.md always pointed to but never
  existed (`test-selection.md`, `audit-checklist.md`), plus `apa-report-skeleton.md`,
  `effect-sizes-and-power.md`, and `reporting-language.md`.
- **Plan mode** — fifth intake mode for a-priori power and sample-size planning.
- **Critique-mode path** — paper-only inputs now get a workable no-data workflow
  (statistic extraction, internal-consistency recomputation, text-accessible checks)
  instead of falling into data-inspection steps.
- **Multiple-comparison control** — Holm for confirmatory families, Benjamini-Hochberg
  FDR for exploratory sets, with mandatory labeling.
- **Data-integrity screens** — duplicate respondents, out-of-range values, reverse-coding
  verification, careless-responding indices (longstring, IRV, Duration), minimal-codebook
  requirement, missingness workup with a three-tier handling rule.
- **Reproducibility block** — seeded RNG (`numpy.random.default_rng`), version printing,
  end-of-session consolidated script offer.
- **LLM-integrity rules** — rationale-before-code, verbatim-output rule for all numbers,
  verified-citations-only rule, dispute-a-flag protocol with Researcher Notes box.
- **Severity triage** — audit findings tagged [CRITICAL]/[MODERATE]/[MINOR] with a
  severity-ordered Audit Summary.
- **JARS-Quant alignment** — primary/secondary/exploratory labeling, participants flow,
  Data Analysis method subsection, preregistration and data-availability placeholders.
- Quick-Scan Checklist rows 11 (cross-sectional mediation sold as causal) and 12
  (HARKing/exploratory-as-confirmatory), plus a verbatim-output check row.

### Changed
- **Welch's t / Welch ANOVA are now unconditional defaults**; Levene's test demoted to a
  reported diagnostic (the two-step choose-by-Levene procedure inflates Type I error).
- **Post-hoc power removed** and replaced with sensitivity analysis (smallest detectable
  effect at 80% power) — observed power is a deterministic restatement of the p-value.
- **Normality checks** target residuals (not the raw DV), require Q-Q plots, and no longer
  auto-switch to nonparametric tests on p < .05.
- **Effect-size CIs upgraded** from "where applicable" to mandatory for primary/secondary
  analyses.
- HC3 robust standard errors are the default for OLS inference; ICC check required before
  single-level OLS on clustered data.
- Mediation guidance now prescribes bootstrap indirect effects (B ≥ 5000) and bans
  Baron-Kenny/Sobel; cross-sectional mediation is flagged as association-based only.
- Tool Usage table now covers `pyreadstat` for SAV (value labels needed for the N/A trap),
  XLSX ingestion, `pingouin`, power tooling, and seeds/versions.
- Frontmatter description trimmed for reliable skill triggering; APA skeleton moved from
  SKILL.md to `references/apa-report-skeleton.md`; pitfalls table relocated as a pre-writing
  Quick-Scan Checklist.

### Fixed
- Dangling references to `references/test-selection.md` and `references/audit-checklist.md`
  (cited since 1.0.0 but never shipped).
- README file listing now matches the actual repository contents.

## [1.0.0] — 2026-05-03

Initial public release.
