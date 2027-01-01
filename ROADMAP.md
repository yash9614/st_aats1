# Statistics for Data Science — Roadmap

A phased learning path through this repo. Each phase lists what to learn, which repo files to read, the matching chapter of *Practical Statistics for Data Scientists* (2nd ed., abbreviated **PSDS**), the related Krish Naik lecture PDFs in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) or [/ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML), runnable code, and a checkpoint for testing yourself. Round 3 adds worked problems from the [Krish Naik "Complete Statistics" folder](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics) (marked **KN-CS**) and PSDS deep dives. Round 4 adds more from the book: [revision points](docs/pdf_notes/practical_statistics_for_data_scientists/revision_points.md), [book sections in depth](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md), [worked examples](worked_examples_book_round4.md), the [decision guide](which_test_or_method.md) and [pitfalls](statistics_pitfalls.md).

> Time estimates assume about 1 hour a day. Short on time? Do the **Must-know** items first ([MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md)).
>
> **Last updated 2027-01-01:** see the [changelog](CHANGELOG.md). **Short on time? Start with [START_HERE.md](START_HERE.md)**, which offers 2-, 4- and 8-week paths, a 36-hour core track and tracks by goal. This ROADMAP is the complete map. Its phase estimates for Phases 0–12 add up to about 80–98 days at 1 hour a day (roughly 80–98 hours), before the ongoing interview phase; START_HERE covers the statistics core, experiments, regression and applied [projects](projects/README.md) in 36 hours and leaves the rest for later.

```mermaid
flowchart TD
    P0[Phase 0: Math foundations] --> P1[Phase 1: Descriptive statistics and EDA]
    P1 --> P2[Phase 2: Probability]
    P2 --> P3[Phase 3: Distributions]
    P3 --> P4[Phase 4: Sampling, CLT, bootstrap]
    P4 --> P5[Phase 5: Estimation and confidence intervals]
    P5 --> P6[Phase 6: Hypothesis testing]
    P6 --> P7[Phase 7: A/B testing and experiments]
    P6 --> P8[Phase 8: Regression and correlation]
    P2 --> P9[Phase 9: Bayesian methods]
    P7 --> P9
    P8 --> P10[Phase 10: Classification and model evaluation]
    P10 --> P11[Phase 11: Statistical ML]
    P11 --> P12[Phase 12: Unsupervised learning and anomaly detection]
    P12 --> P13[Phase 13: Interview prep]
    P9 --> P13
```

| Phase | Topic | Time | PSDS chapter |
|-------|-------|------|--------------|
| 0 | Math foundations | 3–5 days | — |
| 1 | Descriptive statistics and EDA | 1 week | Ch 1 |
| 2 | Probability | 1 week | Ch 1 (expected value) |
| 3 | Distributions | 1 week | Ch 2 |
| 4 | Sampling, CLT, bootstrap | 1 week | Ch 2 |
| 5 | Estimation and CIs | 3–4 days | Ch 2 |
| 6 | Hypothesis testing | 1–2 weeks | Ch 3 |
| 7 | A/B testing and experiments | 1 week | Ch 3 |
| 8 | Regression and correlation | 1–2 weeks | Ch 4 |
| 9 | Bayesian methods | 4–5 days | Ch 3 (bandits), Ch 5 (naive Bayes) |
| 10 | Classification and model evaluation | 1 week | Ch 5 |
| 11 | Statistical ML | 1 week | Ch 6 |
| 12 | Unsupervised learning and anomaly detection | 1 week | Ch 7 |
| 13 | Interview prep | Ongoing | All |

---

## Phase 0 — Math foundations

