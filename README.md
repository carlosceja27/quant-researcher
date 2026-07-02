# Quantitative Researcher

A statistical analysis agent that audits datasets, runs corrected analyses, and produces APA-formatted research reports. Designed for protecting researchers and students from silent data errors — Qualtrics recodes that misclassify non-users, online behaviors counted as offline engagement, suppression effects mistaken for real predictors. Every claim is traced back to verifiable computation.

## What it does

- Operates in five modes based on inputs: **Audit & Reproduce** (data + paper), **Analyze** (data only), **Critique** (paper only), **Consult** (statistical questions), and **Plan** (a-priori power and sample-size planning)
- Enforces a six-step workflow: intake, data inspection, codebook audit, assumption checks, analysis, and APA write-up — without skipping or reordering
- Flags 10 high-frequency pitfalls explicitly: N/A coded as score, phantom scales, suppression masquerading as findings, causal language in correlational design, underpowered tests, and more
- Computes everything in code (`scipy.stats`, `statsmodels`, `numpy`, `pandas`) — never by LLM reasoning alone
- Produces APA-structured reports with Methods, Results (descriptives, assumption checks, primary analyses, supplementary analyses), and honest Limitations sections

## Use it across LLM platforms

This skill is plain Markdown. Any tool that accepts a system prompt and supports code execution can run it.

**Claude Code / Claude.ai (skill format).** Place this folder under your `.claude/skills/` directory, or zip it for skill installation. Code-execution tools must be available for the agent to perform actual statistical computation.

**ChatGPT / Custom GPTs.** Create a Custom GPT with the *Code Interpreter* (now "Advanced Data Analysis") capability enabled. Paste the body of `SKILL.md` into *Instructions*. Upload your dataset (CSV / XLSX / SAV) into the chat when starting an analysis. On platforms without a filesystem, upload or paste the `references/` files alongside `SKILL.md` so the agent has access to the decision trees and phrasing guides.

**Google Gemini Gems.** Open the Gem editor. Paste `SKILL.md` into the instructions field. Use Gemini's data analysis features when prompted by the agent's workflow.

**GitHub Copilot.** Copy `SKILL.md` into `.github/copilot-instructions.md` for repo-scoped behavior, useful when working on a research codebase. For general statistical Q&A, paste into Copilot Chat custom instructions.

**Cursor.** Copy `SKILL.md` into `.cursor/rules/quant-researcher.mdc`.

**Any other LLM with system prompt + code execution (Microsoft Copilot, Perplexity, etc.).** Paste `SKILL.md` content into the system prompt. Pair with a tool that can execute Python for the actual statistical computation — the agent's design assumes real code execution, not LLM-only arithmetic.

## What's new in 1.1.0

- **Corrected assumption checks:** Welch's t-test as the unconditional default; Shapiro-Wilk paired with visual diagnostics (not used as a binary gate); sensitivity analysis replaces discredited post-hoc power; Holm correction for confirmatory tests, Benjamini-Hochberg for exploratory sets; HC3 robust standard errors for OLS inference.
- **Five new reference files** in `references/`: test-selection decision tree, audit checklist with remediation, APA/JARS report skeleton, effect-sizes and power reference card, and a reporting-language guide.
- **Expanded data-integrity screening:** duplicate-respondent checks, out-of-range detection, careless-responding screens (longstring, intra-individual variability, response time), and a three-tier missing-data protocol (listwise / statsmodels MICE / major limitation flag).
- **JARS-aligned reporting with severity triage:** every analysis labeled primary/secondary/exploratory; audit findings tagged [CRITICAL] / [MODERATE] / [MINOR] with a severity-ordered Audit Summary.
- **LLM-integrity rules:** every number in prose must be copied verbatim from code output; every citation must be verified via web search before inclusion — never from memory.

## Files

All analysis code is generated inline at run time, keeping the skill portable to platforms without a filesystem.

```
SKILL.md                            Main agent instructions and workflow
references/
  test-selection.md                 Statistical test decision tree and assumption triage
  audit-checklist.md                Expanded ~20-item audit checklist with remediation
  apa-report-skeleton.md            APA 7 / JARS-Quant report scaffold and notation rules
  effect-sizes-and-power.md         Effect-size reference card and power analysis guide
  reporting-language.md             Approved/prohibited phrasing, CI rules, severity tags
CHANGELOG.md                        Version history (Keep-a-Changelog format)
examples/                           Sample end-to-end analysis run artifacts
LICENSE                             Apache 2.0
NOTICE                              Author preferences regarding AI training use
```

## Author

Carlos Ceja · [LinkedIn](https://linkedin.com/in/carlos-s-ceja)

## License

Licensed under the Apache License, Version 2.0. See `LICENSE` for details.
