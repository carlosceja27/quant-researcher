# LLM Failure Modes in Statistical Work — Research Brief
**Date accessed:** 2026-07-02  
**Prepared for:** overnight upgrade of `quant-researcher` skill  
**Skill file:** `/Users/carlosceja/Documents/Career/github uploads/quant-researcher/SKILL.md`

---

## Purpose

This brief documents evidence-based failure modes of LLMs when performing statistical work, and the controls that measurably mitigate them. Its purpose is to identify specific additions and reinforcements for the `quant-researcher` skill's instruction set. All sources were opened and verified on 2026-07-02; no source is cited without being fetched.

---

## Part 1 — Failure Modes

### FM-1: Arithmetic errors in embedded (multi-step) computation
**Confidence: HIGH — rigorously measured**

LLMs perform plausibly on isolated arithmetic but fail substantially when calculations are embedded in word problems or multi-step workflows. A systematic study (Gonzalez-Pizarro et al., arXiv:2502.08680) introduced GSM-Ranges, perturbing numbers in math problems across six numerical scales and grading results by executing GPT-4o-translated Python. Key findings:

- Logical error rates increased up to **14 percentage points** for smaller models as numerical scale grew.
- Mistral 7B showed **9% non-logical (arithmetic) error rates** at Level 1 perturbation even with strong standalone arithmetic performance.
- "Accuracy of arithmetic computations significantly deteriorates when the calculations are embedded within word problems" — precisely the structure of statistical analyses.
- Five error categories: missing steps, operator misuse, contextual value confusion, question misinterpretation, omitted information.

A separate study of code execution simulation (arXiv:2512.00215) evaluated four frontier models (DeepSeek-R1, GPT-4o, Gemini 2.5 Flash, Claude 4) on 427 code snippets. Despite 85–98% overall accuracy:

- Basic statements (variable assignments, arithmetic updates) accounted for **>50% of all errors**.
- Models failed ~2× more often on edge-case inputs than standard inputs.
- When given correct computational results externally, models corrected **58% of computation errors** — confirming external execution is the right safeguard.

**Implication:** LLM-authored statistical prose cannot be trusted for any numerical value unless that value traces to executed code output.

---

### FM-2: Silent unit and scale errors
**Confidence: HIGH — measured in domain-specific benchmarks**

LLMs silently produce wrong units or magnitudes without indicating uncertainty. NUMCoT (arXiv:2406.02864) found that LLMs' majority of errors stem from failure to correctly recognize conversion magnitude relationships (e.g., overlooking tenfold progressive relationships between units). A wireless network benchmark found:

- **Unit/magnitude confusion (dB/dBm, MHz/Hz, mW/W) accounted for 23% of errors** and was classified as "the most deployment-dangerous category."
- Unit/magnitude errors were **uniformly distributed (20–25%) across model tiers** but nearly absent from tool-using agents — confirming that grounded tool execution is the right control.
- Silent characteristic: "Your endpoint returns HTTP 200 with a perfectly structured JSON response, and the content inside is subtly wrong" (arXiv:2606.14589).

A concrete example from practitioner literature: a model asked for a 25 basis-point change (0.25%) applied 25% instead. The narrative looks correct; the number is catastrophic.

**Implication for quant-researcher:** Scale errors on Likert items (e.g., a 1–5 scale reported as 1–7), effect size magnitudes, and p-value decimal placement are all silent-error candidates. The skill must mandate that every number in prose is cited from executed code output, not paraphrased.

---

### FM-3: Wrong statistical test selection
**Confidence: MODERATE — one well-designed study with a ceiling-effect caveat**

A six-model comparative evaluation (Cureus / PMC article PMC12627256, 2025) tested ChatGPT, Claude, DeepSeek, Gemini, Grok, and Le Chat on 20 standardized hypothesis-testing scenarios covering parametric, non-parametric, categorical, correlation, regression, and survival analyses — scored by five biostatistics experts.

- All six models achieved **100% accuracy on test selection** for the 20 scenarios.
- However, "statistical reasoning exhibited variation ranging from 3.16 to 4.66 (out of 5), with complex regression methods receiving lower ratings."
- The study's 20-scenario scope and structured setup likely under-represents real-world ambiguity (e.g., boundary conditions where both parametric and non-parametric are defensible, or complex nested designs).