- [ ] **Progress:** Phase 0 complete
- **Learn:** vectors, dot products and projections, matrices, eigenvalues and eigenvectors, derivatives, the chain rule, gradient descent, the OLS derivation.
- **Read:** [math_foundations.md](math_foundations.md)
- **Krish Naik PDFs:** `1-Introduction To Linear algebra`, `3-Vectors`, `15-Vector Length`, `15.1-Projection`, `8to9-Matrix`, `19-eigen Vector`, `1-4 derivatives`, `10-12 Chain rule`
- **Code:** [code/16_ols_gradient_descent_pca_math.py](code/16_ols_gradient_descent_pca_math.py)
- **Worked numbers (round 7):** [worked examples from the Stats notes](math_foundations.md#worked-examples-from-the-stats-notes-round-7) (code [25](code/25_stats_math_worked_examples.py))
- **Checkpoint:** derive $\hat b_1$ for simple regression, and explain why PCA uses the eigenvectors of the covariance matrix.

## Phase 1 — Descriptive statistics and EDA

- [ ] **Progress:** Phase 1 complete
- **Learn:** data types and measurement scales (NOIR); mean, median, mode, trimmed mean, weighted median; coefficient of variation; kurtosis; outlier masking; range, variance, SD, IQR, MAD; percentiles and the five-number summary; histograms, KDE, boxplots; skewness; covariance and correlation.
- **Read:**
  - [descriptive_statistics_outliers.md](descriptive_statistics_outliers.md)
  - [descriptive_statistics_extras.md](descriptive_statistics_extras.md)
  - [PSDS Ch 1](docs/pdf_notes/practical_statistics_for_data_scientists/ch01_exploratory_data_analysis.md)
  - [codebasics_key_takeaways.md](codebasics_key_takeaways.md)
  - [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md) (sections 1–3, 5)
- **Practice:**
  - [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md) (descriptive cases, outlier masking, Simpson's paradox)
  - [codebasics_climate_stability_analysis.md](codebasics_climate_stability_analysis.md)
  - [codebasics_sports_league_outliers.md](codebasics_sports_league_outliers.md)
  - [codebasics_workhours_outliers.md](codebasics_workhours_outliers.md)
  - [codebasics_pandas_exercise_solutions.md](codebasics_pandas_exercise_solutions.md)
- **Krish Naik PDFs:** `1-6-Stats`, `1-Measure Of Central Tendency`, `2-Measure Of Dispersion`, `5-Percentiles And Quartiles`, `6-5 number summary`, `7-Histogram And skewness`, `8-Correlation And Coefficient`
- **KN-CS:** `stats1.pdf` (data and variable types, mean vs median with an outlier), `Stats_Practicals.ipynb` (z-score vs IQR outliers), the descriptive section of `Final Stats Intrerview Q&A.pdf`
- **Round 4:** [book sections §1: exploratory graphics](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#1-exploratory-graphics); [worked examples](worked_examples_book_round4.md) 1–6 (location, variability, bins, correlation, expected value, contingency tables)
- **Code:** [01](code/01_eda_location_variability.py), [11](code/11_descriptive_five_number_skew.py), [18](code/18_descriptive_casebook_outliers.py), [20](code/20_worked_examples_descriptive.py)
- **Checkpoint:** given a skewed dataset, choose and justify a center and spread, and find its outliers with the IQR fences.

## Phase 2 — Probability

- [ ] **Progress:** Phase 2 complete
- **Learn:** the addition and multiplication rules, conditional probability, independence vs mutually exclusive events, total probability, Bayes' theorem, random variables, expected value and variance, counting.
- **Read:** [probability_theory.md](probability_theory.md), [concepts_notes.md](concepts_notes.md) (Bayes for rare events, dice-game EV)
- **Krish Naik PDFs:** `13-Probability Addition rule`, `14-Probability Multiplication Rule`, `4-Random variable`, `8.0-Bayes theorem`
- **Checkpoint:** solve the base-rate (rare-disease test) question without notes.

## Phase 3 — Distributions

- [ ] **Progress:** Phase 3 complete
- **Learn:** PMF, PDF and CDF; Bernoulli, binomial, Poisson, discrete and continuous uniform, normal and the z-score, the empirical rule, log-normal, power law and Pareto, t, chi-square, F, exponential, Weibull; QQ-plots; transformations (log, Box-Cox, Yeo-Johnson).
- **Read:** [distributions.md](distributions.md), [krish_naik_stats_extracted_notes.md](krish_naik_stats_extracted_notes.md), [codebasics_distributions_outliers_zscore.md](codebasics_distributions_outliers_zscore.md)
- **PSDS:** [Ch 2](docs/pdf_notes/practical_statistics_for_data_scientists/ch02_data_and_sampling_distributions.md) (section 6)
- **Krish Naik PDFs:** `2-finalpdf,pmf,cdf`, `3-Bernoulli`, `4-Binomial`, `5-Poisson`, `6-Normal`, `7-Standard Normal And Z score`, `8-Uniform`, `9-Log Normal`, `10-Power Law`, `11-Pareto`
- **Round 4:** [worked examples](worked_examples_book_round4.md) 9–10 and 12 (binomial, Poisson, exponential, Weibull, long tails, CLT)
- **Code:** [02](code/02_distributions.py), [13](code/13_distributions_transformations.py), [20](code/20_worked_examples_descriptive.py)
- **Checkpoint:** pick the right distribution for five real scenarios, and explain why the PDF is the slope of the CDF.

## Phase 4 — Sampling, CLT and bootstrap

- [ ] **Progress:** Phase 4 complete
- **Learn:** random, stratified, systematic and cluster sampling, sample bias and selection bias, the vast search effect and target shuffling, regression to the mean, sampling distributions, the CLT, standard error, the bootstrap.
- **Read:** [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md), [inferential_statistics.md](inferential_statistics.md) (CLT, bias), [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md) (section 4), [PSDS deep dives](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md)
- **PSDS:** [Ch 2](docs/pdf_notes/practical_statistics_for_data_scientists/ch02_data_and_sampling_distributions.md)
- **Krish Naik PDFs:** `12-Central Limit Theorem`
- **Round 4:** [worked examples](worked_examples_book_round4.md) 7–8 and 11 (bootstrap median CI, SE vs sample size, non-response bias)
- **Code:** [03](code/03_bootstrap_ci_clt.py), [19](code/19_book_gap_simulations.py), [20](code/20_worked_examples_descriptive.py)
- **Checkpoint:** explain the difference between SD and SE, and bootstrap a CI for a median.

## Phase 5 — Estimation and confidence intervals

- [ ] **Progress:** Phase 5 complete
- **Learn:** point vs interval estimates, z and t intervals, intervals for proportions, how sample size changes the margin of error, interpreting a CI correctly.
- **Read:** [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md), [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md) (estimates), [codebasics_confidence_interval_exercise.md](codebasics_confidence_interval_exercise.md), [casebook CIs](stats_casebook_worked_problems.md#confidence-intervals-z-and-t)
- **Krish Naik PDFs:** `13-Estimates`; **KN-CS:** `stats4.pdf` and `stats5.pdf` (z and t intervals for the exam-score example)
- **Round 4:** [worked examples](worked_examples_book_round4.md) 7 (bootstrap CI)
- **Code:** [17](code/17_casebook_inferential_tests.py) (section 2), [20](code/20_worked_examples_descriptive.py)
- **Checkpoint:** compute 90%, 95% and 99% CIs by hand and explain why they get wider.

## Phase 6 — Hypothesis testing

- [ ] **Progress:** Phase 6 complete
- **Learn:** $H_0$ and $H_1$, one- vs two-tailed tests, p-values, alpha, Type I and II errors, power; z vs t; one-sample, paired and Welch t-tests; the one-proportion z-test; chi-square (goodness of fit, independence, Yates vs Fisher); ANOVA (one-way by hand, Tukey HSD, repeated measures, two-way); permutation and rank tests; multiple testing.
- **Read:**
  - [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md)
  - [inferential_statistics.md](inferential_statistics.md)
  - [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md)
- **Practice:**
  - [codebasics_ztest_hypothesis_testing.md](codebasics_ztest_hypothesis_testing.md)
  - [codebasics_pvalue_hypothesis_testing.md](codebasics_pvalue_hypothesis_testing.md)
  - [codebasics_ttest_chisquared.md](codebasics_ttest_chisquared.md)
  - [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md) (z, proportion, t, chi-square and ANOVA cases, plus corrections to the source)
- **PSDS:** [Ch 3](docs/pdf_notes/practical_statistics_for_data_scientists/ch03_experiments_and_significance_testing.md)
- **Krish Naik PDFs:** `1.0-Hypothesis Testing And Mechanism`, `2.0-P value`, `3-Z test`, `4.0-student t distribution`, `6.0-ztestvsttest`, `7.0-type1 and type 2 error`
- **KN-CS:** `stats2.pdf`–`stats5.pdf` (testing recipe, court analogy, z/proportion tests, chi-square GOF, ANOVA types), `Hypothesis_Testing.ipynb` (tips chi-square, t-tests, iris ANOVA)
- **Round 4:** [exhaustive permutation tests](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#11-exhaustive-permutation-tests); [worked examples](worked_examples_book_round4.md) 15–19; [decision guide §4](which_test_or_method.md#4-comparing-groups-and-testing-claims-psds-ch-3)
- **Code:** [04](code/04_permutation_test.py), [05](code/05_anova_chisquare_multiple_testing.py), [12](code/12_z_t_tests_worked_examples.py), [17](code/17_casebook_inferential_tests.py), [21](code/21_worked_examples_inference.py)
- **Checkpoint:** pick and run the right test for six scenarios, and explain a p-value without the common mistakes.

## Phase 7 — A/B testing and experiments

- [ ] **Progress:** Phase 7 complete
- **Learn:** control groups, randomization, metric choice, power and sample size, SRM, CUPED, network effects, multi-arm bandits.
- **Read:** [ab_testing.md](ab_testing.md), [codebasics_ab_design_comparison.md](codebasics_ab_design_comparison.md), [concepts_notes.md](concepts_notes.md) (bucketing, Poisson rates)
- **PSDS:** [Ch 3](docs/pdf_notes/practical_statistics_for_data_scientists/ch03_experiments_and_significance_testing.md) (sections 1, 10, 11)
- **Practice:** [the end-to-end A/B case](stats_casebook_worked_problems.md#an-end-to-end-ab-case) (Welch t on engagement, Fisher on conversions)
- **Round 4:** [worked examples](worked_examples_book_round4.md) 13–14 (A/B proportions, sample size)
- **Code:** [06](code/06_power_sample_size_bandit.py), [17](code/17_casebook_inferential_tests.py) (section 11), [21](code/21_worked_examples_inference.py)
- **Checkpoint:** design an A/B test end to end: hypothesis, metric, sample size, analysis plan, pitfalls.

## Phase 8 — Regression and correlation

- [ ] **Progress:** Phase 8 complete
- **Learn:**
  - Simple and multiple OLS
  - LINE assumptions and diagnostics: leverage, Cook's distance, VIF, heteroskedasticity
  - Dummy coding and interactions
  - CI vs prediction interval
  - Polynomials, splines, GAMs
  - Ridge, lasso, elastic net
- **Read:** [regression_correlation.md](regression_correlation.md), [model_evaluation_metrics.md](model_evaluation_metrics.md) (regression metrics)
- **PSDS:** [Ch 4](docs/pdf_notes/practical_statistics_for_data_scientists/ch04_regression_and_prediction.md)
- **Krish Naik PDFs:** `6-Multiple Linear Regression`, plus [ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML) `1-Simple Linear Regression`, `linearregressionOLS`, `Ridge,Lasso And Elasticnet`, `9-Polynomialregression`
- **Round 4:** [prediction vs explanation, stepwise, weighted regression, factors with many levels](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#2-prediction-versus-explanation); [worked examples](worked_examples_book_round4.md) 20–24
- **Code:** [07](code/07_regression_diagnostics.py), [14](code/14_model_evaluation_cv_regularization.py), [16](code/16_ols_gradient_descent_pca_math.py), [21](code/21_worked_examples_inference.py)
- **Checkpoint:** interpret a coefficient whose sign looks wrong, and choose between ridge and lasso.

## Phase 9 — Bayesian methods

- [ ] **Progress:** Phase 9 complete
- **Learn:** prior, likelihood and posterior; Beta-Binomial models; credible vs confidence intervals; Bayesian A/B testing; Thompson sampling; naive Bayes variants (Gaussian, Bernoulli, multinomial).
- **Read:** [bayesian_methods.md](bayesian_methods.md)
- **PSDS:** Ch 3 bandits, [Ch 5](docs/pdf_notes/practical_statistics_for_data_scientists/ch05_classification.md) naive Bayes
- **Krish Naik PDFs:** `8.0-Bayes theorem`, plus ML `1.0-Naive Bayes Classifier` and `2.0-Variants of Naive Bayes`
- **Checkpoint:** compute $P(B > A)$ from two Beta posteriors.

## Phase 10 — Classification and model evaluation

- [ ] **Progress:** Phase 10 complete
- **Learn:** logistic regression and odds ratios; LDA; the confusion matrix; precision, recall, F1 and F-beta; ROC/AUC; lift; imbalanced data; cross-validation types; the bias-variance trade-off.
- **Read:** [model_evaluation_metrics.md](model_evaluation_metrics.md)
- **PSDS:** [Ch 5](docs/pdf_notes/practical_statistics_for_data_scientists/ch05_classification.md)
- **Krish Naik PDFs:** `7-Performance Metrics`, `8-Overfitting And Underfitting`, plus ML `5-Logistic Regression`, `5.3-Performance Metrics`, `Types Of Cross Validation`
- **Round 4:** [logistic regression as a GLM; lift, gains and uplift](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#6-logistic-regression-as-a-glm); [worked examples](worked_examples_book_round4.md) 25–29
- **Code:** [08](code/08_classification_metrics.py), [14](code/14_model_evaluation_cv_regularization.py), [22](code/22_worked_examples_ml_unsupervised.py)
- **Checkpoint:** choose a metric and a cutoff for fraud detection vs spam filtering.

## Phase 11 — Statistical ML

- [ ] **Progress:** Phase 11 complete
- **Learn:** KNN and scaling, decision trees (Gini and entropy, pruning), bagging and random forests (OOB, importance), boosting (AdaBoost, gradient boosting, XGBoost).
- **PSDS:** [Ch 6](docs/pdf_notes/practical_statistics_for_data_scientists/ch06_statistical_machine_learning.md)
- **Krish Naik:** ML notebooks for KNN, decision trees, random forest, AdaBoost, gradient boosting and XGBoost
- **Round 4:** [distance metrics; variable importance](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#8-distance-metrics); [worked examples](worked_examples_book_round4.md) 30–31
- **Code:** [09](code/09_knn_trees_ensembles.py), [22](code/22_worked_examples_ml_unsupervised.py)
- **Checkpoint:** explain why random forests reduce variance and boosting reduces bias.

## Phase 12 — Unsupervised learning and anomaly detection

- [ ] **Progress:** Phase 12 complete
- **Learn:** PCA; K-means (elbow, silhouette); hierarchical clustering (linkages); DBSCAN (core, border and noise points); Gaussian mixtures (BIC); Gower distance; Isolation Forest.
- **Read:** [clustering_anomaly_detection.md](clustering_anomaly_detection.md)
- **PSDS:** [Ch 7](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md)
- **Krish Naik PDFs:** `PCA`, plus ML `Kmeans clustering`, `Hierarichal Clustering`, `DBCAN`, `silhoutteclustering`, `1.0-Anomaly Detection Isolation Forest`
- **Round 4:** [correspondence analysis](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#10-correspondence-analysis); [worked examples](worked_examples_book_round4.md) 32–35
- **Code:** [10](code/10_pca_clustering.py), [15](code/15_clustering_anomaly_detection.py), [22](code/22_worked_examples_ml_unsupervised.py)
- **Checkpoint:** say when DBSCAN beats K-means, and compute a silhouette value by hand.

## Phase 13 — Interview prep

- [ ] **Progress:** Phase 13 complete
1. [MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md): one-line definitions to recall quickly.
2. [formulas_cheatsheet.md](formulas_cheatsheet.md): formulas.
3. Conceptual Q&A:
   - [statistics_interview_questions.md](statistics_interview_questions.md) → [answers](statistics_interview_answers.md)
   - [codebasics_statistics_interview_questions.md](codebasics_statistics_interview_questions.md) → [answers](codebasics_statistics_interview_answers.md)
   - [PSDS interview Q&A (50)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md)
   - [interview_qa_extended.md](interview_qa_extended.md) (45 more)
   - [interview_qa_complete_statistics.md](interview_qa_complete_statistics.md) (38 more, round 3)
   - [PSDS glossary](docs/pdf_notes/practical_statistics_for_data_scientists/glossary.md): synonyms across statistics and ML vocabulary
   - [interview_qa_book_round4.md](interview_qa_book_round4.md) (80 more from the book, round 4, plus 92 flashcards)
   - [interview_qa_round5.md](interview_qa_round5.md) (123 more statistics questions by topic and difficulty, round 5, plus 70 flashcards)
   - [interview_qa_round6_practical.md](interview_qa_round6_practical.md) (104 practical statistics questions by topic and difficulty, round 6, plus 58 flashcards)
   - [practical_concepts_and_numbers_round6.md](practical_concepts_and_numbers_round6.md) (practical concepts with worked numbers, round 6)
6. Revise with the [revision points](docs/pdf_notes/practical_statistics_for_data_scientists/revision_points.md), check yourself against the [pitfalls list](statistics_pitfalls.md), and use the [decision guide](which_test_or_method.md) to practise choosing methods.
4. Coding: [practical_interview_questions.md](practical_interview_questions.md) → [solutions](practical_interview_solutions.md).
5. Run every script in [code/](code/README.md) and change the inputs to predict the outputs before you run them.

---

**See also:** [README](README.md) · [Materials index](statistics_materials_index.md) · [Book chapter notes](docs/pdf_notes/practical_statistics_for_data_scientists/README.md) · [Krish Naik notes index](krish_naik_stats_notes_index.md) · [Decision guide](which_test_or_method.md) · [Pitfalls](statistics_pitfalls.md)

## Round 8 additions (deeper pass over Nrish_Karik_SataDience/Stats)

- [Distributions in depth](distributions.md#round-8-fuller-treatment-of-each-distribution-nrish_karik_satadiencestats): Bernoulli, standardization, uniform, log-normal, power law and Pareto, QQ-plots (code [26](code/26_round8_distributions_inference.py))
- [CLT simulation and confidence-interval walk-through](sampling_bootstrap_clt.md#round-8-clt-simulation-and-a-confidence-interval-walk-through)
- [p-value coin example, Type II error numbers, test decision table](hypothesis_testing_worked_examples.md#round-8-p-value-with-a-coin-type-ii-error-numbers-and-a-test-decision-table)
- [Bayes worked problems](probability_theory.md#round-8-conditional-probability-and-bayes-worked-problems) (code [27](code/27_round8_bayes_tests_pca.py))
- [Spearman rank correlation worked](descriptive_statistics_extras.md#round-8-range-spearman-rank-correlation-worked-and-common-mistakes)
- [PCA computed by hand](math_foundations.md#round-8-pca-computed-by-hand-on-a-tiny-dataset)
- [Multiple linear regression worked](regression_correlation.md#round-8-multiple-linear-regression-worked)
- [Train/validation/test split and diagnosing fit](model_evaluation_metrics.md#round-8-train-validation-and-test-split-and-diagnosing-fit-from-train-vs-test-scores)
- Coverage map: [round 8 review](krish_naik_stats_notes_index.md#round-8-review-of-the-stats-folder)

## Round 9 additions (practical distribution examples & interview Q&A)

- [Practical examples on probability distributions (14 scenarios)](distributions_practical_examples.md): Normal relief times, Binomial vs Poisson vs Normal factory defects (+ Chi-square GOF), zero sales in 200 clicks, Geometric/Negative Binomial, Hypergeometric vs Binomial, Exponential memorylessness & SciPy pitfall, Gamma, Weibull, Rule of Three, Log-Normal/Box-Cox/Yeo-Johnson transforms, Beta updating, Student's t heavy tails, Chi-square variance CI & Iris ANOVA, and normality testing traps (code [28](code/28_round9_practical_distributions.py))
- [Statistics interview questions, round 9 (45 Q&As)](interview_qa_distributions_and_applied_round9.md) (answer checks: code [29](code/29_round9_interview_checks.py))

## Round 12 additions (statistics questions from a 2020 interview compilation)

- [Statistics interview questions, round 12 (29 Q&As)](interview_qa_round12_pdf_compilation.md) (answer checks: code [30](code/30_round12_pdf_interview_checks.py))

## Round 13 additions (statistics questions from scanned handwritten probability notes)

- [Statistics interview questions, round 13 (52 Q&As)](interview_qa_round13_scanned_probability_notes.md) (answer checks: code [31](code/31_round13_scanned_notes_checks.py))

## Progress checklist (review feedback additions)

Tick a phase above when you can pass its checkpoint. Then work through the interview-readiness and gap modules added after the review feedback:

- [ ] [Master Q&A index and canonical answers](INTERVIEW_QA_MASTER_INDEX.md): find questions by topic and memorise the 12 canonical answers
- [ ] [Glossary](GLOSSARY.md): look up unfamiliar terms while studying
- [ ] [Interview gotchas](INTERVIEW_GOTCHAS.md): review the common traps
- [ ] [From-scratch coding problems](interview_coding_from_scratch.md): implement all 9 problems, then run [code/32](code/32_from_scratch_interview_checks.py)
- [ ] [Visual diagrams guide](VISUAL_DIAGRAMS_GUIDE.md): redraw the 5 diagrams from memory
- [ ] [Time-series basics](time_series_basics.md): answer the 10 Q&As, then run [code/33](code/33_time_series_basics.py)
- [ ] [SQL + statistics problems](sql_stats_interview_qa.md): write the 10 queries before reading the answers
- [ ] [Experiment design edge cases](experiment_design_edge_cases.md): answer the 10 product-analytics questions
- [ ] [Stakeholder communication scripts](stakeholder_communication_qa.md): say all 12 scripts out loud
- [ ] [30-minute mock interviews](mock_interviews_30min.md): complete all 4 mocks under time
