# Reproducibility & Open Science — Research Brief
**Domain:** Reproducibility & Open Science
**Date accessed:** 2026-07-02
**For:** `quant-researcher` skill overnight upgrade

---

## 1. Findings

### 1.1 APA JARS-Quant — Required Reporting Elements

**Confidence: High** | Source: apastyle.apa.org/jars/quantitative (fetched 2026-07-02)

JARS-Quant is a set of nine tables covering different quantitative study designs. Table 1 covers general quantitative design reporting standards; Tables 2/2a/2b/2c cover experimental and clinical trial designs; Table 3 covers nonexperimental designs (the most common type for survey-based research); Tables 4–9 cover longitudinal, N-of-1, replication, SEM, Bayesian, and meta-analytic designs.

APA's stated purpose: "providing the information specified in JARS–Quant should become routine and minimally burdensome, thereby increasing the transparency of reporting in psychological research."

Key JARS-Quant principles extracted from official APA sources:

**Hypothesis classification (mandatory distinction):**
- Analyses must be classified as *primary*, *secondary*, or *exploratory*. This is not optional; it is the mechanism JARS uses to distinguish confirmatory from hypothesis-generating work.
- Exploratory analyses require explicit labeling in the Results section; they cannot be presented without acknowledgment that they were not pre-specified.

**Method section required elements (general quantitative, Table 1):**
- Participant demographics: sample size, recruitment method, inclusion/exclusion criteria, attrition
- All independent and dependent variables, including operational definitions
- All measures: scale descriptions (with actual scale ranges, not aspirational ones), number of items, reliability statistics
- Power analysis and sample size rationale — the basis for the sample size must be stated
- Number of excluded observations with reasons for exclusion
- Data-dependent decisions must be disclosed

**Results section required elements:**
- Test statistic, degrees of freedom, *exact* p-value (not "> .05" or "< .001" without the actual value where software provides it)
- Effect size with its confidence interval for every primary and secondary test
- Sample size used in each specific test (which may differ from total N under listwise deletion)
- Adjusted R² alongside R² for regression
- All variables included in models, even non-significant ones — selective reporting of only significant predictors is not permitted

**Discussion required elements:**
- Limitations stated honestly, including underpowered samples, convenience samples, single-item measures
- Generalizability discussed in light of sample characteristics

**Table 8 (Bayesian)** and **Table 9 (Meta-analysis)** exist as design-specific add-ons for those methods.