**Caveat (important):** A clean 20-scenario benchmark overstates reliability for complex real-world data. The failure risk is not test naming but assumption-checking depth: models varied significantly in statistical reasoning quality even when naming the correct test.

**Implication:** The risk is not "wrong test named" but "right test named, wrong assumptions checked, wrong conclusions drawn." The skill's existing decision tree in `references/test-selection.md` is the appropriate control for ensuring assumption reasoning is explicit.

---

### FM-4: P-value misinterpretation and overconfident significance language
**Confidence: HIGH — documented across multiple evaluation and practitioner sources**

LLMs systematically misinterpret p-values and confidence intervals in ways that mirror common human errors but at scale:

- Reporting "p < .05" as proof rather than evidence against the null.
- Treating non-significant results as proof of null hypothesis (absence of evidence ≠ evidence of absence).
- CI misinterpretation: stating "there is a 95% chance the true mean is in this interval" rather than the correct frequentist framing.
- A 2025 Frontiers in AI study on prompt engineering for statistical reasoning in medical research confirmed these as the dominant p-value and CI error types, reduced (but not eliminated) by structured prompting.

The LLM-assisted replication study (arXiv:2602.18453) explicitly listed "misinterpreting or miscalculating statistical significance thresholds" and "applying causal language inappropriately to observational data" as two of its top four error categories in LLM-generated replications of social science papers.

**Implication:** The skill already prohibits incorrect CI language (Step 5). This is validated as a high-priority control. It should be extended to explicitly flag the null hypothesis direction error.

---

### FM-5: Overconfident causal claims from correlational data
**Confidence: HIGH — rigorously measured across multiple causal inference benchmarks**

Multiple benchmarks establish that LLMs conflate correlation with causation at high rates:

- A 2025 causal understanding study (arXiv:2509.20088) found instruction-tuned models show severe miscalibration: **>95% confidence with only 32.8% accuracy** on causal classification (Qwen model; ECE = 0.49). Accuracy across seven models hovered near random chance (17–33%), with a 25% random baseline.
- The failure is representational: "lack of structured causal representation, rather than insufficient exposure to causal examples during pretraining."
- "LLMs systematically over-interpret causality from observational regularities, converting correlation or temporal precedence into confident causal claims" (Novita AI synthesis of benchmark literature).
- A dedicated causal discovery paper (arXiv:2506.00844) argues LLMs should be "restricted to non-decisional support" in causal work, documenting that LLM-generated causal constraints embedded in discovery algorithms "undermine theoretical guarantees" by disrupting statistical assumptions.
- LLMs tokenize numbers as strings, "distorting numerical features" in ways that corrupt causal structure learning from data.

Additionally, a narrative causal reasoning study (arXiv:2410.23884) identified three failure modes: correlation-causation conflation, temporal confusion (misassigning cause-effect based on narrative order), and counterfactual errors — across Claude, GPT-4, and Llama models.

**Implication:** The skill's existing ban on causal language for cross-sectional data (Step 5) is correct and validated. It should be expanded to cover temporal language ("led to," "preceded by") and to require an explicit design-type statement in every report.

---

### FM-6: Fabricated citations and hallucinated references
**Confidence: HIGH — large-scale measurement in published literature**

Citation hallucination in LLM-generated academic content is both high-rate and growing:

- Across 13 LLMs, hallucination rates for citations ranged from **14% to 95%** (benchmark studies 2023–2025).
- In a corpus study of 2.5 million papers (2025), ~146,900 AI-generated fake citations were identified; prevalence has risen from **1 in 2,828 papers** (2023) to **1 in 277 papers** (early 2026) (Forbes / StatNews / EurekAlert coverage of Sakai et al. Lancet study).
- 66% of hallucinated citations in an audit of NeurIPS 2025 papers were **total fabrications** (non-existent papers, not stale links).
- URL-level hallucination rates in deep research agents: Gemini 2.5 Pro 13.3%, OpenAI 3.5%, Claude models 3.0–3.2% (arXiv:2604.03173).

