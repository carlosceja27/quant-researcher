# Code & Tooling Quality Audit — quant-researcher v1.0.0

**Auditor lens:** Code and tooling quality — correctness of prescribed Python stack,
file-format handling, library coverage for every claimed capability, Tool Usage table
completeness, and version-sensitivity risks.

**Files reviewed:** `SKILL.md`, `README.md`, `research/overnight-2026-07-02/RUNLOG.md`

**PRESERVE contract respected:** No changes proposed to persona, modes, workflow
sequence, hard guardrails, pitfalls checklist, or interaction style.

---

## Strengths

**S1.** `skiprows=[1,2]` is correct for standard Qualtrics numeric CSV exports.
The Qualtrics CSV format consistently places variable names on row 0 (becomes
pandas header), question-text labels on row 1, and ImportId JSON on row 2;
actual response data begins on row 3. The prescription is verified correct for
the common case.

**S2.** The core test battery (Levene's test, Shapiro-Wilk, t-tests, one-way ANOVA,
chi-squared, Pearson/Spearman correlations) is fully covered by `scipy.stats`
without any additional dependencies. Every function named or implied by Steps 3–4
exists in the prescribed stack.

**S3.** VIF (`statsmodels.stats.outliers_influence.variance_inflation_factor`) and
Cook's Distance (`statsmodels.stats.outliers_influence.OLSInfluence.cooks_distance`)
are both real statsmodels functions with stable APIs. The skill's regression
diagnostics requirements are implementable with the prescribed tools.

**S4.** OLS regression via `statsmodels.formula.api.ols` or `statsmodels.OLS`
returns `rsquared`, `rsquared_adj`, `tvalues`, `pvalues`, and `conf_int()` in a
single `.fit()` call. The adjusted R² warning (Step 4) is implementable directly
from the model result object.

**S5.** `scipy.stats.levene` supports two or more groups and returns (statistic,
p-value) without additional configuration. It is the correct tool for homogeneity
of variance checks prescribed in Step 3.

---

## Weaknesses

### W1 — Cronbach's alpha: prescribed stack cannot compute it [MEANINGFUL]

**What the skill requires:** Pitfall #9 says to check whether "the paper promises
Cronbach's α for measures that are single items." This implies the agent will
*compute* alpha for actual multi-item scales to verify.

**What the prescribed stack provides:** Neither `scipy.stats` nor `statsmodels`
has a built-in `cronbach_alpha` function. `numpy` can compute it manually from the
variance-covariance matrix but this requires ~10 lines of boilerplate with no
confidence interval.

**The gap:** The skill instructs the agent to check reliability but names no tool
capable of actually producing alpha. An agent following these instructions will
either compute it ad hoc (fragile, no CI) or silently skip it.

**Concrete fix (`SKILL.md`, Tool Usage table):** Add a row:

```
| Reliability (alpha, CI) | `pingouin` (`pg.cronbach_alpha`) | Returns alpha + 95% CI; falls back to manual numpy if pingouin unavailable |
```

Alternatively, document the numpy manual formula so the agent has an explicit
fallback. `pingouin` is the cleaner path (one call, returns CI).

---

### W2 — Mediation analysis: no tooling path specified [MEANINGFUL]

**What the skill claims:** The `description` frontmatter lists "mediation" as a
first-class use case. Step 4 says "Execute all computations in Python." No tool
or code pattern is provided for mediation.

**What exists in Python:**

| Option | What it does | Fit for social science |
|--------|-------------|------------------------|
| `statsmodels.stats.mediation.Mediation` | Imai/Keele/Tingley (2010) counterfactual framework — ACME, ADE; uses simulation | Works, but uses Pearl-style causal terminology foreign to Hayes-PROCESS users |
| `pingouin.mediation_analysis()` | Baron & Kenny approach + bootstrap CI on indirect effect (a×b) | Closest match to PROCESS Model 4 output |
| Two-OLS manual bootstrap | Fully transparent; 20 lines numpy + statsmodels | Maximum reproducibility |
| `pyprocessmacro` (PyPI) | Python port of Hayes PROCESS | Closest syntax match but less maintained; verify against docs |

**The gap:** A user providing "mediation" data will see the agent prescribed to
use `statsmodels` but no indication that `statsmodels.stats.mediation.Mediation`
exists, how to call it, or that its output terminology (ACME/ADE) differs from
the PROCESS macro output (a, b, c, c′, a×b). This is a silent capability hole.

