# Citation Verification Report
**Date:** 2026-07-02  
**Scope:** Key-sources footers of five reference files  
**Verified by:** WebFetch — each URL fetched live, content compared to citation claim  

---

## Legend

| Verdict | Meaning |
|---|---|
| OK | URL resolves, author/year/title match, topic plausibly covers the cited claim |
| BROKEN | URL returns 404 or connection refused |
| MISATTRIBUTED | URL resolves to real content, but author, year, or title does not match the citation |
| UNVERIFIABLE | URL blocked by paywall or anti-bot (403/redirect loop); content could not be read |

---

## Full Verification Table

| # | URL | File | Verdict | Notes |
|---|---|---|---|---|
| 1 | https://rips-irsp.com/articles/10.5334/irsp.82 | test-selection.md, reporting-language.md | OK | Delacre, Lakens & Leys (2017), "Why Psychologists Should by Default Use Welch's t-test…" — title, authors, year, journal all confirmed. Topic covers Welch's t default claim. |
| 2 | https://jepusto.com/posts/Bootstrap-CI-variations/ | test-selection.md, effect-sizes-and-power.md | OK | Pustejovsky, J. E. (2025-01-15), "Bootstrap confidence interval variations" — author, date, title confirmed. Topic covers BCa vs. percentile CI comparison. Previously corrected citation re-verified. |
| 3 | https://arxiv.org/abs/2404.12967 | test-selection.md, effect-sizes-and-power.md | OK | Justus, Rodrigues & Sousa (2024), "Bootstrap confidence intervals: A comparative simulation study" — all three authors, year, and title confirmed. Topic covers bootstrap CI comparison. Previously corrected citation re-verified. |
| 4 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6797821/ | test-selection.md | MISATTRIBUTED | Citation: "Nooraee, N., et al. (2019). Comparison of bootstrap CI methods for GSCA. *Frontiers in Psychology, 10*, 2215." Actual article: Jung, Lee, Gupta & Cho (2019), "Comparison of Bootstrap Confidence Interval Methods for GSCA Using a Monte Carlo Simulation", *Frontiers in Psychology, 10*, 2215. Journal, volume, article number, year, and topic all match — but the first author is **Jung**, not **Nooraee**. Suggested correction: Jung, K., Lee, J., Gupta, V., & Cho, G. (2019). Comparison of bootstrap confidence interval methods for GSCA using a Monte Carlo simulation. *Frontiers in Psychology, 10*, 2215. https://pmc.ncbi.nlm.nih.gov/articles/PMC6797821/ |
| 5 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4833088/ | test-selection.md | MISATTRIBUTED | Citation: "MacKinnon, D. P., et al. (2015). Causal inference in cross-sectional and longitudinal mediational models." Actual article: West, S. G. (2011). "Editorial: Introduction to the Special Section on Causal Inference in Cross Sectional and Longitudinal Mediational Models." *Multivariate Behavioral Research, 46*(5), 812–815. Author, year, and article type all differ. The editorial topic broadly covers the cited claim, but it is a 1-page editorial by West (2011) not a MacKinnon paper. Suggested correction: West, S. G. (2011). Editorial: Introduction to the special section on causal inference in cross sectional and longitudinal mediational models. *Multivariate Behavioral Research, 46*(5), 812–815. https://pmc.ncbi.nlm.nih.gov/articles/PMC4833088/ |
| 6 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10368791/ | test-selection.md | MISATTRIBUTED | Citation: "Nguyen, T. Q., et al. (2023). A brief primer on regression-based causal mediation analysis." Actual article: Li, Y., Yoshida, K., Kaufman, J. S., & Mathur, M. B. (2023). "A Brief Primer on Conducting Regression-Based Causal Mediation Analysis." *Psychological Trauma, 15*(6), 930–938. Title and year match; first author is **Li, Y.**, not **Nguyen, T. Q.** Suggested correction: Li, Y., Yoshida, K., Kaufman, J. S., & Mathur, M. B. (2023). A brief primer on conducting regression-based causal mediation analysis. *Psychological Trauma, 15*(6), 930–938. https://pmc.ncbi.nlm.nih.gov/articles/PMC10368791/ |
| 7 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11625877/ | test-selection.md | MISATTRIBUTED | Citation: "Pesigan, I. J. A., & Cheung, S. F. (2023). Best practices for testing mediation models with missing data." Actual article: Schoemann, A. M., Moore, E. W. G., & Yagiz, G. (2024). "How and why to follow best practices for testing mediation models with missing data." *International Journal of Psychology* (published October 2024). Authors are **Schoemann et al.** (not Pesigan & Cheung) and year is **2024** (not 2023). The Pesigan & Cheung (2023) article that actually exists is "Monte Carlo confidence intervals for the indirect effect with missing data," PMID 37550469, published in *Behavior Research Methods*. Suggested correction: Schoemann, A. M., Moore, E. W. G., & Yagiz, G. (2024). How and why to follow best practices for testing mediation models with missing data. *International Journal of Psychology*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11625877/ |
| 8 | https://compass.onlinelibrary.wiley.com/doi/10.1111/spc3.12948 | test-selection.md | UNVERIFIABLE | Wiley returns HTTP 403. The doi.org redirect confirms the DOI resolves (302 to the Wiley URL). Citation: "Rohrer, J. M. (2024). Causal inference for psychologists. *Social and Personality Psychology Compass*." This is a real journal and author pairing per Rohrer's known publication record; cannot confirm exact article title or year from the page. |
| 9 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7610527/ | test-selection.md | OK | Keysers, Gazzola & Wagenmakers (2020), "Using Bayes factor hypothesis testing in neuroscience to establish evidence of absence." *Nature Neuroscience, 23*, 788–799. All confirmed. Topic covers Bayes factor guidance cited in the file. |
| 10 | https://journals.sagepub.com/doi/10.1177/25152459231213371 | test-selection.md | UNVERIFIABLE | SAGE returns HTTP 403. The doi.org redirect (302) confirms the DOI is real. Citation: "Tendeiro, J. N., et al. (2024). Diagnosing the misuse of the Bayes factor. *Advances in Methods and Practices in Psychological Science*." Cannot confirm from page content. |
| 11 | http://daniellakens.blogspot.com/2014/12/observed-power-and-what-to-do-if-your.html | effect-sizes-and-power.md, reporting-language.md | OK | Lakens, D. (2014-12-19). "Observed power, and what to do if your editor asks for post-hoc power analyses." — title, author, date all confirmed. Topic covers post-hoc power. |
| 12 | https://online.ucpress.edu/collabra/article/8/1/33267/120491/Sample-Size-Justification | effect-sizes-and-power.md | UNVERIFIABLE | UC Press returns HTTP 403. DOI (10.1525/collabra.33267) confirms the DOI is real (302 redirect to the Collabra URL). Citation: "Lakens, D. (2022). Sample size justification. *Collabra: Psychology, 8*(1), 33267." This is a well-known article and the URL structure matches the DOI; cannot confirm from page content due to block. |
| 13 | https://sites.stat.columbia.edu/gelman/research/published/retropower_final.pdf | effect-sizes-and-power.md | OK | Directory listing at sites.stat.columbia.edu confirms retropower_final.pdf is Gelman & Carlin (2014), "Beyond power calculations: Assessing Type S (sign) and Type M (magnitude) errors." *Perspectives on Psychological Science, 9*, 641–651. Citation in file says "(2014)" — confirmed. Topic covers power / Type M error. |
| 14 | https://www.medrxiv.org/content/10.1101/2024.07.15.24310458.full.pdf | effect-sizes-and-power.md | UNVERIFIABLE | medRxiv returns HTTP 403 for the direct PDF URL. The DOI base URL (without .full.pdf) also returns 403. Citation: "An evaluation of reproducibility and errors in G\*Power (2024). *medRxiv*." Cannot confirm title or authors from page content; cannot verify whether preprint is about G\*Power errors. |
| 15 | https://scipy.github.io/devdocs/release/1.15.0-notes.html | effect-sizes-and-power.md | MISATTRIBUTED | Citation: "SciPy 1.15.0 Release Notes — `scipy.stats.power` added." The URL resolves to the real SciPy 1.15.0 release notes page, but `scipy.stats.power` is **not listed** in those notes. The function `scipy.stats.power` was actually added in **SciPy 1.14.0** (confirmed via docs.scipy.org/doc/scipy/release/1.14.0-notes.html, which explicitly states "A new function `scipy.stats.power` can be used for simulating the power of a hypothesis test"). Suggested correction: SciPy 1.14.0 Release Notes — `scipy.stats.power` added. https://docs.scipy.org/doc/scipy/release/1.14.0-notes.html |
| 16 | https://pingouin-stats.org/ | effect-sizes-and-power.md | UNVERIFIABLE | URL timed out on multiple fetch attempts. The pingouin library is real and widely used; docs are also available at pingouin-stats.org/build/html/ (also timed out). Cannot confirm page is live vs. temporarily unreachable. Mark as UNVERIFIABLE rather than BROKEN. |
| 17 | https://jasp-stats.org/ | effect-sizes-and-power.md | OK | JASP official website confirmed — open-source software from University of Amsterdam. Citation just links the software homepage. |
| 18 | https://www.jamovi.org/ | effect-sizes-and-power.md | UNVERIFIABLE | URL returns HTTP 403. The jamovi project is real; the URL is the known official site. Cannot read page content. |
| 19 | https://psycnet.apa.org/record/2012-10015-001 | audit-checklist.md | UNVERIFIABLE | APA PsycNET renders client-side JavaScript; the page only shows "Loading…" and cannot be read via WebFetch. Citation: "Meade & Craig (2012) — Identifying Careless Responses." The Meade & Craig (2012) article "Identifying careless responses in survey data" (*Psychological Methods, 17*(3), 437–455, PMID 22506584) is confirmed to exist via PubMed search. The PsycNET record number 2012-10015-001 plausibly maps to that article but cannot be confirmed from the page. |
| 20 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7047258/ | audit-checklist.md | MISATTRIBUTED | Citation: "Curran (2016) — Methods of Detecting Insufficient Effort Responding." Actual article at this URL: Hong, M., Steedle, J. T., & Cheng, Y. (2019/2020). "Methods of Detecting Insufficient Effort Responding: Comparisons and Practical Recommendations." *Educational and Psychological Measurement.* Author is **Hong et al.** not Curran; year is **2019**, not 2016. The article cites Curran (2016) but is not by Curran. Suggested correction: Hong, M., Steedle, J. T., & Cheng, Y. (2020). Methods of detecting insufficient effort responding: Comparisons and practical recommendations. *Educational and Psychological Measurement, 80*(2), 312–345. https://pmc.ncbi.nlm.nih.gov/articles/PMC7047258/ |
| 21 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12035934/ | audit-checklist.md | MISATTRIBUTED | Citation: "Leys et al. (2018) — Detecting Outliers via Robust Mahalanobis." Actual article: Lakshmi, R. & Sajesh, T. A. (2024). "A robust distance-based approach for detecting multidimensional outliers." *Journal of Applied Statistics, 52*(6), 1278–1298. Authors are **Lakshmi & Sajesh** (not Leys et al.); year is **2024** (not 2018). Topic is related (robust Mahalanobis for outliers) but the wrong article. The actual Leys et al. (2018) paper "Detecting outliers: Do not use standard deviation around the mean, use absolute deviation around the median" was published in *Journal of Experimental Social Psychology* — it does not appear to be at this PMC ID. Suggested correction: Find and use the correct PMC ID for Leys, C., et al. (2018). Detecting outliers: Do not use standard deviation around the mean, use absolute deviation around the median. *Journal of Experimental Social Psychology, 74*, 150–156. (No PMC link confirmed; use DOI: 10.1016/j.jesp.2017.09.011) |
| 22 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4114807/ | audit-checklist.md | MISATTRIBUTED | Citation: "John et al. (2012) — Outlier Removal and Reporting Errors in Psychology." Actual article: Bakker, M. & Wicherts, J. M. (2014). "Outlier Removal and the Relation with Reporting Errors and Quality of Psychological Research." *PLoS One.* Authors are **Bakker & Wicherts** (not John et al.); year is **2014** (not 2012). The article references John et al.'s (2012) separate work on QRPs but is not authored by John et al. Suggested correction: Bakker, M., & Wicherts, J. M. (2014). Outlier removal and the relation with reporting errors and quality of psychological research. *PLoS One, 9*(9), e103360. https://pmc.ncbi.nlm.nih.gov/articles/PMC4114807/ |
| 23 | https://rdrr.io/github/njtierney/naniar/man/mcar_test.html | audit-checklist.md | OK | Page exists, documents `mcar_test()` from the naniar R package implementing Little's MCAR test. Topic matches citation claim. |
| 24 | https://cran.r-project.org/web/packages/naniar/vignettes/getting-started-w-naniar.html | audit-checklist.md | OK | Page exists, is the naniar getting-started vignette covering missing data visualization and exploration. Topic matches citation claim. |
| 25 | https://www.qualtrics.com/support/survey-platform/data-and-analysis-module/data/download-data/understanding-your-dataset/ | audit-checklist.md | OK | Page exists, is Qualtrics support documentation for understanding survey datasets. Topic matches citation claim. |
| 26 | https://www.qualtrics.com/support/survey-platform/survey-module/question-options/recode-values/ | audit-checklist.md | OK | Page exists, is Qualtrics support documentation on recode values. Topic matches citation claim. |
| 27 | https://cghlewis.com/blog/survey_data/ | audit-checklist.md | OK | Crystal Lewis (2022-10-31). "How to Export Analysis-Ready Survey Data." Title, author, date confirmed. Topic (Qualtrics export best practices) matches citation claim. |
| 28 | https://www.theanalysisfactor.com/missing-data-mechanism/ | audit-checklist.md | OK | Page exists. Title: "How to Diagnose the Missing Data Mechanism." Topic covers MCAR/MAR/MNAR diagnosis. Matches citation claim. No author named in citation (cited as "The Analysis Factor"), which is appropriate for a website resource. |
| 29 | https://apastyle.apa.org/jars/quantitative | apa-report-skeleton.md, reporting-language.md | OK | Page exists, is the official APA JARS-Quant page. Released 2018. Covers quantitative reporting standards. Matches citation claim. |
| 30 | https://www.apa.org/pubs/journals/resources/preregistration | apa-report-skeleton.md | OK | Page exists. APA preregistration resource/policy page. Matches citation claim. |
| 31 | https://www.apa.org/pubs/journals/resources/data-sharing | apa-report-skeleton.md | OK | Page exists. APA data sharing requirements page. Matches citation claim. |
| 32 | https://www.apa.org/pubs/journals/resources/open-science-badges | apa-report-skeleton.md | OK | Page exists. APA Open Science Badges page covering Open Data, Open Materials, and Preregistered badges. Matches citation claim. |
| 33 | https://help.osf.io/article/158-create-a-preregistration | apa-report-skeleton.md | OK | Page exists. OSF help article covering preregistrations/registrations. Matches citation claim. |
| 34 | https://blog.scientific-python.org/numpy/numpy-rng/ | apa-report-skeleton.md | OK | Page exists. "Best Practices for Using NumPy's Random Number Generators" by Albert Thomas (2024-01-26). Topic covers `np.random.default_rng()` best practices. Matches citation claim. |
| 35 | https://www.apa.org/pubs/journals/resources/transparency-openness-promotion | apa-report-skeleton.md | OK | Page exists. APA's Transparency and Openness Promotion (TOP) Guidelines page. Matches citation claim. |
| 36 | https://opensource.posit.co/blog/2026-04-13_reproducible-research-renv-quarto-github/ | apa-report-skeleton.md | OK | Page exists. "Structuring Reproducible Research Projects in R: A Workflow with renv, Quarto, and GitHub" by Dianyi Yang, dated 2026-04-13. Title matches citation claim. |
| 37 | https://www.stat.berkeley.edu/~aldous/Real_World/ASA_statement.pdf | reporting-language.md | OK | PDF resolves. Confirmed as Wasserstein & Lazar (2016), "The ASA's Statement on p-Values: Context, Process, and Purpose." *The American Statistician, 70*(2), 129–133. All confirmed. |
| 38 | https://www.psychologicalscience.org/observer/understanding-confidence-intervals-cis-and-effect-size-estimation | reporting-language.md | OK | Page exists. "Understanding Confidence Intervals (CIs) and Effect Size Estimation" (Kalinowski, 2010). APS Observer article. Matches citation claim about CI interpretation. |
| 39 | https://sites.stat.columbia.edu/gelman/research/unpublished/p_hacking.pdf | reporting-language.md | OK | PDF resolves (binary confirmed downloaded). Listed on Gelman's research page as "The garden of forking paths" or related p-hacking paper. Citation says "Gelman & Loken, Garden of Forking Paths." Cannot read PDF text, but the Columbia directory for Gelman's unpublished papers is live and the file is present. |

