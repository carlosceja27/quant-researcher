# Reporting Language Reference
**quant-researcher skill — v1.1.0 | Updated 2026-07-02**

A find-and-replace reference. Use it when drafting or editing results prose.
Every row is a direct substitution, not a style suggestion.

---

## 1. Causal-Language Table

**Rule:** Cross-sectional data establishes association, not causation. Do not
use causal verbs unless the study design supports them (randomized experiment
with appropriate controls).

| Prohibited | Approved alternative |
|---|---|
| drives | is associated with |
| causes | predicts (statistically, not causally) |
| produces | is linked to |
| impacts | correlates with |
| leads to | co-occurs with |
| results in | is related to |
| influences | is a statistical predictor of |
| affects | accompanies |

**One-line rule:** If the data are cross-sectional, every verb that implies
directionality must be replaced with an associational equivalent. Adding
"statistically" after "predicts" is mandatory when the word "predicts" is used.

---

## 2. Proof-Language Table

**Rule:** Frequentist hypothesis testing never proves a hypothesis. Results
either support or are inconsistent with a hypothesis.

| Prohibited | Approved alternative |
|---|---|
| proves | supports |
| confirms | is consistent with |
| demonstrates | provides evidence for |
| establishes | is consistent with the hypothesis that |
| validates | we reject the null hypothesis that |
| verifies | we fail to reject the null hypothesis that |
| shows definitively | preliminary results indicate |

**Note on null-hypothesis language:** "We reject H0" and "we fail to reject H0"
are the technically correct forms. "We accept H0" is never correct — failure to
reject is not the same as accepting the null.

---

## 3. Confidence Interval Phrasing

### Approved template sentence

> "We are 95% confident that the true population [parameter] lies between
> [lower] and [upper], 95% CI [lower, upper]."

Or, in APA inline format:

> t(47) = 2.10, p = .041, d = 0.52, 95% CI [0.11, 0.93]

### Banned phrasings

1. **"There is a 95% chance the true mean is in this interval."**
   Wrong — a frequentist CI does not assign probability to a fixed parameter.
   The parameter either is or is not in the interval; the 95% refers to the
   long-run coverage of the procedure, not to this particular interval.

2. **"There is a 95% probability the parameter lies in this range."**
   Same error. Probability language about the parameter requires a Bayesian
   credible interval, not a frequentist CI. Do not use this form.

### CI-overlap misconception

Two 95% CIs that visually overlap on a figure do NOT necessarily correspond to
a non-significant difference. Specifically: two independent-groups CIs can
overlap by up to approximately one-quarter of their average margin of error and
still yield p < .05 for the difference between them. Do not write "the CIs
overlap, so the groups do not differ significantly" — compute and report the
test directly.

---

## 4. Hedging Vocabulary for Underpowered or Exploratory Work

When a study is underpowered, unregistered, or explicitly exploratory, frame
every finding with appropriate hedging. These are not weakness admissions —
they are accurate descriptions of inferential scope.

| Context | Recommended vocabulary |
|---|---|
| Study was not preregistered | exploratory, hypothesis-generating, preliminary |
| Sample size < 30 or n/k < 10 | pilot, small-sample, tentative |
| Effect emerged post-hoc | unexpected, warranting replication |
| Marginal significance (p near .05) | marginally consistent with |

**Example sentences:**

- "These results are exploratory and should be interpreted with caution
  pending replication with a larger, preregistered sample."
- "Given the small sample, these findings are best treated as preliminary
  and hypothesis-generating rather than confirmatory."
- "This unexpected association warrants replication before conclusions are
  drawn about the underlying mechanism."

---

## 5. Hypothesis-Classification Labels (JARS-Quant)

APA's Journal Article Reporting Standards for Quantitative Research (JARS-Quant)
require every reported analysis to be labeled as primary, secondary, or
exploratory. Apply one label per analysis block in the Results section.

| Label | When to use | Example sentence |
|---|---|---|
| **Primary** | Pre-specified main hypothesis; the study was designed and powered to test it | "In the primary analysis, visual media consumption was positively associated with political engagement, beta = .42, p = .044, 95% CI [0.01, 0.83]." |
| **Secondary** | Pre-specified but not the primary focus; may be powered or underpowered | "In a secondary analysis, gender moderated the association between media use and engagement, F(1, 118) = 4.31, p = .040, eta-squared = .04, 95% CI [.00, .12]." |
| **Exploratory** | Not pre-specified; emerged from data inspection or follow-up curiosity | "In an exploratory analysis, platform type (visual vs. text) was compared as a predictor; results should be interpreted cautiously as this comparison was not preregistered." |

**Default for unregistered studies:** Label all analyses exploratory unless
the researcher provides documented prior hypotheses (e.g., a registered report,
a time-stamped pre-analysis plan, or a preregistration URL).

---

## 6. Researcher Notes Box Template

Use this box in the Results section whenever a user overrides a flagged
methodological decision. Do not silently accept the override — document it.

```
> **Researcher Notes**
> **Decision:** [State the flagged issue in one sentence.]
> **Statistical concern:** [State the direction of potential bias.]
> **Researcher justification:** [Quote or paraphrase the user's rationale.]
> **Impact assessment:** [State whether the alternative coding changed the
> conclusion — provide side-by-side sensitivity results if computed.]
```

**Filled-in example:**

