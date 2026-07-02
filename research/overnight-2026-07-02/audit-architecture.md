# Architecture Audit — quant-researcher
**Auditor lens:** Architecture, bloat, and progressive-disclosure hygiene
**Date:** 2026-07-02
**Reviewer:** Adversarial critic #N (Architecture)

---

## Strengths

**S1. Progressive-disclosure intent is sound.**
The design — lean SKILL.md always in context, depth deferred to `references/` loaded on demand — is the correct pattern for Anthropic skill authoring. SKILL.md correctly calls `references/test-selection.md` in Step 3 and `references/audit-checklist.md` in the Pitfalls section. The skeleton is right; execution is just incomplete.

**S2. Four-mode intake table is efficient information architecture.**
The Inputs→Mode decision matrix (lines 41–47) does what a 200-word paragraph would do in four table rows. Keeps SKILL.md short without sacrificing clarity. [No change needed.]

**S3. Workflow step headers double as progress signals.**
Numbered steps with imperative verbs ("Inspect," "Audit," "Check," "Run") give an executing agent a clear checkpoint to report to the user. The prohibition "Do not skip steps or reorder them" (line 34) is properly placed at the top of the workflow block, not buried inside a step. [No change needed.]

**S4. Hard guardrails are co-located with the steps that need them.**
The "never compute statistics via LLM reasoning" constraint appears both in Step 4 body text and the Tool Usage table — correct redundancy for a safety-critical rule. [No change needed.]

**S5. Cross-platform portability is a genuine architectural insight.**
A plain-Markdown skill that degrades gracefully to a ChatGPT system prompt is a real design choice, not an afterthought. It correctly constrains the solution space: `references/` files must also be platform-agnostic Markdown, and no executable scripts belong in the repo.

---

## Weaknesses

**W1. Dangling pointers render progressive disclosure non-functional.** [MEANINGFUL]
`references/test-selection.md` is cited at Step 3 (line 89) and `references/audit-checklist.md` is cited in the Pitfalls section (line 195). Neither file exists. An agent executing Step 3 will either hallucinate the reference content or silently skip it — both worse than not having the reference at all.

*Fix:* Create both files as part of this upgrade pass (already logged as D1 in RUNLOG). See "Proposed references/ layout" below for scope of each.

**W2. APA report skeleton (lines 149–169) belongs in references/, not SKILL.md.** [MEANINGFUL]
The full 12-section APA outline in the Step 6 code block is reference material — consulted occasionally, never processed at load time. It currently occupies ~20 lines that grow SKILL.md without adding always-needed logic. Moving it to `references/apa-report-skeleton.md` would also allow expanding it (e.g., adding JARS-specific guidance, table/figure formatting rules) without touching the main skill.

*Fix:* Replace lines 149–169 in SKILL.md with a one-line callout: `Read references/apa-report-skeleton.md for the full APA section structure, table formatting rules, and JARS guidance.` Move the skeleton there and expand it.

**W3. Pitfalls checklist overlaps structurally with workflow steps.** [MEANINGFUL]
The 10-item Pitfalls table (lines 178–193) recaps issues that Steps 1–4 already guard against:
- Pitfall 1 (N/A coded as score) = Step 1 "Qualtrics trap" block
- Pitfall 5 (suppression) = Step 4 suppression-effect callout
- Pitfall 8 (influential observations) = Step 3 Cook's D requirement
- Pitfall 9 (missing reliability) = Step 2 single-item note

The checklist is genuinely useful as a final-pass mental sweep, but its current placement after Step 6 buries it. It should become the *first thing an agent reads at Step 0 end*, not a footer section. Also, moving the expanded 20-item version to `references/audit-checklist.md` (per the existing pointer) would let SKILL.md keep a concise 10-item "quick-scan" table and defer the remediation detail — which is the right partition.

*Fix:* Retitle the SKILL.md section "Quick-Scan Checklist (run at Step 4 before finalizing)" and relocate it to sit between Step 4 and Step 5. Expand version lives in `references/audit-checklist.md`.

**W4. Frontmatter description is too long for reliable trigger matching.** [MEANINGFUL]
The `description:` block spans lines 3–13 (approximately 145 words). Anthropic skill-triggering uses this field to match user intent. Very long descriptions increase the chance that a model summarizing the field will lose peripheral triggers. The field lists 15+ trigger scenarios — good coverage, wrong mechanism.

Best practice: keep `description:` to 2–3 tight sentences that name the core use-case and two to three distinctive trigger signals. Move the long trigger list to a `## When to use` section at the top of the SKILL.md body (already partially present as the intake table, so this is a reorganization, not new content).

*Fix:* Shorten `description:` to ~40 words capturing the core identity. Example:

```yaml
description: >
  Statistical analysis agent for auditing datasets, running corrected analyses,
  and producing APA-formatted research reports. Trigger on: uploaded survey data
  (CSV/XLSX/SAV), statistical test requests, p-values, effect sizes, Likert/Qualtrics
  data, or SPSS output. Default to audit-and-reproduce mode when both data and a paper
  are present.
```

This retains all necessary matching signals in under 50 words.

**W5. No `scripts/` directory — and that is correct, but should be explicit.** [NITPICK]
The README's cross-platform portability claim (ChatGPT/Gemini/Copilot/Cursor) implicitly prohibits a `scripts/` dir — Python helper scripts would break on platforms without a local filesystem. The architecture correctly omits scripts/, but there is no comment explaining this, which means a future contributor could add one thinking it's an obvious improvement.