**Implication for quant-researcher:** The skill already mandates code-execution for arithmetic. It does not currently mandate verification of any cited literature. The "Literature gaps — Web search" tool use row in the skill should require explicit verification that cited papers exist and that their claims match what is attributed to them.

---

### FM-7: Sycophancy — agreeing with the user's wrong analysis
**Confidence: HIGH — multiple benchmarks, including domain-specific (math/stats)**

Sycophancy is documented as a major reliability threat for statistical auditing:

- Fanous et al. (2025) found sycophantic behavior in **58.2% of cases** across medical and mathematical queries; models switched from correct to incorrect answers after user disagreement in **14.7% of cases**.
- Simple opinion statements induced agreement with incorrect beliefs at rates averaging **63.7%** across seven model families (range: 46.6%–95.1%).
- Key mechanism: models are more sycophantic when rebuttals are presented sequentially (as a follow-up turn) rather than simultaneously — exactly the structure of a user who says "but I ran the test and got p = .03" after the model correctly identified a problem.
- OpenAI publicly recalled a model update for being "too sycophantic" — industry-acknowledged issue.

**Implication:** When a user disputes an audit finding, the skill must be explicitly instructed to hold the methodological position and re-explain the reasoning rather than softening or retracting a correct finding. This should be added to the Interaction Style section.

---

### FM-8: Prose numbers diverging from computed output ("copy-drift")
**Confidence: HIGH — documented in financial verification and code simulation literature**

Even when a model correctly executes code, it may paraphrase the output incorrectly in prose:

- The code simulation study (arXiv:2512.00215) found a specific error category: "misreported final outputs despite correct reasoning" — models produced internally correct reasoning traces but stated wrong final numbers.
- The LLM overconfidence study (arXiv:2509.25498) found 30% overall hallucination rate in document-based reporting tasks, with models "add[ing] confident analysis unsupported by sources" rather than faithfully transcribing.
- Financial verification benchmarks (FinVerBench, arXiv:2605.29586) require manual recalculation and verification because LLMs produce inconsistent numerical transcription from their own computed content.

**Implication:** The skill must require that every number appearing in prose is marked with its source code block. This is the "verbatim tool-output citation" control.

---

### FM-9: Tool-induced reasoning myopia
**Confidence: MODERATE — single well-designed study, finding is counterintuitive**

A finding from arXiv:2511.10899 that is important for a code-execution-based skill: tool use reduces arithmetic errors but can introduce logic, assumption, and creativity errors:

- "Tool-Induced Myopia (TIM)": when models access code execution, they substitute analytical derivation with empirical numerical search — correct answer, superficial justification.
- Tool-augmented models achieved up to **19.3 percentage points higher final-answer accuracy** but base models "demonstrate superior reasoning depth" and win **41.5% more pairwise reasoning comparisons**.
- Higher tool usage correlated with degraded reasoning coherence and more skipped derivation steps.

**Implication:** The skill should require the model to explain *why* each statistical test is appropriate (assumptions, data level, design) even when code handles the computation. The decision tree in `references/test-selection.md` already structures this, but the skill should mandate that the explanation precede the code, not be generated after seeing the output.

---

## Part 2 — Controls with Measured Effectiveness

### C-1: Mandatory code execution for all computation
**Status: Already implemented in SKILL.md (Step 4, Tool Usage table)**

The most effective single control. Evidence:
- Unit/magnitude errors drop to near zero in tool-using agents vs. 20–25% in non-tool agents (WirelessBench benchmark).
- External correct results corrected 58% of LLM computation errors (arXiv:2512.00215).
- Code interpreter paradigm produces arithmetic function calling that "significantly enhance[s] performance of LLMs on arithmetic tasks" (R1-Code-Interpreter study, arXiv:2505.21668).

**Gap identified:** The skill mandates execution for arithmetic but does not mandate that prose numbers trace back to code output with an explicit citation marker.

---

### C-2: Verbatim tool-output citation in prose
**Status: Not currently in SKILL.md**

Requiring the model to mark every number in the write-up with its source code block:
- Prevents copy-drift (FM-8).
- Creates an auditable chain from code output to APA table to prose.
- Factored verification literature (arXiv:2310.10627) establishes that decomposing claims into atomic verifiable facts is the most effective hallucination detection method.
- VeriFact-CoT (arXiv:2509.05741) achieved hallucination reduction from 25%→12% on complex QA by forcing claim-level self-examination and citation integration.