> **Researcher Notes**
> **Decision:** Respondents who selected "N/A" on the political engagement
> scale (coded 1) were retained in the primary analysis rather than excluded
> as non-users.
> **Statistical concern:** Treating non-users (N/A = 1) as low-frequency
> users artificially deflates the group mean, which may inflate the difference
> between high- and low-engagement groups. This is the Qualtrics N/A trap
> documented in the skill's pitfall checklist.
> **Researcher justification:** The researcher argues that N/A represents
> genuine low engagement (not absence of use) in their theoretical model.
> **Impact assessment:** Sensitivity analysis excluding N/A-coded respondents
> (n = 23 removed) produced beta = .38 vs. beta = .42 in the retained sample;
> the association remained statistically significant and the conclusion is
> unchanged. The direction and magnitude are minimally affected.

---

## 7. Severity-Tag Phrasing Examples

When reporting audit findings in Audit & Reproduce mode, tag each issue with
its severity level and lead the Audit Summary with CRITICAL items.

**[CRITICAL] — affects direction, significance, or magnitude of at least one
primary finding.**

> "[CRITICAL] N/A responses (n = 34) were coded as 1 and included in the
> primary mean comparison. Excluding these respondents reverses the direction
> of the main finding (d changes from 0.31 to -0.08)."

**[MODERATE] — affects interpretability, effect-size precision, or threatens
one secondary finding; does not reverse primary conclusion.**

> "[MODERATE] Cronbach's alpha was reported for a three-item scale but one
> item has an item-total correlation of .09, well below the .30 threshold.
> The composite reliability is likely lower than reported, widening the
> effective confidence interval around the effect estimate."

**[MINOR] — reporting inconsistency, style deviation, or limitation not
affecting any inferential conclusion.**

> "[MINOR] The reported scale range in the Methods section (1–7) does not
> match the actual scale range in the data (1–6). This is a descriptive
> inaccuracy but does not affect statistical conclusions."

---

## 8. Suppression-Effect Description Template

Use this template when a suppression effect is identified (near-zero bivariate
correlation with the DV; significant coefficient in multiple regression).

```
[Variable X] showed a near-zero bivariate association with [DV]
(r = [value], p = [value]), yet emerged as a statistically significant
predictor in the multiple regression model (beta = [value], p = [value]).
This pattern is consistent with a suppression effect, in which [Variable X]
accounts for variance in [Variable Z / other predictor] that is uncorrelated
with [DV], thereby inflating [Z]'s apparent predictive coefficient.
Theoretical justification for this suppression mechanism is required before
treating [X] as a substantive predictor. A sensitivity analysis with and
without [X] in the model is recommended to assess the stability of the
remaining coefficients.
```

---

## 9. Citing Prior Literature: Measured vs. Anecdotal

When integrating prior literature into an introduction or discussion, distinguish
between what a study measured and what is commonly assumed or repeated in reviews.

**Rule: Every citation in the analysis output must be verified via web search
before inclusion. Never cite from memory.** LLMs hallucinate references, DOIs,
page numbers, and publication years. Before writing any citation into a draft:

1. Run a web search for the author, year, and title.
2. Confirm the journal, volume, and DOI against a live source.
3. If the source cannot be verified, write "[citation needed]" rather than
   inserting an unverified reference.

| Context | Recommended framing |
|---|---|
| A claim supported by a specific measured result | "[Author, year] found that [X], measured as [operationalization], was associated with [Y] in a sample of [n] [population]." |
| A claim derived from a review or meta-analysis | "Reviews of the literature suggest [X] (see [Author, year] for a synthesis)." |
| A widely repeated claim without clear primary source | "It is commonly argued that [X], although this claim rests primarily on [describe evidence type — e.g., qualitative accounts, small-n studies, clinical observation]." |
| A claim from gray literature or practitioner sources | "According to [organization/report, year], [X]; this figure has not been independently replicated in peer-reviewed research." |

**Example — measured finding:**

> "Delacre, Lakens, and Leys (2017) demonstrated via simulation that Welch's
> t-test controls Type I error close to the nominal alpha across
> unequal-variance conditions, whereas Student's t-test inflates the Type I
> error rate to .083 when the larger variance is paired with the smaller
> sample — and across parameter combinations can inflate it up to .11 or
> deflate it to .02."

**Example — anecdotal or unsourced claim to avoid:**

> [Do not write: "Research has consistently shown that social media causes anxiety."]

Replace with: "A growing body of correlational survey research reports
associations between social media use and self-reported anxiety symptoms
(see [verified meta-analysis citation]), though experimental evidence
for a causal mechanism remains limited."

---

## Key Sources

Only URLs confirmed as fetched in the research briefs for this skill upgrade
(2026-07-02) are listed here.

- Wasserstein & Lazar (2016), ASA Statement on p-Values:
  https://www.stat.berkeley.edu/~aldous/Real_World/ASA_statement.pdf
- Delacre, Lakens & Leys (2017), Welch's t as default:
  https://rips-irsp.com/articles/10.5334/irsp.82
- Lakens (2014), Observed power:
  http://daniellakens.blogspot.com/2014/12/observed-power-and-what-to-do-if-your.html
- APS Observer, CI interpretation:
  https://www.psychologicalscience.org/observer/understanding-confidence-intervals-cis-and-effect-size-estimation
- APA JARS-Quant:
  https://apastyle.apa.org/jars/quantitative
- Gelman & Loken, Garden of Forking Paths:
  https://sites.stat.columbia.edu/gelman/research/unpublished/p_hacking.pdf