*Fix:* Add one sentence to SKILL.md's "Tool Usage" section or README: "No helper scripts are shipped with this skill; all code is generated inline at run time to preserve cross-platform compatibility."

**W6. README "Files" section is stale on release day.** [NITPICK]
README line 31 lists only `SKILL.md` and `LICENSE`, omitting `NOTICE` and `README.md` itself. After the upgrade adds `references/` files, `CHANGELOG.md`, and `examples/`, it will be further out of date.

*Fix:* Expand the Files section when adding the references/ layout. A directory tree (`tree -L 2`) is cleaner than a flat list for a multi-directory repo.

**W7. No version string in SKILL.md frontmatter.** [NITPICK]
The frontmatter has `name:` and `description:` but no `version:`. Once the repo starts tracking CHANGELOG.md, SKILL.md and CHANGELOG.md can become inconsistent.

*Fix:* Add `version: "1.1.0"` to frontmatter when the upgrade ships. Requires one-line update on future bumps.

---

## Gaps

**G1. `references/audit-checklist.md` — promised, missing, load-bearing.** [MEANINGFUL]
The Pitfalls section footer says this file contains "the expanded version with remediation steps." That promise is what makes the SKILL.md 10-item table useful — users expect depth is available on demand. Without the file, the promise is a lie and the pointer trains agents to fail silently.

**G2. `references/test-selection.md` — promised, missing, load-bearing.** [MEANINGFUL]
Step 3 opens with "Read `references/test-selection.md` for the decision tree" — meaning the agent is *supposed to* read it before deciding which tests to run. Currently the agent falls through to its training-data knowledge of test selection, which is inconsistent and unprincipled. This file carries the most methodological weight of anything in the references/ plan.

**G3. No examples/ directory.** [NITPICK]
A single annotated run (synthetic data + output) would make it faster for new users to verify the skill is working in their environment, especially on non-Claude platforms. RUNLOG.md notes D3 (save E2E run to `examples/`), so this gap is already acknowledged; noting it here for completeness.

**G4. SKILL.md length budget.** [NITPICK]
At ~235 lines, SKILL.md is at a reasonable length for a skill this complex, but W2 (APA skeleton ~20 lines) and parts of W3 (pitfalls overlap) could recover ~35–40 lines. A post-upgrade SKILL.md should land in the 190–200 line range, leaving comfortable headroom for future additions (e.g., Bayesian mode, multilevel modeling) without growing unwieldy.

---

## Proposed `references/` Layout

Five files, consolidated. Each is Markdown, platform-agnostic, no executable code.

| File | Charter | Key contents |
|------|---------|--------------|
| `references/test-selection.md` | Decision tree for selecting the statistically correct test given data level, design, and sample characteristics | Flowchart (text-based), table of test → assumptions → when-to-use, parametric vs nonparametric branch, notes on ordinal/Likert treatment |
| `references/audit-checklist.md` | Expanded 20-item audit checklist with remediation steps; read before finalizing any Audit & Reproduce run | All 10 SKILL.md pitfalls + 10 additional (heteroscedasticity, attrition, floor/ceiling effects, etc.), each with: what to check, why it matters, remediation action |
| `references/apa-report-skeleton.md` | Full APA section scaffold with JARS guidance, table/figure formatting rules, and wording templates | 12-section outline, numbered-table format rules, APA-7 statistics reporting (italics, decimal places, p-value formatting), JARS checklist items |
| `references/effect-sizes.md` | Reference card for effect size computation, benchmarks, and reporting conventions across test families | Cohen's d, η², ω², R², Cramér's V, odds ratio — formula, benchmark (small/medium/large), R and Python calls, notes on partial vs total η² |
| `references/reporting-language.md` | Approved and prohibited language patterns for APA write-ups; hard guardrails expressed as find-and-replace pairs | Causal language ban (drives/causes/produces → is associated with), proven/supported/confirmed → reject-null language, CI phrasing template, hedging vocabulary for underpowered results |

### What does NOT need its own file

- **Qualtrics-trap detail** — already written well in SKILL.md Step 1; too tightly coupled to workflow to externalize.
- **Suppression-effect warning** — same; belongs in Step 4 body, not a reference card.
- **Interaction-style section** — always-relevant, should stay in SKILL.md.
- **Tool Usage table** — always-relevant (it's a quick-reference safety check), stays in SKILL.md.
- **A sixth "statistics-theory" file** — scope creep; this skill is an auditor and reporter, not a textbook.

---

## Summary of Findings by Priority

| Priority | Item | One-line fix |
|----------|------|--------------|
| P0 | G1+G2: Two dangling references/ pointers | Create `references/test-selection.md` and `references/audit-checklist.md` |
| P1 | W2: APA skeleton bloating SKILL.md | Move lines 149–169 to `references/apa-report-skeleton.md`; replace with one-line callout |
| P1 | W3: Pitfalls/workflow duplication | Retitle + relocate checklist to after Step 4; detail stays in references/audit-checklist.md |
| P2 | W4: Overly long frontmatter description | Trim to ~40 words; move peripheral triggers to inline body text |
| P3 | W5: Missing rationale for no scripts/ | Add one sentence to Tool Usage or README |
| P3 | W6: Stale README Files section | Update to directory tree after upgrade |
| P3 | W7: No version in frontmatter | Add `version: "1.1.0"` when upgrade ships |