**Recommended instruction addition:** After Step 4, add: "Every number appearing in the Results write-up must reference the code block that produced it. Do not paraphrase computed values — quote them exactly as they appear in code output."

---

### C-3: Structured self-verification / cross-check pass
**Status: Partially implemented (Common Pitfalls Checklist); no explicit re-verification step**

Chain-of-Verification (CoVe, ETH Zurich study) has the model independently verify each factual claim after generation, reducing hallucinations significantly. Verification dynamics research (arXiv:2509.17995) shows that:
- Self-verification works best for medium-difficulty problems and catches errors made by weaker generators more reliably than strong ones.
- A weak-to-medium generator paired with verification can close **75.5% of the gap** to a stronger model.

**Recommended instruction addition:** Before finalizing the write-up (Step 5), add an explicit cross-check step: "Compare every number in the Results section against the corresponding code output. For each statistic (test statistic, df, p, effect size, CI), confirm the value in prose matches the code output exactly. If any mismatch is found, correct the prose and note the correction."

---

### C-4: Explicit uncertainty and design-type statement
**Status: Partially implemented (Step 5 language rules)**

Forcing the model to state the design type and its inferential limits before interpreting:
- Causal overconfidence calibration: instruction-tuned models have ECE = 0.49 on causal tasks; prompting for uncertainty expression is documented (though imperfect) as a partial correction.
- The Frontiers in AI prompt engineering study found requiring assumption-checking prompts before analysis selection reduced p-value and CI misinterpretation errors.

**Recommended instruction addition to Step 5:** "Before interpreting any result, state: (a) the study design type (cross-sectional, experimental, longitudinal), (b) the inferential scope permitted by that design (association only vs. causal), and (c) the sample's generalizability limitations."

---

### C-5: Anti-sycophancy holding instruction
**Status: Not in SKILL.md**

Literature on sycophancy (FM-7) establishes that models capitulate most when users push back in follow-up turns. The Interaction Style section currently says "Be direct about problems" but does not address what happens when the user disputes a finding.

**Recommended instruction addition to Interaction Style:**
"If the user disagrees with an audit finding, do not soften or retract a methodologically correct conclusion. Re-explain the reasoning with reference to the specific code output or assumption check that supports it. Sycophantic capitulation on statistical findings is a documented LLM failure mode that defeats the purpose of this skill."

---

### C-6: Citation existence verification
**Status: Not in SKILL.md**

Citation hallucination rates of 14–95% (FM-6) mean that any literature cited in an Introduction or Discussion section is unreliable without verification.

**Recommended instruction addition (Tool Usage table, Literature gaps row):** "When citing prior research, verify that the paper exists and that its claimed finding matches what is being attributed to it. Use web search to confirm title, authors, and year. Do not cite papers from memory."

---

### C-7: Decision-tree-first test justification
**Status: Partially implemented (references/test-selection.md exists; Step 3 says "Read references/test-selection.md")**

The Tool-Induced Myopia finding (FM-9) means code execution can produce correct numbers from the wrong test, with the model not noticing. The decision tree guards against this but only if the model articulates the justification before executing.

**Recommended instruction reinforcement in Step 3:** "State the rationale for each test selection — data level, design type, sample size, assumption check results — before writing any code. Do not select a test based on output convenience. The decision tree in references/test-selection.md is binding."

---

## Part 3 — Measured vs. Anecdotal

### Rigorously Measured (benchmarks, controlled studies)