**Concrete fix (`SKILL.md`, Step 4 or Tool Usage table):** Add a note explaining
the available paths and warn that `statsmodels.Mediation` uses the counterfactual
framework — output labels will not match PROCESS. Recommend `pingouin.mediation_analysis()`
for Baron & Kenny + bootstrapped indirect-effect CI, or document the manual two-OLS
approach. Do not claim PROCESS equivalence.

---

### W3 — SAV (SPSS) file reading: no tooling guidance despite being an accepted input [MEANINGFUL]

**What the skill claims:** The frontmatter description says the skill accepts
"CSV, XLSX, SAV" files. The README repeats "Upload your dataset (CSV / XLSX / SAV)."

**What the Tool Usage table provides:** One entry — `pandas` with `skiprows=[1,2]`
for Qualtrics CSV. No mention of SAV files anywhere in `SKILL.md`.

**Why this matters:** SPSS `.sav` files carry embedded value labels (the full
codebook — e.g., 1 = "Never", 2 = "Rarely", etc.). `pd.read_spss(path)` uses
`pyreadstat` as a backend and works, but silently drops value labels unless called
correctly. The correct read is:

```python
import pyreadstat
df, meta = pyreadstat.read_sav(path)
# meta.value_labels contains the full label→code mapping
# meta.variable_labels contains question text per variable
```