Source: [Quantitative research design (JARS–Quant) — APA Style](https://apastyle.apa.org/jars/quantitative)

---

### 1.2 TOP Guidelines — Center for Open Science

**Confidence: High** | Source: cos.io/top (fetched 2026-07-02)

The Transparency and Openness Promotion (TOP) Guidelines define seven research practices, each with three implementation levels (Disclosure / Shared & Cited / Certified), plus two verification study categories.

**The seven practices:**

| Practice | Level 1: Disclose | Level 2: Share & Cite | Level 3: Certify |
|---|---|---|---|
| Study Registration | State whether registration exists | Publicly share and cite the registration | Independent certification of timing/completeness |
| Study Protocol | Disclose availability | Share protocol in trusted repository | Certification |
| Analysis Plan | Disclose availability | Share and cite the plan | Independent certification |
| Materials Transparency | Disclose availability | Cite materials in trusted repository | Certified documentation |
| Data Transparency | Disclose whether data available | Cite data deposited in trusted repository | Independent certification with metadata |
| Analytic Code Transparency | Disclose availability | Cite code in trusted repository | Certified documentation |
| Reporting Transparency | Disclose which guideline used | Share completed checklist | Independent verification of adherence |

Additional practices: *Results Transparency* and *Computational Reproducibility* (independent verification that reported results can be recomputed from shared code and data).

**Adoption by APA journals (as of April 2024):** 30 APA journals have adopted TOP Guidelines at varying levels, including *American Psychologist*, *Journal of Personality and Social Psychology*, *Psychological Review*, and *Journal of Consulting and Clinical Psychology*. The specific level per journal is published in a compliance chart on APA's website.

Source: [Transparency and Openness Promotion — APA](https://www.apa.org/pubs/journals/resources/transparency-openness-promotion) (fetched 2026-07-02)
Source: [cos.io/top redirect → www.cos.io/top](http://www.cos.io/top) (fetched 2026-07-02)

---

### 1.3 Preregistration and OSF Practice

**Confidence: High** | Source: help.osf.io/article/158-create-a-preregistration (fetched 2026-07-02); apa.org/pubs/journals/resources/preregistration (fetched 2026-07-02)

**What preregistration is:** A time-stamped, read-only study plan posted to a public repository *before* data collection or analysis begins. It creates an auditable record of what was planned versus what was done.

**What a preregistration must disclose (per OSF standards):**
- Hypotheses and variables (explicitly stated)
- Statistical tests to be used and their interpretation criteria
- Exclusion rules (participant and data removal criteria)
- Variable treatment (how variables will be combined or scored)
- Model specifications: covariates, functional forms
- Contingency plans ("if-then" decision trees for assumption violations)
- Anticipated deviations

OSF provides 13+ templates; the general-purpose *OSF Preregistration* is the most commonly used. A *Secondary Data Preregistration* template exists for analyses of existing datasets.

**Reporting deviations:** APA explicitly states "deviations from the original plan are likely to occur; what is important is disclosing them in the final report." APA provides a *Transparent Changes Template Document* for documenting amendments. Every deviation must be labeled and justified in the manuscript.

**Confirmatory vs. exploratory labeling:** APA's position (from apa.org/pubs/journals/resources/preregistration, fetched 2026-07-02): preregistration separates confirmatory from exploratory work but does not prohibit exploratory analyses. Exploratory analyses *must* be labeled as such in the manuscript. A preregistered study that includes unplanned analyses must clearly demarcate which results are confirmatory (per the preregistration) and which are exploratory add-ons.

**APA's current policy:** APA is not mandating preregistration for publication. Preregistration is encouraged and recognized through open science badges, but it is not a submission requirement across APA journals as of 2026.

Source: [Preregistration — APA Journals](https://www.apa.org/pubs/journals/resources/preregistration) (fetched 2026-07-02)
Source: [Create a Preregistration — OSF Help](https://help.osf.io/article/158-create-a-preregistration) (fetched 2026-07-02)

---

### 1.4 APA Data and Code Availability Statements

**Confidence: High** | Source: apa.org/pubs/journals/resources/data-sharing (fetched 2026-07-02); apa.org/pubs/journals/resources/open-science-badges (fetched 2026-07-02)

**What is required (many APA journals now mandate this):**

Data availability statements must appear in **both** the *author note* and the *end of the Method section*. The statement must specify:
- Whether data, analysis code, and study materials will be made available to any researcher
- Where they are available (specific repository URL and persistent identifier), OR
- The ethical or legal reasons why they cannot be shared

**Recommended repositories:** APA's preferred repository is its OSF instance. APA also points to the Registry of Research Data Repositories for domain-specific options. Repositories must be "trusted" — meaning they assign persistent identifiers (DOIs or equivalent) and preserve materials long-term.

**Open Science Badges (earned by self-disclosure + editor confirmation):**

| Badge | Requirement |
|---|---|
| Open Data | All data necessary to reproduce reported results publicly available with codebook/metadata |
| Open Materials | All materials necessary to reproduce reported results publicly available |
| Preregistered | At least one study preregistered; full results disclosed |
| Preregistered + Analysis Plan | Preregistration includes analysis plan; results recorded per that plan |

All shared items must reside in "an open-access repository with a persistent identifier in a format that is time-stamped, immutable, and permanent."

Source: [Data Sharing — APA Journals](https://www.apa.org/pubs/journals/resources/data-sharing) (fetched 2026-07-02)
Source: [Open Science Badges — APA Journals](https://www.apa.org/pubs/journals/resources/open-science-badges) (fetched 2026-07-02)

---

### 1.5 Computational Reproducibility — Random Seeds

**Confidence: High** | Source: blog.scientific-python.org/numpy/numpy-rng/ (fetched 2026-07-02)

**The core problem:** Pseudo-random number generation is seeded from environmental state by default. Without an explicit, documented seed, stochastic procedures (bootstrap resampling, MCMC, random train/test splits, imputation) produce different results on every run, even with identical data and code.

**Current best practice (NumPy 1.17+, 2023–2026):**
- **Do not use** `np.random.seed()` (global state). The NumPy Enhancement Proposal NEP 19 states categorically: "Global state is always problematic. We categorically recommend avoiding using the convenience functions when reproducibility is involved."
- **Use** `numpy.random.default_rng(seed)` — creates an isolated RNG instance using the statistically superior PCG64 algorithm (replaces Mersenne Twister).
- **Seed values** should be large (≥ 128-bit) to ensure independence: generate with `secrets.randbits(128)` and document the exact value in the analysis script.
- **For parallel processes:** use `rng.spawn()` to generate independent child RNGs per worker.

**What to report in an analysis:** The exact seed value used, the RNG library and version, and whether any stochastic procedures were involved. If the seed is set and documented, results are bit-for-bit reproducible within the same software environment.

Source: [Best Practices for Using NumPy's Random Number Generators — Scientific Python Blog](https://blog.scientific-python.org/numpy/numpy-rng/) (fetched 2026-07-02)

---

### 1.6 Package and Environment Version Reporting

**Confidence: High** | Sources: docs.astral.sh/uv/pip/compile/ (fetched 2026-07-02); opensource.posit.co/blog/2026-04-13_reproducible-research-renv-quarto-github/ (fetched 2026-07-02); book.the-turing-way.org/reproducible-research/renv/renv-package.html (fetched 2026-07-02)

#### Python

**Traditional approach (still valid, widely used):**
- `pip freeze > requirements.txt` captures exact installed versions
- `requirements.txt` should be committed to version control and distributed with the analysis

**Modern approach (2024–2026, uv-based):**
- `uv pip compile pyproject.toml -o requirements.txt` produces a locked file with hashes
- `uv pip sync requirements.txt` ensures the environment *exactly* matches the lockfile (stronger than `pip install -r`)
- `uv.lock` (project mode) replaces `requirements.txt` as the authoritative lockfile; `requirements.txt` becomes a build artifact exported from it
- For research scripts not using a full uv project, `requirements.txt` pinned by `pip freeze` or `uv pip compile` remains appropriate

**Minimum reportable information in an analysis script or report:**
```
Python 3.x.x
pandas==x.x.x
scipy==x.x.x
statsmodels==x.x.x
numpy==x.x.x
(full requirements.txt available at [repo URL])
```

#### R

**Tool: renv** (current standard, replaces packrat)
- `renv::init()` activates environment isolation for the project
- `renv::snapshot()` writes `renv.lock` — a JSON file recording every package name, version, and source (CRAN, Bioconductor, GitHub, local)
- `renv::restore()` on a collaborator's machine installs exactly the recorded versions
- `renv.lock` must be committed to version control; it is the reproducibility artifact

**renv.lock captures:** R version, package version, package source and repository, hash

**Best practice (from Posit 2026 blog post):** combine renv (environment) + Quarto (literate analysis) + GitHub (version control) as a reproducible research stack. The `here` package for file paths prevents `setwd()` fragility across machines.

Source: [Locking environments — uv docs](https://docs.astral.sh/uv/pip/compile/) (fetched 2026-07-02)
Source: [Reproducible Research with renv, Quarto, and GitHub — Posit Blog](https://opensource.posit.co/blog/2026-04-13_reproducible-research-renv-quarto-github/) (fetched 2026-07-02)
Source: [renv package — The Turing Way](https://book.the-turing-way.org/reproducible-research/renv/renv-package.html) (fetched 2026-07-02)

---

### 1.7 Literate Analysis — Quarto as Current Standard Practice

**Confidence: High** | Source: quarto.org/docs/get-started/ (fetched 2026-07-02); quarto.org/docs/manuscripts/ (fetched 2026-07-02)

**What Quarto is:** An open-source scientific publishing system that interleaves executable code (Python via Jupyter, R via knitr, Julia, Observable) with narrative text in a single `.qmd` source file. Output formats include HTML, PDF (LaTeX or Typst), Word (`.docx`), and presentation formats.

**Why it matters for reproducibility:**
- Every number in the final document is computed — there is no copy-paste step where a result can diverge from the code that produced it
- The document itself is the analysis; re-running the `.qmd` regenerates the results
- Quarto Manuscripts extend this to journal submission: the rendered paper is accompanied by interactive HTML notebooks that let readers view and run the code in a browser

**Execution options relevant to reproducibility:**
- `eval: false` — echo code without running it (for display only)
- `echo: true/false` — control whether source code appears in output
- `keep-md`, `keep-ipynb` — preserve intermediate notebook files
- Engine binding is automatic (knitr for R, Jupyter for Python) but overridable

**Compared to alternatives:**
- R Markdown: predecessor to Quarto, R-only ecosystem; Quarto supersedes it for new projects
- Jupyter Notebooks: Python-native, widely used, but less structured for manuscript output without Quarto wrapping
- Quarto is the current recommended choice when polyglot or multi-output-format support is needed

Source: [Quarto Get Started](https://quarto.org/docs/get-started/) (fetched 2026-07-02)
Source: [Quarto Manuscripts](https://quarto.org/docs/manuscripts/) (fetched 2026-07-02)

---

## 2. Established vs. Contested

### Established (strong consensus, primary-source backed)

| Claim | Confidence | Basis |
|---|---|---|
| JARS-Quant requires classifying hypotheses as primary/secondary/exploratory | High | apastyle.apa.org/jars/quantitative |
| Effect size + CI required for every primary and secondary test | High | APA standards-disclosures page; JARS framework |
| Data availability statement required (author note + method section) in many APA journals | High | apa.org/pubs/journals/resources/data-sharing |
| TOP Guidelines adopted by 30 APA journals as of April 2024 | High | apa.org/pubs/journals/resources/transparency-openness-promotion |
| Exploratory analyses must be labeled as such | High | apa.org/pubs/journals/resources/preregistration |
| Deviations from preregistration must be documented using APA's Transparent Changes template | High | apa.org/pubs/journals/resources/preregistration |
| `np.random.seed()` (global state) deprecated in favor of `default_rng()` | High | blog.scientific-python.org/numpy/numpy-rng/ |
| renv + renv.lock is the current standard for R environment reproducibility | High | opensource.posit.co blog post (2026) |
| Quarto is the current standard for literate scientific analysis | High | quarto.org (official docs, 2026) |
| uv pip sync provides stronger reproducibility than pip install | High | docs.astral.sh/uv/pip/compile/ |

### Contested or Discipline-Dependent

| Claim | Confidence | Notes |
|---|---|---|
| Preregistration as a *publication requirement* | Medium | APA explicitly not mandating it (as of 2026); some individual journals do; field moving but not uniform |
| TOP Level 3 (certification) as widespread practice | Medium | Framework exists; adoption uneven; most journals at Level 1 |
| uv.lock vs requirements.txt as the preferred format | Medium | uv is new and growing fast; many research environments still use pip/conda; not a settled standard in academic computing |
| Conda vs pip vs uv for research environment management | Medium | Turing Way recommends Conda; newer practice favors uv; no single authoritative standard for academic Python |
| Whether a single random seed is sufficient (vs. multiple seeds for sensitivity analysis) | Medium | Best practice literature recommends seed sensitivity checks; not yet a formal reporting requirement |

---

## 3. Sources (All Actually Fetched)

All URLs fetched with WebFetch on 2026-07-02.

1. [Quantitative research design (JARS–Quant) — APA Style](https://apastyle.apa.org/jars/quantitative)
2. [JARS overview — APA Style](https://apastyle.apa.org/jars)
3. [TOP Guidelines — Center for Open Science (www.cos.io/top)](http://www.cos.io/top)
4. [Transparency and Openness Promotion — APA Journals](https://www.apa.org/pubs/journals/resources/transparency-openness-promotion)
5. [Create a Preregistration — OSF Help](https://help.osf.io/article/158-create-a-preregistration)
6. [Preregistration — APA Journals](https://www.apa.org/pubs/journals/resources/preregistration)
7. [Data Sharing — APA Journals](https://www.apa.org/pubs/journals/resources/data-sharing)
8. [Open Science Badges — APA Journals](https://www.apa.org/pubs/journals/resources/open-science-badges)
9. [Other Research Standards and Disclosures — APA Journals](https://www.apa.org/pubs/journals/resources/standards-disclosures)
10. [Best Practices for NumPy's Random Number Generators — Scientific Python Blog](https://blog.scientific-python.org/numpy/numpy-rng/)
11. [Locking Environments — uv Docs](https://docs.astral.sh/uv/pip/compile/)
12. [Structuring Reproducible Research with renv, Quarto, and GitHub — Posit Blog](https://opensource.posit.co/blog/2026-04-13_reproducible-research-renv-quarto-github/)
13. [renv Package Environment Pinning — The Turing Way](https://book.the-turing-way.org/reproducible-research/renv/renv-package.html)
14. [Quarto Get Started](https://quarto.org/docs/get-started/)
15. [Quarto Manuscripts](https://quarto.org/docs/manuscripts/)

---

## 4. Implications for the Skill

### [CORE] — Required changes to maintain current best-practice compliance

**C1. [CORE] Add JARS-Quant hypothesis classification to Step 5 (Interpret and write up)**
File: `SKILL.md` (Step 5 section)
JARS-Quant requires every reported analysis to be labeled as *primary*, *secondary*, or *exploratory*. The current SKILL.md does not use this taxonomy. The write-up rules in Step 5 should instruct the agent to tag each result with its JARS category and to never present exploratory findings without explicit labeling. This is APA-mandated for manuscripts targeting APA journals.

**C2. [CORE] Add effect size + CI as mandatory output for every test (not just "where applicable")**
File: `SKILL.md` (Step 4 section)
Current language says "confidence interval where applicable." JARS-Quant and APA's standards-disclosures requirements are less equivocal: effect size and its CI are required for all primary and secondary tests. Step 4 should make this unconditional for primary/secondary tests and flag any analysis where the software does not natively produce a CI (requiring manual calculation or a bootstrap CI).

**C3. [CORE] Add data and code availability statement to Step 6 (Format the output)**
File: `SKILL.md` (Step 6 section)
APA now requires a data availability statement in both the author note and the method section of manuscripts. When the agent produces a full APA report, it must include a templated data/code availability statement. The statement should prompt the user to fill in the repository URL or state a reason for non-disclosure. This is a mandatory section for APA-journal submission, not optional.

**C4. [CORE] Add preregistration disclosure to the APA report template**
File: `SKILL.md` (Step 6 section)
When producing a full report, the agent should ask whether the study was preregistered and, if so: (a) cite the preregistration in the Method section, (b) label each analysis as confirmatory (per preregistration) or exploratory, and (c) document any deviations from the preregistered plan. If not preregistered, the agent should note this transparently and label all analyses as exploratory (consistent with APA guidance).

**C5. [CORE] Add random seed reporting to Step 4 (Run the analysis)**
File: `SKILL.md` (Step 4 section)
Any analysis using stochastic procedures — bootstrap resampling, random splits, imputation, permutation tests — must set an explicit seed using `numpy.random.default_rng(seed)` (not the deprecated `np.random.seed()`). The seed value must be printed at the top of the output and included in the Methods/Analysis section of any produced report. This is required for computational reproducibility.

**C6. [CORE] Add package version reporting to Step 4 (Run the analysis)**
File: `SKILL.md` (Step 4 section)
Every analysis execution should begin by printing the Python version and exact versions of all key packages (pandas, scipy, statsmodels, numpy). This block should appear in the analysis output and be included in any full report's Method section. The agent should also mention that a `requirements.txt` file (generated via `pip freeze` or `uv pip compile`) should accompany the code for full reproducibility.

### [CONTEXT] — Useful background, not required changes

**X1. [CONTEXT] Quarto as recommended format for full reproducible manuscripts**
File: `SKILL.md` (Tool Usage table)
The current tool table lists `docx` skill for Word output and Markdown for default. When users are producing a reproducible analysis (not just a report), Quarto `.qmd` is the current standard — it keeps code and narrative in one file and guarantees figures/tables update automatically. Worth adding to the Tool Usage table as a recommended format for analysis-first workflows.

**X2. [CONTEXT] TOP Guideline levels as a reporting maturity framework**
File: `references/audit-checklist.md` (suggested new section)
When auditing a paper's transparency, the TOP framework provides a useful vocabulary: Level 0 = no disclosure; Level 1 = disclosed; Level 2 = shared in repository; Level 3 = certified. Adding a TOP-level rating to audit output would give users actionable language for improving a manuscript's open-science posture without requiring every paper to reach Level 3.

**X3. [CONTEXT] APA Open Science Badges as optional submission enhancement**
File: `SKILL.md` (Step 6 section, as a note)
When the user has shared data, code, and materials in a trusted repository, the agent can mention that they are eligible to apply for APA Open Science Badges (Open Data, Open Materials, Preregistered) during submission. This requires a signed disclosure form but no additional work if the repository is already in place.

**X4. [CONTEXT] renv.lock for R analyses**
File: `SKILL.md` (Tool Usage table)
If the user runs R analyses, `renv::snapshot()` generating a committed `renv.lock` is the R-ecosystem equivalent of `requirements.txt`. Worth noting alongside the Python environment guidance.

**X5. [CONTEXT] Seed sensitivity as emerging (not yet required) practice**
File: `references/audit-checklist.md`
Running the analysis with 2–3 different seeds to confirm results are not seed-dependent is increasingly recommended in applied statistics literature, though not yet a formal journal requirement. The audit checklist could flag this as a recommended additional check for any analysis involving stochastic procedures.