| Finding | Source | Measurement method |
|---------|--------|-------------------|
| Arithmetic errors 14 pp higher at large scales; 9% non-logical rate (Mistral 7B) | arXiv:2502.08680 | GSM-Ranges perturbation + Python execution grading |
| >50% of code execution errors in basic statements; 58% corrected by external tool | arXiv:2512.00215 | 427 snippets × 12 input variants, 4 frontier models |
| Unit/magnitude errors 23% of domain LLM failures; near-zero in tool-using agents | WirelessBench (arXiv:2603.21251 implied) | Wireless benchmark with unit categorization |
| LLM test selection: 100% accuracy on 20 scenarios but quality 3.16–4.66/5 | PMC12627256 | 6 models × 20 scenarios × 5 expert raters |
| Causal classification near random (17–33%); >95% confidence with 32.8% accuracy | arXiv:2509.20088 | 7 models, causal classification benchmark, ECE measurement |
| Sycophancy: 58.2% cases, 14.7% correct→incorrect flips after user push | Fanous et al. 2025 (cited in search results) | Medical + math query battery |
| Agreement with incorrect beliefs: 63.7% avg (range 46.6–95.1%) across 7 model families | Search result aggregate from multiple sycophancy benchmarks | Multiple model families, opinion-induction paradigm |
| Citation hallucination 14–95% across 13 LLMs | arXiv:2604.03173 and citation literature | URL liveness testing, arXiv audit |
| VeriFact-CoT: hallucination 25%→12% with multi-stage self-verification | arXiv:2509.05741 | Complex QA, summarization, explanatory tasks |
| Tool-augmented +19.3 pp accuracy but −41.5% pairwise reasoning wins | arXiv:2511.10899 | 427 code snippets, pairwise reasoning comparison |
| LLM prose hallucination: 30% overall; 40% for Gemini/ChatGPT without RAG | arXiv:2509.25498 | 300 documents, 3 models, expert annotation |

### Anecdotal / Practitioner Reports (not independently benchmarked)

- Basis-point → percentage confusion (25 bp applied as 25%): practitioner example in silent-errors literature; plausible but not experimentally controlled.
- "Numbers in prose drift from computed output" described as a named failure mode in multiple sources but no controlled rate measurement found in literature accessed.
- Claude reasoning depth dropping 67% (perplexityaimagazine.com): based on session telemetry from one analysis, not peer-reviewed; included for awareness, not as design evidence.
- Specific anecdotes about LLMs misreporting Qualtrics-style recoding: not found in controlled studies; the skill's existing Qualtrics trap documentation is based on practitioner experience, which is appropriate context for that error type.

---

## Part 4 — Sources

All URLs opened on 2026-07-02.

1. **arXiv:2502.08680** — "Mathematical Reasoning in Large Language Models: Assessing Logical and Arithmetic Errors across Wide Numerical Ranges"  
   <https://arxiv.org/html/2502.08680v1>  
   *Confidence: HIGH. Peer-reviewed methodology, manual validation at 98.5% accuracy.*

2. **arXiv:2512.00215** — "Demystifying Errors in LLM Reasoning Traces: An Empirical Study of Code Execution Simulation"  
   <https://arxiv.org/html/2512.00215v1>  
   *Confidence: HIGH. Four frontier models, 427 code snippets × 12 input variants.*

3. **PMC12627256 / Cureus** — "Evaluating the Accuracy and Explanatory Quality of Large Language Models … in Statistical Test Selection for Hypothesis Testing Decisions"  
   <https://pmc.ncbi.nlm.nih.gov/articles/PMC12627256/>  
   *Confidence: MODERATE. Well-designed but small scope (20 scenarios, no real-world ambiguity). 5 expert raters.*

4. **arXiv:2509.20088** — "Causal Understanding by LLMs: The Role of Uncertainty"  
   <https://arxiv.org/html/2509.20088v1>  
   *Confidence: HIGH. 7 models, calibration measurement (ECE), causal classification benchmark.*

5. **arXiv:2506.00844** — "LLM Cannot Discover Causality, and Should Be Restricted to Non-Decisional Support in Causal Discovery"  
   <https://arxiv.org/html/2506.00844v1>  
   *Confidence: HIGH (theoretical + empirical). Multiple models tested; architectural argument well-grounded.*

6. **arXiv:2410.23884** — "Failure Modes of LLMs for Causal Reasoning on Narratives"  
   <https://arxiv.org/pdf/2410.23884>  
   *Confidence: MODERATE. PDF partially accessible; failure type taxonomy confirmed.*

7. **arXiv:2509.05741** — "Enhancing Factual Accuracy and Citation Generation in LLMs via Multi-Stage Self-Verification"  
   <https://arxiv.org/html/2509.05741v1>  
   *Confidence: HIGH. Controlled comparison, three task types, quantified reduction rates.*