Without `meta.value_labels`, the agent cannot detect the N/A-coded-as-1 Qualtrics
trap (Pitfall #1) in SPSS-exported data. `pd.read_spss()` alone loses this
metadata.

**Concrete fix (`SKILL.md`, Tool Usage table):** Add a row:

```
| SAV (SPSS) files | `pyreadstat.read_sav(path)` | Returns (df, meta); meta.value_labels is the codebook — required for detecting miscoded responses |
```

Also add a one-sentence note in Step 1 ("If the file is .sav, use pyreadstat and
inspect meta.value_labels before examining numeric codes").

---

### W4 — XLSX reading: not mentioned despite being an accepted input [MEANINGFUL]

**What the skill claims:** Frontmatter and README both say the skill accepts XLSX.

**What the Tool Usage table provides:** Nothing for XLSX. The single survey-data
entry says "`pandas` with `skiprows=[1,2]` for Qualtrics" without clarifying that
the same `skiprows=[1,2]` applies to `pd.read_excel()` for Qualtrics XLSX exports.

**The gap:** Minor but concrete. An agent reading SKILL.md has no instruction for
XLSX. The fix is a one-word addition: expand the Tool Usage entry to "CSV and XLSX
(`pd.read_csv` / `pd.read_excel`) with `skiprows=[1,2]` for Qualtrics exports."

**Concrete fix (`SKILL.md`, Tool Usage table):** Change the survey-data row to:

```
| Survey data reading | `pandas` (`pd.read_csv` / `pd.read_excel`) with `skiprows=[1,2]` for Qualtrics; `pyreadstat.read_sav` for SPSS | Always verify metadata row count before applying skiprows |
```

---

### W5 — Effect sizes: not available from `scipy.stats` functions directly [MEANINGFUL]

**What the skill requires:** Step 4 mandates "Effect size (Cohen's d, η², R², etc.)"
for every test.

**What `scipy.stats` provides:**

- `ttest_ind`: returns statistic and p-value only. No Cohen's d.
- `f_oneway`: returns F-statistic and p-value only. No η².
- Cohen's d and η² must be computed manually.

**What `statsmodels` provides:** `statsmodels.stats.weightstats.effectsize_smd()`
exists for Cohen's d (verify against docs — API changed across versions). For
ANOVA η², there is no built-in; it requires `SS_between / SS_total`.

**The honest path:** `pingouin` provides `pg.compute_effsize()` (Cohen's d, r, eta2,
omega2, etc. with confidence intervals) and `pg.anova()` which returns partial η²
and ω² directly. This is materially simpler than manual computation.

**Concrete fix (`SKILL.md`, Tool Usage table or Step 4):** Either (a) document the
numpy/manual formula for Cohen's d and η² so agents have an explicit path, or (b)
add `pingouin` to the recommended stack for effect sizes + CIs in one call. Option
(b) is the cleaner prescription given the skill's emphasis on CI reporting.

---

### W6 — `statsmodels` absent from this machine; RUNLOG confirms: no fallback in skill [MEANINGFUL]

**What RUNLOG says (Phase 0):** "Python: 3.14 system install; `statsmodels` absent →
Phase 7 uses a dedicated venv in the session scratchpad."

**What the skill says:** `statsmodels` is named in the Tool Usage table as part of
the core stack but there is no guidance on installation, no `pip install` hint, and
no fallback path for environments where it is not available (e.g., default ChatGPT
Code Interpreter, some Gemini environments).

**Why it matters:** The skill explicitly targets multiple platforms (ChatGPT,
Gemini, Copilot, Cursor). Not all of them have `statsmodels` pre-installed. VIF
and Cook's D — Step 3 requirements — have no scipy fallback. Without statsmodels
those steps silently fail.

**Concrete fix (`SKILL.md`, Step 3 or Tool Usage table):** Add a preflight code
snippet agents should run before any regression analysis:

```python
try:
    import statsmodels.api as sm
except ImportError:
    raise RuntimeError("statsmodels required: pip install statsmodels")
```

Or note in the Tool Usage table: "If statsmodels is unavailable, install it first:
`pip install statsmodels`. VIF and Cook's D have no pure-scipy equivalent."

---

## Gaps

### G1 — Power analysis: required in Step 3, no tool named [MEANINGFUL]

**What Step 3 says:** "Compute post-hoc power if the sample is small."

**What the Tool Usage table says:** Nothing about power analysis.

**What exists:**

- `statsmodels.stats.power`: `TTestIndPower`, `FTestAnovaPower`, `NormalIndPower` —
  proper power analysis API with `solve_power()` method. This is the correct tool.
- `scipy.stats`: no direct power functions (only CDF/SF for manual calculation).
- `pingouin`: `pg.power_ttest()`, `pg.power_anova()`, etc.

**Concrete fix (`SKILL.md`, Tool Usage table):** Add a row:

```
| Post-hoc power | `statsmodels.stats.power` (e.g., `TTestIndPower().power(effect_size, nobs1, alpha, ratio)`) | Required after Step 3 whenever n < 100 |
```

---

### G2 — Shapiro-Wilk n > 5000 limitation not mentioned [NITPICK]

**What the skill says:** Step 3: "Shapiro-Wilk on residuals or the DV. If p < .05,
note the violation."

**The limitation:** `scipy.stats.shapiro` is only appropriate for n between 3 and
approximately 5,000. For larger samples, trivial deviations from normality produce
p < .05 even when the distribution is practically normal for parametric test
purposes. The Anderson-Darling test (`scipy.stats.anderson`) has no sample size cap.

**Concrete fix (`SKILL.md`, Step 3):** Add one sentence: "For n > 5,000, use
`scipy.stats.anderson` instead; Shapiro-Wilk loses interpretive value at large
samples due to over-detection of trivial non-normality."

---

### G3 — Qualtrics `skiprows=[1,2]` stated as fact without defensive verification step [NITPICK]

**What the skill says:** Tool Usage table: "`pandas` with `skiprows=[1,2]` for
Qualtrics." This is correct for the standard three-row header (variable names /
question text / ImportId JSON).

**The nuance:** Some older Qualtrics accounts, embedded survey types, or manual
exports omit the ImportId row, producing only two header rows. In that case,
`skiprows=[1,2]` would skip row 2 (first data row), silently losing one respondent.

**Concrete fix (`SKILL.md`, Step 1 or Tool Usage table):** Add a one-sentence
verification step: "After applying `skiprows=[1,2]`, confirm the first row of the
resulting DataFrame contains numeric response codes, not question text or JSON
strings. If it contains text, adjust to `skiprows=[1]`."

---

### G4 — Omega reliability: no Python path exists in the prescribed stack [MEANINGFUL]

**What the skill implies:** The skill discusses reliability (Pitfall #9) and
mentions scales. Modern psychometrics recommends McDonald's ω over Cronbach's α
(especially for non-tau-equivalent items), and reviewers increasingly require it.

**What exists in Python:** Neither `scipy`, `statsmodels`, `numpy`, nor `pandas`
computes ω. Options are:

- `factor_analyzer` (PyPI): can extract factor loadings and compute ω (verify
  against docs for current API).
- `semopy`: SEM-based omega via factor model.
- `pingouin`: does NOT compute omega — only alpha. (Verify against docs for 0.6.x.)

**Concrete fix (`SKILL.md`):** Either (a) note that ω is unavailable in the core
stack and recommend `factor_analyzer` with a note to "verify against docs," or
(b) scope the reliability guidance explicitly to Cronbach's α and note that ω
requires a separate SEM-adjacent library. Do not promise ω computation without
naming the tool.

---

### G5 — `pingouin` not mentioned anywhere; it resolves multiple gaps in one dependency [MEANINGFUL]

`pingouin` (pip install pingouin; current version 0.6.1) provides in a single
package:

| Function | Replaces |
|----------|---------|
| `pg.cronbach_alpha()` | Manual numpy alpha (W1) |
| `pg.mediation_analysis()` | Undocumented mediation path (W2) |
| `pg.compute_effsize()` | Manual Cohen's d, eta2 (W5) |
| `pg.anova()` | scipy ANOVA + manual eta2 (W5) |
| `pg.power_ttest()`, `pg.power_anova()` | statsmodels power (G1) |

Adding one Tool Usage row for `pingouin` as an "effect sizes and reliability"
library resolves five distinct gaps. It is actively maintained, well-documented,
and designed specifically for social-science statistics in Python. It does not
replace `scipy`/`statsmodels` — it complements them for the outputs those
libraries omit.

**Concrete fix (`SKILL.md`, Tool Usage table):** Add a row:

```
| Effect sizes, reliability, mediation | `pingouin` (`pg.compute_effsize`, `pg.cronbach_alpha`, `pg.mediation_analysis`, `pg.anova`) | Provides CIs alongside point estimates; complements scipy/statsmodels |
```

---

### G6 — No install-check pattern; cross-platform deployments silently degrade [NITPICK]

The skill is designed to run on ChatGPT Code Interpreter, Gemini, Copilot, and
Cursor (README cross-platform section). These environments differ in what is
pre-installed. A Step 4 prescription that calls `statsmodels`, `pingouin`, or
`pyreadstat` will silently fail with ImportError on platforms where those are
absent, and the agent will produce no error trace the user can act on.

**Concrete fix (`SKILL.md`, Step 1):** Add a preflight block agents should run
at the start of any compute session:

```python
import importlib, sys
for pkg in ['scipy', 'statsmodels', 'pandas', 'numpy']:
    if not importlib.find_spec(pkg):
        print(f"MISSING: pip install {pkg}")
```

For optional libraries (`pingouin`, `pyreadstat`), note which Step requires them
so the agent can install on demand rather than failing silently.

---

## Summary table

| ID | Severity | Item | File to change |
|----|----------|------|----------------|
| W1 | [MEANINGFUL] | Cronbach alpha not computable with scipy/statsmodels; no tool named | `SKILL.md` Tool Usage |
| W2 | [MEANINGFUL] | Mediation claimed in description; no tooling path, no PROCESS-vs-statsmodels warning | `SKILL.md` Step 4 + Tool Usage |
| W3 | [MEANINGFUL] | SAV reading: pyreadstat not mentioned; value_labels critical for codebook auditing | `SKILL.md` Step 1 + Tool Usage |
| W4 | [MEANINGFUL] | XLSX reading: accepted input, no guidance in Tool Usage table | `SKILL.md` Tool Usage |
| W5 | [MEANINGFUL] | Cohen's d and η² not returned by scipy.stats functions; no explicit compute path | `SKILL.md` Step 4 + Tool Usage |
| W6 | [MEANINGFUL] | statsmodels often absent (confirmed by RUNLOG); no install guidance | `SKILL.md` Tool Usage |
| G1 | [MEANINGFUL] | Post-hoc power required by Step 3 but no tool named | `SKILL.md` Tool Usage |
| G4 | [MEANINGFUL] | McDonald's ω: no Python path in prescribed stack | `SKILL.md` (scope or recommend factor_analyzer) |
| G5 | [MEANINGFUL] | pingouin resolves W1, W2, W5, G1 in one dependency; never mentioned | `SKILL.md` Tool Usage |
| G2 | [NITPICK] | Shapiro-Wilk n > 5,000 caveat missing | `SKILL.md` Step 3 |
| G3 | [NITPICK] | skiprows=[1,2] correct but no verification step for 2-row-header variant | `SKILL.md` Step 1 or Tool Usage |
| G6 | [NITPICK] | No import preflight; cross-platform silent failures | `SKILL.md` Step 1 |