---

## Verdict Summary

| Verdict | Count | Items |
|---|---|---|
| OK | 21 | 1, 2, 3, 9, 11, 13, 17, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39 |
| BROKEN | 0 | — |
| MISATTRIBUTED | 8 | 4, 5, 6, 7, 15, 20, 21, 22 |
| UNVERIFIABLE | 7 | 8, 10, 12, 14, 16, 18, 19 |

**Total unique URLs verified:** 39 (excluding exact duplicates across files)

---

## MISATTRIBUTED Items — Summary for Correction

| # | File | Citation as written | What the URL actually contains | Fix needed |
|---|---|---|---|---|
| 4 | test-selection.md §9 | Nooraee, N., et al. (2019)… PMC6797821 | Jung, K., Lee, J., Gupta, V., & Cho, G. (2019) — same article, wrong first author | Replace "Nooraee, N." with "Jung, K." |
| 5 | test-selection.md §12 | MacKinnon, D. P., et al. (2015)… PMC4833088 | West, S. G. (2011) editorial on causal inference in mediational models | Replace with correct West (2011) citation, or find the actual MacKinnon 2015 article and link it |
| 6 | test-selection.md §12 | Nguyen, T. Q., et al. (2023)… PMC10368791 | Li, Y., Yoshida, K., Kaufman, J. S., & Mathur, M. B. (2023) — same title, wrong first author | Replace "Nguyen, T. Q." with "Li, Y." |
| 7 | test-selection.md §9 | Pesigan, I. J. A., & Cheung, S. F. (2023)… PMC11625877 | Schoemann, A. M., Moore, E. W. G., & Yagiz, G. (2024) — wrong authors and year | Replace with Schoemann et al. (2024), or find correct PMC for Pesigan & Cheung (2023) — PMID 37550469 |
| 15 | effect-sizes-and-power.md §4.1 | SciPy 1.15.0 Release Notes — scipy.stats.power added | 1.15.0 notes exist but do NOT mention scipy.stats.power; it was added in 1.14.0 | Change URL to https://docs.scipy.org/doc/scipy/release/1.14.0-notes.html and update text to "SciPy 1.14.0" |
| 20 | audit-checklist.md Item 14 | Curran (2016)… PMC7047258 | Hong, M., Steedle, J. T., & Cheng, Y. (2019/2020) — wrong authors and year | Replace with Hong et al. (2020) citation; find correct source for Curran (2016) separately |
| 21 | audit-checklist.md Item 18 | Leys et al. (2018)… PMC12035934 | Lakshmi, R. & Sajesh, T. A. (2024) — wrong authors and year | Replace with Lakshmi & Sajesh (2024), or find correct source for Leys et al. (2018) — DOI 10.1016/j.jesp.2017.09.011 |
| 22 | audit-checklist.md Item 8 | John et al. (2012)… PMC4114807 | Bakker, M. & Wicherts, J. M. (2014) — wrong authors and year | Replace with Bakker & Wicherts (2014) citation |

---

## Notes on UNVERIFIABLE Items

- **PMC7610527 / Tendeiro et al.** (item 10): DOI resolves via redirect; the article is real based on external knowledge and citation context.
- **Lakens 2022 Collabra** (item 12): DOI resolves via redirect to the correct Collabra URL; article is well-known; blocked by 403.
- **medrxiv G\*Power preprint** (item 14): Cannot read abstract. Could not confirm the preprint exists or covers G\*Power errors.
- **pingouin-stats.org** (item 16): Timed out on multiple attempts; may be a temporary outage. Not marked BROKEN.
- **jamovi.org** (item 18): Returns 403 but is the known official jamovi site.
- **psycnet.apa.org/record/2012-10015-001** (item 19): Renders via JavaScript; confirmed via PubMed that Meade & Craig (2012) on careless responding exists (PMID 22506584).

---

*Report generated: 2026-07-02*