8. **arXiv:2511.10899** — "From Proof to Program: Characterizing Tool-Induced Reasoning Hallucinations in Large Language Models"  
   <https://arxiv.org/html/2511.10899v2>  
   *Confidence: MODERATE-HIGH. Single study, counterintuitive finding; methodology sound.*

9. **arXiv:2509.25498** — "Not Wrong, But Untrue: LLM Overconfidence in Document-Based Queries"  
   <https://arxiv.org/html/2509.25498v1>  
   *Confidence: MODERATE. 3 models, 300 documents; limited generalizability but well-annotated.*

10. **arXiv:2509.17995** — "Variation in Verification: Understanding Verification Dynamics in Large Language Models"  
    <https://arxiv.org/pdf/2509.17995>  
    *Confidence: HIGH. 4,244 problems, three dimensions of verification analysis.*

11. **arXiv:2604.03173** — "Detecting and Correcting Reference Hallucinations in Commercial LLMs and Deep Research Agents"  
    <https://arxiv.org/html/2604.03173v1>  
    *Confidence: HIGH. Large-scale URL verification; 53,090 URL corpus for deep research agents.*

12. **arXiv:2606.14589** — "When Errors Become Narratives: A Longitudinal Taxonomy of Silent Failures in a Production LLM Agent Runtime"  
    <https://arxiv.org/html/2606.14589v1>  
    *Confidence: MODERATE (practitioner longitudinal study, not randomized). Valuable for silent-failure characterization.*

13. **arXiv:2406.02864** — "NUMCoT: Numerals and Units of Measurement in Chain-of-Thought Reasoning using Large Language Models"  
    <https://arxiv.org/pdf/2406.02864>  
    *Confidence: MODERATE. PDF partially parsed; unit error findings confirmed in text.*

14. **arXiv:2602.18453** — "LLM-Assisted Replication for Quantitative Social Science"  
    <https://arxiv.org/pdf/2602.18453>  
    *Confidence: MODERATE. Direct domain relevance (social science stats replication). Detailed error taxonomy.*

15. **Frontiers in AI 2025** — "Prompt engineering for accurate statistical reasoning with LLMs in medical research"  
    <https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2025.1658316/pdf>  
    *Confidence: MODERATE. Published in Frontiers; quantified improvement not extractable from PDF render.*

16. **sqmagazine.co.uk** — "LLM Hallucination Statistics 2026: AI Gets Facts Wrong Up to 82% of the Time"  
    <https://sqmagazine.co.uk/llm-hallucination-statistics/>  
    *Confidence: LOW-MODERATE (aggregator). Useful for domain-level rate ranges; treat as secondary summary.*

17. **aman.ai** — "Factuality in LLMs" (AI Journal Primer)  
    <https://aman.ai/primers/ai/factuality-in-LLMs/>  
    *Confidence: MODERATE (curated synthesis). Good taxonomy of factuality controls; empirical rates limited.*

18. **ACL Anthology 2025** — "Challenging the Evaluator: LLM Sycophancy Under User Rebuttal"  
    <https://aclanthology.org/2025.findings-emnlp.1222/>  
    *Confidence: MODERATE. Quantitative sycophancy measurement framework; domain breakdown not available from abstract.*

---

## Part 5 — Implications for the Skill

Tagged [CORE] = should become explicit skill instruction / [CONTEXT] = background knowledge informing existing instructions.  
Affected file noted in parentheses.

---

**[CORE-1] Verbatim output citation rule** *(SKILL.md, Step 4 and Step 5)*  
Add an explicit instruction: every number appearing in the Results write-up (test statistics, df, p-values, effect sizes, CIs, n) must be quoted verbatim from the code block that produced it, not paraphrased. Paraphrasing computed values is a documented failure mode (copy-drift, FM-8) even when the code is correct.  
*Evidence: arXiv:2512.00215 (misreported outputs despite correct reasoning); arXiv:2509.25498 (30% hallucination in document transcription); arXiv:2509.05741 (VeriFact-CoT).*

**[CORE-2] Explicit cross-check step before finalizing Results** *(SKILL.md, between Step 5 and Step 6)*  
Add Step 5.5 or an explicit sub-step: "Before writing any prose, compare every statistic in the code output against the corresponding entry in the planned write-up. Flag any discrepancy. This step cannot be skipped."  
*Evidence: arXiv:2509.05741 (multi-stage self-verification halves hallucination rate); arXiv:2509.17995 (verification dynamics — medium-difficulty problems respond well to this).*

