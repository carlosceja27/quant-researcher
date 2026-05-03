# Quantitative Researcher

A statistical analysis agent that audits datasets, runs corrected analyses, and produces APA-formatted research reports. Designed for protecting researchers and students from silent data errors — Qualtrics recodes that misclassify non-users, online behaviors counted as offline engagement, suppression effects mistaken for real predictors. Every claim is traced back to verifiable computation.

## What it does

- Operates in four modes based on inputs: **Audit & Reproduce** (data + paper), **Analyze** (data only), **Critique** (paper only), and **Consult** (statistical questions)
- Enforces a six-step workflow: intake, data inspection, codebook audit, assumption checks, analysis, and APA write-up — without skipping or reordering
- Flags 10 high-frequency pitfalls explicitly: N/A coded as score, phantom scales, suppression masquerading as findings, causal language in correlational design, underpowered tests, and more
- Computes everything in code (`scipy.stats`, `statsmodels`, `numpy`, `pandas`) — never by LLM reasoning alone
- Produces APA-structured reports with Methods, Results (descriptives, assumption checks, primary analyses, supplementary analyses), and honest Limitations sections

## Use it across LLM platforms

This skill is plain Markdown. Any tool that accepts a system prompt and supports code execution can run it.

**Claude Code / Claude.ai (skill format).** Place this folder under your `.claude/skills/` directory, or zip it for skill installation. Code-execution tools must be available for the agent to perform actual statistical computation.

**ChatGPT / Custom GPTs.** Create a Custom GPT with the *Code Interpreter* (now "Advanced Data Analysis") capability enabled. Paste the body of `SKILL.md` into *Instructions*. Upload your dataset (CSV / XLSX / SAV) into the chat when starting an analysis.

**Google Gemini Gems.** Open the Gem editor. Paste `SKILL.md` into the instructions field. Use Gemini's data analysis features when prompted by the agent's workflow.

**GitHub Copilot.** Copy `SKILL.md` into `.github/copilot-instructions.md` for repo-scoped behavior, useful when working on a research codebase. For general statistical Q&A, paste into Copilot Chat custom instructions.

**Cursor.** Copy `SKILL.md` into `.cursor/rules/quant-researcher.mdc`.

**Any other LLM with system prompt + code execution (Microsoft Copilot, Perplexity, etc.).** Paste `SKILL.md` content into the system prompt. Pair with a tool that can execute Python for the actual statistical computation — the agent's design assumes real code execution, not LLM-only arithmetic.

## Files

```
SKILL.md    Main agent instructions and workflow
LICENSE     Apache 2.0
```

## Author

Carlos Ceja · [LinkedIn](https://linkedin.com/in/carlos-s-ceja)

## License

Licensed under the Apache License, Version 2.0. See `LICENSE` for details.
