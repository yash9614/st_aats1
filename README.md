# Statistics Materials (st_aats1)

A focused repository of statistics notes, formulas, practical code patterns, and interview questions (conceptual + coding-style with solutions), aligned with high-priority StrataScratch and FAANG-style topics.

> **Last updated: 2027-01-01. What's new:** compressed 2-, 4- and 8-week paths, worked examples for DiD, matching/IPW, CUPED, SRM and time-series diagnostics, two executed case notebooks, six more decision-flow diagrams, and a [changelog](CHANGELOG.md).

> **New here? Start with [START_HERE.md](START_HERE.md).** Choose a path by the time you have: **[2 weeks](START_HERE.md#2-week-interview-sprint-28-hours) (28 h)**, **[4 weeks](START_HERE.md#4-week-path-40-hours) (40 h)** or **[8 weeks](START_HERE.md#8-week-path-64-hours) (64 h)**. It also gives a 36-hour core track (about 3 weeks) that links the exact files and sections in order, plus a practical/work track and an 8-hour refresher, with checkpoints and a "skip for now" list. The full phase-by-phase map remains the [ROADMAP](ROADMAP.md). For applied practice, see the [projects](projects/README.md); to check claims against textbooks and papers, see [Sources and verification](SOURCES_AND_VERIFICATION.md).

## Contents

| File | Description |
|------|-------------|
| [START_HERE.md](START_HERE.md) | **Short guided path: 2-, 4- and 8-week compressed paths, 36-hour core track, tracks by goal, checkpoints, skip-for-now list** |
| [CHANGELOG.md](CHANGELOG.md) | **History of rounds and pull requests, newest first** |
| [projects/notebooks/](projects/notebooks/README.md) | **Two executed case notebooks on simulated data: a full A/B analysis and an observational causal sketch** |
| [projects/](projects/README.md) | **Six end-to-end applied projects (A/B with SRM and CUPED, regression drivers, forecasting, difference-in-differences, segmentation, bootstrap/permutation), each with a runnable script and recorded output** |
| [SOURCES_AND_VERIFICATION.md](SOURCES_AND_VERIFICATION.md) | **Primary references by content area, and a log of spot-checked claims** |
| [ROADMAP.md](ROADMAP.md) | **Phased learning path (Phase 0–13), with a Mermaid roadmap linking every file, book chapter, Krish Naik PDF and script** |
| [MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md) | 72 must-know concepts in one or two lines each, with a concept mind map |
| [industry_readiness_checklist.md](industry_readiness_checklist.md) | **Checklist of topics expected in DS interviews and product analytics work (core + Round 11 gaps)** |
| [descriptive_statistics_extras.md](descriptive_statistics_extras.md) | Descriptive vs inferential, choosing a center, five-number summary and fences, skewness, covariance (worked examples) |
| [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md) | Point vs interval estimates, z vs t decision tree, worked z, t and paired tests, Type I/II errors |
| [model_evaluation_metrics.md](model_evaluation_metrics.md) | MAE/MSE/RMSE/R²/adjusted R², precision/recall/F-beta, cross-validation types, bias-variance, ridge/lasso/elastic net |
| [clustering_anomaly_detection.md](clustering_anomaly_detection.md) | K-means vs hierarchical vs DBSCAN vs GMM, silhouette formula, Isolation Forest |
| [math_foundations.md](math_foundations.md) | Vectors, projections, matrices, eigenvectors, PCA geometry, derivatives, chain rule, OLS derivation, gradient descent |
| [interview_qa_extended.md](interview_qa_extended.md) | 45 more interview Q&As on the round-2 topics |
| [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md) | **Round 3:** worked problems with checked answers: descriptive cases, outlier masking, z and t CIs, z/proportion/t tests, chi-square (GOF, independence, Yates), ANOVA by hand plus Tukey, regression, an end-to-end A/B case, Simpson's paradox, corrections to the source |
| [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md) | **Round 3:** variable types, NOIR measurement scales, sampling techniques with simulated SEs, MCAR/MAR/MNAR and imputation, parametric vs non-parametric, CV vs bootstrap, Spearman |
| [interview_qa_complete_statistics.md](interview_qa_complete_statistics.md) | **Round 3:** 38 new interview Q&As (no repeats of the other banks) |
| [interview_qa_book_round4.md](interview_qa_book_round4.md) | **Round 4:** 80 book-based interview Q&As (30 conceptual, 20 scenario, 15 interpret-this-result, 15 short calculation) plus 92 flashcards |
| [interview_qa_round5.md](interview_qa_round5.md) | **Round 5:** 123 more statistics interview Q&As by topic and difficulty (conceptual, compare, scenario, interpret, numerical, true/false, coding) plus 70 new flashcards |
| [interview_qa_round6_practical.md](interview_qa_round6_practical.md) | **Round 6:** 104 practical statistics questions by topic and difficulty, mostly applied and numerical, plus 58 flashcards |
| [interview_qa_industry_round10.md](interview_qa_industry_round10.md) | **Round 10:** Industry-relevant statistics interview questions (regression assumptions, metrics, CV, bias-variance, clustering, anomaly detection, production) |
| [causal_inference_practical.md](causal_inference_practical.md) | **Round 11:** Practical causal inference (confounding, DAGs, DiD, propensity scores, RDD, selection bias) |
| [time_series_fundamentals.md](time_series_fundamentals.md) | **Round 11:** Time series fundamentals (stationarity, seasonality, ACF, ARIMA/ETS, time-series CV, backtesting) |
| [glm_and_advanced_regression.md](glm_and_advanced_regression.md) | **Round 11:** GLMs, Poisson/NB, zero-inflated, mixed-effects, survival, AIC/BIC |
| [bayesian_intuition.md](bayesian_intuition.md) | **Round 11:** Bayesian intuition (prior/posterior, credible intervals, hierarchical models, MCMC) |
| [production_experimentation.md](production_experimentation.md) | **Round 11:** Production experimentation (metrics, SRM, peeking, interference, CUPED, novelty effects) |
| [communicating_uncertainty.md](communicating_uncertainty.md) | **Round 11:** Communicating statistical results to non-technical stakeholders |
| [interview_qa_round12_pdf_compilation.md](interview_qa_round12_pdf_compilation.md) | **Round 12:** 29 statistics interview Q&As distilled from a 2020 data science interview compilation (probability puzzles, sampling designs and bias, inference corrections, regression interpretation, outliers and missing data, experiments), with corrections to the source and a coverage map (code [30](code/30_round12_pdf_interview_checks.py)) |
| [interview_qa_round13_scanned_probability_notes.md](interview_qa_round13_scanned_probability_notes.md) | **Round 13:** 52 statistics Q&As distilled from a scanned set of handwritten probability notes (counting, conditional probability and Bayes, expectation, distributions, covariance, conditional expectation, waiting times), with corrections to the handwritten solutions and a page-by-page coverage map (code [31](code/31_round13_scanned_notes_checks.py)) |
| [practical_concepts_and_numbers_round6.md](practical_concepts_and_numbers_round6.md) | **Round 6:** 20 practical concepts with worked numbers (survey design, ratio metrics, multiple testing, kappa, MCC, calibration, forecasting, Kaplan–Meier and more) |
| [worked_examples_book_round4.md](worked_examples_book_round4.md) | **Round 4:** 35 worked numerical examples across book chapters 1–7, with steps shown |
| [which_test_or_method.md](which_test_or_method.md) | **Round 4:** decision guide: which test, model or clustering method to use, with tables and flowcharts |
| [statistics_pitfalls.md](statistics_pitfalls.md) | **Round 4:** 55 common statistical pitfalls, each with symptom, cause, fix and link |
| [formulas_cheatsheet.md](formulas_cheatsheet.md) | Quick-reference formulas (now including the book's regression, classification, ML and clustering formulas) |
| [descriptive_statistics_outliers.md](descriptive_statistics_outliers.md) | Center, spread, normal distribution, outlier detection |
| [probability_theory.md](probability_theory.md) | Probability basics, addition/multiplication rules, conditional probability, Bayes’ theorem, total probability, expected value and variance, counting |
| [inferential_statistics.md](inferential_statistics.md) | CLT, confidence intervals, hypothesis testing, multicollinearity, A/B tests, bias |
| [ab_testing.md](ab_testing.md) | Dedicated A/B testing guide (design, production model versions, network effects, trustworthiness) |
| [concepts_notes.md](concepts_notes.md) | Short notes on bucketing, Bayes rare events, dice-game EV, RDD, exact binomial test, Poisson rates, recommendation systems, MapReduce |
| [practical_python_examples.md](practical_python_examples.md) | Runnable numpy patterns |
| [codebasics_key_takeaways.md](codebasics_key_takeaways.md) | Official Codebasics key takeaways |
| [codebasics_statistics_interview_questions.md](codebasics_statistics_interview_questions.md) | Codebasics math & stats interview questions (Beginner + Intermediate + Advanced) |
| [codebasics_statistics_interview_answers.md](codebasics_statistics_interview_answers.md) | Detailed answers to the Codebasics statistics interview questions |
| [codebasics_pandas_exercise_solutions.md](codebasics_pandas_exercise_solutions.md) | Codebasics chapter 3 Pandas exercise solutions (data cleaning patterns) |
| [codebasics_climate_stability_analysis.md](codebasics_climate_stability_analysis.md) | Climate stability analysis using standard deviation (investment decision) |
| [codebasics_distributions_outliers_zscore.md](codebasics_distributions_outliers_zscore.md) | Normal distribution, outlier detection, z-score, and standard normal distribution solutions |
| [codebasics_sports_league_outliers.md](codebasics_sports_league_outliers.md) | Sports league outliers detection using ±3σ rule (age & player rating) |
| [codebasics_workhours_outliers.md](codebasics_workhours_outliers.md) | Employees work hours outliers detection and removal using z-scores |
| [codebasics_confidence_interval_exercise.md](codebasics_confidence_interval_exercise.md) | Retail sales confidence interval exercise (60%, 82%, 98% CIs) |
| [codebasics_ztest_hypothesis_testing.md](codebasics_ztest_hypothesis_testing.md) | Z-test hypothesis testing exercise (cost reduction, one-tailed) |
| [codebasics_pvalue_hypothesis_testing.md](codebasics_pvalue_hypothesis_testing.md) | P-value hypothesis testing (marketing campaign sales increase) |
| [codebasics_ab_design_comparison.md](codebasics_ab_design_comparison.md) | A/B website design comparison using two-sample Z-test |
| [codebasics_ttest_chisquared.md](codebasics_ttest_chisquared.md) | One-sample t-test and chi-squared tests (goodness of fit & independence) |
| [krish_naik_stats_notes_index.md](krish_naik_stats_notes_index.md) | Structured index of Krish Naik / Codebasics-style stats PDF notes |
| [krish_naik_stats_extracted_notes.md](krish_naik_stats_extracted_notes.md) | OCR-extracted key concepts from Krish Naik stats PDFs (CLT, Normal, Hypothesis Testing, P-value, Z-score) |
| [statistics_interview_questions.md](statistics_interview_questions.md) | High-priority conceptual interview questions |
| [statistics_interview_answers.md](statistics_interview_answers.md) | Concise answers to the conceptual questions |
| [practical_interview_questions.md](practical_interview_questions.md) | Coding-style questions |
| [practical_interview_solutions.md](practical_interview_solutions.md) | Working Python solutions with notes |
| [distributions.md](distributions.md) | Probability distributions: binomial, Poisson, normal, t, chi-square, F, exponential, Weibull (PSDS Ch 2) |
| [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md) | Sampling and bias, sampling distributions, CLT, standard error, bootstrap, confidence intervals (PSDS Ch 2) |
| [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md) | ANOVA, chi-square, Fisher's exact, permutation and rank-based tests, multiple testing (PSDS Ch 3) |
| [regression_correlation.md](regression_correlation.md) | Correlation, OLS, diagnostics, CI vs prediction intervals, splines (PSDS Ch 4) |
| [bayesian_methods.md](bayesian_methods.md) | Bayesian updating, Beta-Binomial A/B tests, Thompson sampling, naive Bayes (PSDS Ch 3 and 5) |
| [docs/pdf_notes/practical_statistics_for_data_scientists/](docs/pdf_notes/practical_statistics_for_data_scientists/README.md) | **Chapter notes for *Practical Statistics for Data Scientists*, 2nd ed. (all 7 chapters), 50 interview Q&As, a 196-term [glossary](docs/pdf_notes/practical_statistics_for_data_scientists/glossary.md) and [deep dives](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md), plus round-4 [book sections in depth](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md) and [revision points](docs/pdf_notes/practical_statistics_for_data_scientists/revision_points.md)** |
| [code/](code/README.md) | 34 runnable Python scripts: 01–10 follow the book chapters, 11–16 cover the round-2 topics, 17–19 cover the round-3 casebook and book deep dives, 20–22 reproduce the round-4 worked examples, 23 checks the round-5 numerical answers, 24 checks the round-6 numerical answers, 25 checks the round-7 worked examples from the Stats notes, 26–27 check the round-8 additions, and 28–29 check the round-9 practical distribution examples and interview Q&As , and 34 checks the worked examples for DiD, matching/IPW, CUPED, SRM and time-series diagnostics (see [requirements.txt](requirements.txt)) |
| [statistics_materials_index.md](statistics_materials_index.md) | Index of notes and topics |

## Suggested Learning Path

> **Start with [START_HERE.md](START_HERE.md)** for the short guided path. For the full map, follow the phased **[ROADMAP](ROADMAP.md)** (Phase 0 math → Phase 13 interview prep). For quick revision, use **[MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md)** and the **[Industry Readiness Checklist](industry_readiness_checklist.md)**. The numbered list below is the original order.

1. [Codebasics Key Takeaways](codebasics_key_takeaways.md) — foundations
2. [Descriptive Statistics & Outliers](descriptive_statistics_outliers.md) + [Formulas Cheatsheet](formulas_cheatsheet.md)
3. [Probability Theory](probability_theory.md)
4. [Krish Naik Stats Notes Index](krish_naik_stats_notes_index.md) + [Extracted Notes](krish_naik_stats_extracted_notes.md)
5. [Inferential Statistics](inferential_statistics.md) (CLT, CIs, p-values, multicollinearity)
6. [A/B Testing](ab_testing.md) + [Concepts Notes](concepts_notes.md)
7. [Practical Python Examples](practical_python_examples.md)
8. [Codebasics Pandas Exercise Solutions](codebasics_pandas_exercise_solutions.md)
9. [Codebasics Climate Stability Analysis](codebasics_climate_stability_analysis.md)
10. [Codebasics Distributions, Outliers & Z-Score](codebasics_distributions_outliers_zscore.md)
11. [Codebasics Sports League Outliers](codebasics_sports_league_outliers.md)
12. [Codebasics Work Hours Outliers](codebasics_workhours_outliers.md)
13. [Codebasics Confidence Interval Exercise](codebasics_confidence_interval_exercise.md)
14. [Codebasics Z-Test Hypothesis Testing](codebasics_ztest_hypothesis_testing.md)
15. [Codebasics P-Value Hypothesis Testing](codebasics_pvalue_hypothesis_testing.md)
16. [Codebasics A/B Design Comparison](codebasics_ab_design_comparison.md)
17. [Codebasics T-Test & Chi-Squared](codebasics_ttest_chisquared.md)
18. [Conceptual Interview Questions](statistics_interview_questions.md) → [Answers](statistics_interview_answers.md)
19. [Codebasics Statistics Interview Questions](codebasics_statistics_interview_questions.md) → [Answers](codebasics_statistics_interview_answers.md)
20. [Practical / Coding Interview Questions](practical_interview_questions.md) → [Solutions](practical_interview_solutions.md)

### Practical Statistics for Data Scientists track (book: 2nd ed., O'Reilly 2020)

21. [Book chapter index](docs/pdf_notes/practical_statistics_for_data_scientists/README.md): start here
22. [Ch 1 EDA](docs/pdf_notes/practical_statistics_for_data_scientists/ch01_exploratory_data_analysis.md) → [Ch 2 Sampling](docs/pdf_notes/practical_statistics_for_data_scientists/ch02_data_and_sampling_distributions.md) + [Distributions](distributions.md) + [Sampling, Bootstrap and CLT](sampling_bootstrap_clt.md)
23. [Ch 3 Experiments and Significance Testing](docs/pdf_notes/practical_statistics_for_data_scientists/ch03_experiments_and_significance_testing.md) + [ANOVA, Chi-square and Non-parametric](anova_chi_square_nonparametric.md) + [Bayesian Methods](bayesian_methods.md)
24. [Ch 4 Regression](docs/pdf_notes/practical_statistics_for_data_scientists/ch04_regression_and_prediction.md) + [Correlation and Regression](regression_correlation.md)
25. [Ch 5 Classification](docs/pdf_notes/practical_statistics_for_data_scientists/ch05_classification.md) → [Ch 6 Statistical ML](docs/pdf_notes/practical_statistics_for_data_scientists/ch06_statistical_machine_learning.md) → [Ch 7 Unsupervised](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md)
26. [Book interview Q&A (50)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md), and run the [code/](code/README.md) scripts

### Round 2 additions (from the Krish Naik notes in Nrish_Karik_SataDience)

27. [Math foundations](math_foundations.md) → [Descriptive extras](descriptive_statistics_extras.md) → [Hypothesis testing worked examples](hypothesis_testing_worked_examples.md)
28. [Model evaluation and regularization](model_evaluation_metrics.md) → [Clustering and anomaly detection](clustering_anomaly_detection.md)
29. [Extended interview Q&A (45)](interview_qa_extended.md) and [Must-know concepts](MUST_KNOW_CONCEPTS.md)

### Round 3 additions (Krish Naik "Complete Statistics" folder + book deep dives)

30. [Data types, scales, sampling and missing data](data_types_sampling_missing_data.md)
31. [Statistics casebook: worked problems with checked answers](stats_casebook_worked_problems.md) (code [17](code/17_casebook_inferential_tests.py), [18](code/18_descriptive_casebook_outliers.py))
32. [PSDS deep dives](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md) (code [19](code/19_book_gap_simulations.py)) and the [PSDS glossary](docs/pdf_notes/practical_statistics_for_data_scientists/glossary.md)
33. [Interview Q&A: Complete Statistics (38)](interview_qa_complete_statistics.md)

### Round 4 additions (more from *Practical Statistics for Data Scientists*)

34. [Revision points per chapter](docs/pdf_notes/practical_statistics_for_data_scientists/revision_points.md) → [Book sections in depth](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md)
35. [Worked numerical examples (35)](worked_examples_book_round4.md) (code [20](code/20_worked_examples_descriptive.py), [21](code/21_worked_examples_inference.py), [22](code/22_worked_examples_ml_unsupervised.py))
36. [Which test or method do I use?](which_test_or_method.md) → [Statistical pitfalls (55)](statistics_pitfalls.md)
37. [Interview Q&A from the book, round 4 (80) and flashcards (92)](interview_qa_book_round4.md)

### Round 5 additions (more statistics questions)

38. [Statistics interview questions, round 5 (123) and flashcards (70)](interview_qa_round5.md) (answer checks: code [23](code/23_round5_answer_checks.py))

### Round 6 additions (practical questions, concepts and numbers)

39. [Practical concepts and worked numbers, round 6 (20 topics)](practical_concepts_and_numbers_round6.md) → [Practical statistics questions, round 6 (104) and flashcards (58)](interview_qa_round6_practical.md) (answer checks: code [24](code/24_round6_answer_checks.py))

### Round 7 additions (worked examples from Nrish_Karik_SataDience/Stats)

40. [Math foundations: worked examples from the Stats notes](math_foundations.md#worked-examples-from-the-stats-notes-round-7) → [Probability card examples](probability_theory.md#worked-card-examples-for-the-addition-and-multiplication-rules-round-7) → [Binomial and Poisson examples](distributions.md#worked-poisson-and-binomial-examples-round-7) → [Adjusted R² example](model_evaluation_metrics.md) (number checks: code [25](code/25_stats_math_worked_examples.py); coverage map: [Krish Naik notes index](krish_naik_stats_notes_index.md#round-7-review-of-the-stats-folder))

### Round 8 additions (deeper pass over Nrish_Karik_SataDience/Stats)

41. [Distributions in depth: Bernoulli, z-scores, uniform, log-normal, power law, Pareto, QQ-plots](distributions.md#round-8-fuller-treatment-of-each-distribution-nrish_karik_satadiencestats) → [CLT simulation and confidence-interval walk-through](sampling_bootstrap_clt.md#round-8-clt-simulation-and-a-confidence-interval-walk-through) → [p-value coin example, Type II errors, z vs t vs chi-square vs ANOVA table](hypothesis_testing_worked_examples.md#round-8-p-value-with-a-coin-type-ii-error-numbers-and-a-test-decision-table) → [Bayes worked problems](probability_theory.md#round-8-conditional-probability-and-bayes-worked-problems) (number checks: code [26](code/26_round8_distributions_inference.py))
42. [Spearman worked and descriptive mistakes](descriptive_statistics_extras.md#round-8-range-spearman-rank-correlation-worked-and-common-mistakes) → [PCA computed by hand](math_foundations.md#round-8-pca-computed-by-hand-on-a-tiny-dataset) → [Multiple linear regression worked](regression_correlation.md#round-8-multiple-linear-regression-worked) → [Train/validation/test and diagnosing fit](model_evaluation_metrics.md#round-8-train-validation-and-test-split-and-diagnosing-fit-from-train-vs-test-scores) (number checks: code [27](code/27_round8_bayes_tests_pca.py); coverage map: [Krish Naik notes index](krish_naik_stats_notes_index.md#round-8-review-of-the-stats-folder))

### Round 9 additions (practical distribution examples & interview Q&A from Complete Statistics + PSDS)

43. [Practical examples on probability distributions (14 worked scenarios + goodness-of-fit suite)](distributions_practical_examples.md) → [Statistics interview questions: distributions, inference & applied scenarios (45 Q&As)](interview_qa_distributions_and_applied_round9.md) (number checks: code [28](code/28_round9_practical_distributions.py) and [29](code/29_round9_interview_checks.py))

### Round 10 additions (industry-relevant questions from Nrish_Karik_SataDience/ML)

44. [Industry-relevant statistics interview questions (Round 10)](interview_qa_industry_round10.md) — regression assumptions, regularization, metrics for imbalance, bias-variance, cross-validation strategies, clustering, anomaly detection, and production pitfalls

### Round 11 additions (industry gaps identified in review)

45. [Practical causal inference](causal_inference_practical.md) → [Time series fundamentals](time_series_fundamentals.md) → [GLMs and advanced regression](glm_and_advanced_regression.md) → [Bayesian intuition](bayesian_intuition.md) → [Production experimentation](production_experimentation.md) → [Communicating uncertainty](communicating_uncertainty.md)

46. [Industry readiness checklist](industry_readiness_checklist.md) — use this after the ROADMAP to self-assess

```mermaid
flowchart LR
    A[Descriptive + Probability] --> B[Distributions + Sampling / Bootstrap / CLT]
    B --> C[Hypothesis tests, A/B, ANOVA, Chi-square]
    C --> D[Regression + Correlation]
    D --> E[Classification]
    E --> F[Statistical ML: KNN, trees, RF, boosting]
    F --> G[Unsupervised: PCA, clustering]
    C --> H[Bayesian methods + bandits]
    C --> I[Causal inference + Production experiments]
    D --> J[Time series + GLMs]
```

## High-Priority Topics Covered

- Central Limit Theorem
- p-values, Type I/II errors, power
- Confidence intervals and sample-size scaling
- Multicollinearity and VIF
- Outlier detection (Z-score, IQR, MAD)
- A/B testing design, analysis, network effects, CUPED, SRM, deterministic bucketing
- Relative lift confidence intervals
- Exact binomial test and two-proportion z-test
- Comparing two Poisson rates
- Bayes’ rule for rare-event detectors
- Expected value of sequential decision problems
- Regression discontinuity designs
- Recommendation system design
- MapReduce join + top-N
- Numerically stable online statistics (Welford)
- Weighted least squares, ridge regression, OLS with standard errors
- Bootstrap, permutation tests, rank-based (non-parametric) tests
- Probability distributions (binomial, Poisson, exponential, Weibull, t, chi-square, F)
- ANOVA (one-way, two-way, permutation), Fisher's exact test, multiple-testing corrections (Bonferroni, Holm, FDR)
- Power and sample size, multi-arm bandits (epsilon-greedy, Thompson sampling)
- Causal inference basics (confounding, DiD, propensity scores, selection bias)
- Time series fundamentals (stationarity, seasonality, forecasting validation)
- GLMs and advanced regression (Poisson, negative binomial, mixed-effects, survival)
- Bayesian intuition and hierarchical models
- Production experimentation (SRM, peeking, interference, metric design)
- Communicating uncertainty to non-technical stakeholders

## Sources

- StrataScratch statistics and probability interview materials
- Codebasics Math & Stats takeaway PDFs
- Krish Naik / related stats lecture notes (see index + extracted notes)
- Practical coding-style statistics interview questions
- Industry DS/ML practice (regression diagnostics, evaluation, production A/B, causal inference)

Related NLP notes: [yash9614/grnd_a](https://github.com/yash9614/grnd_a)

---

**Last updated**: January 2027

### Round 12 additions (statistics questions from a 2020 data science interview compilation)

47. [Statistics interview questions, round 12 (29 Q&As)](interview_qa_round12_pdf_compilation.md) — probability puzzles (shooting stars, die to 1–7, two children, double-headed coin), sampling designs and bias types, p-values, confidence intervals, Type I/II errors and power, regression interpretation and assumptions, VIF, CLT, outliers and missing data, and choosing a test for a coupon experiment (number checks: code [30](code/30_round12_pdf_interview_checks.py))

### Round 13 additions (statistics questions from scanned handwritten probability notes)

48. [Statistics interview questions, round 13 (52 Q&As)](interview_qa_round13_scanned_probability_notes.md) — counting (LCM pairs, derangements, stars and bars, inclusion-exclusion, circular arrangements), conditional probability and Bayes, expectation by indicators (quiz show, buses, married couples, coupons), joint densities, uniform, Poisson, hypergeometric, normal and exponential problems, covariance and conditional expectation, and waiting-time problems solved by conditioning (miner, prisoner, rat, coin and die patterns) (number checks: code [31](code/31_round13_scanned_notes_checks.py))

### Review feedback additions (interview consolidation, coding, visuals, mocks and gaps)

49. [Master interview Q&A index and canonical answers](INTERVIEW_QA_MASTER_INDEX.md) — every Q&A bank organised by topic with section links, question counts and type tags, plus 12 canonical answers for the most repeated questions. All existing Q&A files are unchanged.
50. [Glossary](GLOSSARY.md) — searchable A–Z glossary of core terms with topic tags and links to the notes.
51. [Interview gotchas](INTERVIEW_GOTCHAS.md) — Simpson's paradox, paired vs two-sample tests and grain, interaction terms, p-value fallacies, peeking and multiple testing, common biases, log back-transformation, zero-inflated metrics.
52. [From-scratch coding interview problems](interview_coding_from_scratch.md) — 9 implementations without `scipy.stats` (permutation tests, bootstrap CIs, OLS, Welch and two-proportion tests, classification metrics and ROC-AUC, weighted statistics, IQR flags, SRM), checked by code [32](code/32_from_scratch_interview_checks.py).
53. [Visual diagrams guide](VISUAL_DIAGRAMS_GUIDE.md) — Mermaid diagrams for sampling designs, bias–variance diagnosis, ROC vs precision-recall, hierarchical clustering dendrograms and linkage, and experiment interference/peeking checks.
54. [30-minute mock interviews](mock_interviews_30min.md) — 4 timed mocks (product analytics and A/B testing; inference and regression; SQL + statistics; ML metrics, time series and communication) with answer keys.
55. [Time-series basics](time_series_basics.md) — trend, seasonality, stationarity, ACF/PACF, walk-forward validation, forecasting metrics and baselines, with 10 Q&As checked by code [33](code/33_time_series_basics.py). Builds on [time_series_fundamentals.md](time_series_fundamentals.md).
56. [SQL + statistics interview problems](sql_stats_interview_qa.md) — 10 problems combining queries with statistical reasoning (retention, Simpson's paradox, SRM, grain, NULLs, percentiles, rolling windows, funnels).
57. [Experiment design edge cases](experiment_design_edge_cases.md) — SUTVA, marketplace interference, novelty and primacy, SRM, sequential testing, guardrails and CUPED, with 10 Q&As.
58. [Stakeholder communication scripts](stakeholder_communication_qa.md) — 12 plain-English explanations for non-technical stakeholders, each with "what NOT to say".

**Progress tracking:** [ROADMAP.md](ROADMAP.md) now has a `- [ ]` checkbox under each phase (Phase 0–13) and a [progress checklist](ROADMAP.md#progress-checklist-review-feedback-additions) for the modules above.