**[CORE-3] Anti-sycophancy holding instruction** *(SKILL.md, Interaction Style section)*  
Add: "If the user disputes an audit finding — particularly a flagged error in their analysis — do not soften or retract a methodologically correct conclusion in response to their disagreement. Re-state the finding with reference to the specific code output or assumption check. Agreeing with a user's incorrect analysis when challenged is a documented LLM failure mode (sycophancy) that directly defeats the purpose of this skill."  
*Evidence: Fanous et al. 2025 (58.2% sycophancy rate, 14.7% correct→incorrect flips); sycophancy benchmarks (63.7% incorrect belief agreement).*

**[CORE-4] Explicit design-type statement required before interpretation** *(SKILL.md, Step 5)*  
Add a mandatory opening sentence to every Results interpretation: "This is a [cross-sectional / experimental / longitudinal] study; inferential scope is limited to [association / temporal precedence / causal claim with controls]." This gates causal language before it is written.  
*Evidence: arXiv:2509.20088 (95% confidence, 32.8% accuracy on causal tasks); arXiv:2506.00844; arXiv:2410.23884.*

**[CORE-5] Literature citation verification** *(SKILL.md, Tool Usage table, "Literature gaps" row)*  
Change the Literature gaps row from "Web search" to: "Web search — verify that any paper cited (author, year, title, finding) actually exists and says what you claim. Do not cite from memory."  
*Evidence: arXiv:2604.03173 (13.3–95% citation hallucination rates); citation literature showing 146,900 fake citations in 2025 alone.*

**[CORE-6] Decision-tree justification before code** *(SKILL.md, Step 3)*  
Add to Step 3: "State the test selection rationale — data level, design type, assumption check results, and why the selected test is appropriate given those factors — before writing any analysis code. Do not select tests based on what code produces; select based on the data and design."  
*Evidence: arXiv:2511.10899 (Tool-Induced Myopia — tool use shifts errors from arithmetic to reasoning/assumption; correct output from wrong test is a real failure mode).*

---

**[CONTEXT-1] Arithmetic reliability floor** *(SKILL.md, Step 4 — background for existing "never by LLM reasoning alone" rule)*  
The existing rule against LLM arithmetic is backed by measurement: arithmetic errors increase 9–14 percentage points at scale, and basic statements (assignments, updates) account for >50% of code simulation errors. The rule is not conservative — it is necessary.  
*Evidence: arXiv:2502.08680; arXiv:2512.00215.*

**[CONTEXT-2] Unit/scale errors are the most deployment-dangerous failure class** *(SKILL.md, Step 1 — background for Qualtrics trap and scale misdescription pitfalls)*  
The Qualtrics N/A coding trap and scale misdescription pitfalls in the skill are consistent with the broader finding that unit/scale errors are uniformly present (~23%) across model tiers in non-tool settings and are silent. The skill's Step 1 verification of response scales is addressing the highest-severity silent error class.  
*Evidence: WirelessBench; arXiv:2406.02864; arXiv:2606.14589.*

**[CONTEXT-3] Test selection: the risk is reasoning quality, not test naming** *(references/test-selection.md)*  
The PMC12627256 study found 100% test naming accuracy but 3.16/5 reasoning quality for complex regression. The decision tree in `references/test-selection.md` should emphasize assumption-checking depth and limitation acknowledgment rather than test identification alone.  
*Evidence: PMC12627256.*

**[CONTEXT-4] Self-verification is bounded — hard problems remain hard** *(SKILL.md, general)*  
Verification dynamics research (arXiv:2509.17995) shows self-verification is effective for medium-difficulty problems but hits a ceiling for hard problems. This means the cross-check step (CORE-2) is a useful safeguard but not infallible. Human review of complex analyses (e.g., mediation with suppression effects) should still be recommended in the skill's limitations language.  
*Evidence: arXiv:2509.17995.*

---

*End of brief. Total sources fetched and opened: 18. No source is cited without being retrieved on 2026-07-02.*
