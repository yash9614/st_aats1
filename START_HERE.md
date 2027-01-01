# Start Here: A Guided Path Through This Repo

This repo is a large reference library: more than 100 notes, 13 rounds of interview questions and 33 code scripts. You do not need to read it from top to bottom. This page gives you a **short, ordered core track (36 hours, about 3 weeks at 12 hours a week)**, [compressed 2-, 4- and 8-week paths](#compressed-paths-2-4-or-8-weeks), tracks by goal, a list of what to skip for now, and a way to use the question banks without reading them linearly.

- Want the full, phase-by-phase map of every file? Use the [ROADMAP](ROADMAP.md). It stays the complete reference; this page is the short route through it.
- Want to check a claim against a textbook or paper? See [Sources and verification](SOURCES_AND_VERIFICATION.md).
- Want to apply the ideas end to end? See the [projects](projects/README.md).

## Pick your track

| Your goal | Track | Time |
|---|---|---|
| Learn the core properly, then apply it | [Core track](#core-track-36-hours-about-3-weeks) | 36 h, about 3 weeks |
| Interview in about two weeks | [2-week interview sprint](#track-a-2-week-interview-sprint-28-hours) | 28 h |
| About a month for a solid first pass | [4-week path](#4-week-path-40-hours) | 40 h |
| Two months for a thorough pass | [8-week path](#8-week-path-64-hours) | 64 h |
| Use statistics at work (analysis, experiments, forecasts) | [Practical / work track](#track-b-practical--work-track-32-hours) | 32 h |
| You know the basics and want a refresh | [Refresher](#track-c-refresher-8-hours) | 8 h |

## Compressed paths: 2, 4 or 8 weeks

Choose by the time you have. Each path lists the **minimum files** to read and a **minimum question set**, named by the sections of the [master Q&A index](INTERVIEW_QA_MASTER_INDEX.md#index-by-topic). The paths build on each other: the 4-week path extends the 2-week sprint, and the 8-week path extends the 4-week path.

| Time available | Path | Hours | Pace |
|---|---|---|---|
| 2 weeks | [2-week interview sprint](#2-week-interview-sprint-28-hours) | 28 | about 2 h/day |
| 4 weeks | [4-week path](#4-week-path-40-hours) | 40 | about 10 h/week |
| 8 weeks | [8-week path](#8-week-path-64-hours) | 64 | about 8 h/week |

The [36-hour core track](#core-track-36-hours-about-3-weeks) is the topic-by-topic version of roughly the 4-week path, for anyone who prefers stages to weeks.

### 2-week interview sprint (28 hours)

The day-by-day plan is in [Track A](#track-a-2-week-interview-sprint-28-hours) below. Minimum set:

**Minimum files**
- [Must-know concepts](MUST_KNOW_CONCEPTS.md)
- [Descriptive statistics extras](descriptive_statistics_extras.md)
- [Sampling, bootstrap, CLT and CIs](sampling_bootstrap_clt.md)
- [Hypothesis testing worked examples](hypothesis_testing_worked_examples.md)
- [Which test or method](which_test_or_method.md)
- [A/B testing](ab_testing.md) and [experiment design edge cases](experiment_design_edge_cases.md)
- [Correlation and regression](regression_correlation.md)
- [Canonical answers](INTERVIEW_QA_MASTER_INDEX.md#canonical-answers-high-frequency-core)
- [Project 1: A/B readout](projects/01_ab_test_srm_cuped/README.md)

**Minimum question set (about 70 questions)**

| Master-index section | Questions in section | Use |
|---|---|---|
| [Round 5: descriptive statistics](interview_qa_round5.md#descriptive-statistics) | 11 | all |
| [Round 5: probability and counting](interview_qa_round5.md#probability-and-counting) | 16 | first 8 |
| [Round 9: sampling, CLT, bootstrap and confidence intervals](interview_qa_distributions_and_applied_round9.md#c-sampling-clt-bootstrap--confidence-intervals-2026) | 7 | all |
| [Round 5: hypothesis testing](interview_qa_round5.md#hypothesis-testing) | 17 | all |
| [Round 5: experiments and A/B testing](interview_qa_round5.md#experiments-and-ab-testing) | 10 | all |
| [Round 5: regression and correlation](interview_qa_round5.md#regression-and-correlation) | 13 | all |
| [Experiment design edge cases: interview questions](experiment_design_edge_cases.md#interview-questions) | 10 | first 5 |

### 4-week path (40 hours)

For a solid first pass that includes applied work.

| Week | Focus | Minimum files | Hours | Running total |
|---|---|---|---|---|
| 1 | Describe data, probability, distributions | [Descriptive statistics and outliers](descriptive_statistics_outliers.md), [descriptive extras](descriptive_statistics_extras.md), [probability theory](probability_theory.md), [distributions: quick reference](distributions.md#quick-reference); run [code/01](code/01_eda_location_variability.py), [code/02](code/02_distributions.py) | 9 | 9 |
| 2 | Sampling, CIs, hypothesis tests | [Sampling, bootstrap, CLT and CIs](sampling_bootstrap_clt.md), [hypothesis testing worked examples](hypothesis_testing_worked_examples.md), [ANOVA, chi-square and resampling](anova_chi_square_nonparametric.md), [which test or method](which_test_or_method.md); run [code/03](code/03_bootstrap_ci_clt.py), [code/05](code/05_anova_chisquare_multiple_testing.py) | 11 | 20 |
| 3 | A/B testing, experiments, regression | [A/B testing](ab_testing.md), [production experimentation](production_experimentation.md) including the [CUPED worked example](production_experimentation.md#worked-example-cuped-small-case), [experiment edge cases](experiment_design_edge_cases.md), [correlation and regression](regression_correlation.md); [Project 1](projects/01_ab_test_srm_cuped/README.md) | 11 | 31 |
| 4 | Applied topics and interview practice | [Causal inference](causal_inference_practical.md) including the [DiD worked example](causal_inference_practical.md#worked-example-difference-in-differences-small-case), [time series fundamentals](time_series_fundamentals.md) including the [diagnostics worked example](time_series_fundamentals.md#worked-example-stationarity-diagnostics-acfpacf-ljungbox-and-arima-vs-a-baseline), [Project 4](projects/04_causal_diff_in_diff/README.md), [canonical answers](INTERVIEW_QA_MASTER_INDEX.md#canonical-answers-high-frequency-core), two [mocks](mock_interviews_30min.md) | 9 | 40 |
| | **Total** | | **40** | |

**Minimum question set (about 140 questions):** the 2-week set, plus:

| Master-index section | Questions in section |
|---|---|
| [Round 5: random variables and distributions](interview_qa_round5.md#random-variables-and-distributions) | 17 |
| [Round 5: sampling and estimation](interview_qa_round5.md#sampling-and-estimation) | 15 |
| [Round 6: experiments and A/B tests in practice](interview_qa_round6_practical.md#experiments-and-ab-tests-in-practice) | 16 |
| [Round 6: regression and causal questions in practice](interview_qa_round6_practical.md#regression-and-causal-questions-in-practice) | 11 |
| [Time-series basics Q&A](time_series_basics.md#interview-questions-with-worked-numbers) | 10 |

### 8-week path (64 hours)

For a thorough pass that also covers ML-adjacent statistics, coding and communication.

| Week | Focus | Minimum files | Hours | Running total |
|---|---|---|---|---|
| 1 | Describe data, probability | Week 1 of the 4-week path, plus [data types, sampling and missing data](data_types_sampling_missing_data.md) | 7 | 7 |
| 2 | Distributions and sampling | [Distributions](distributions.md), [sampling, bootstrap, CLT and CIs](sampling_bootstrap_clt.md); run [code/03](code/03_bootstrap_ci_clt.py) | 7 | 14 |
| 3 | Hypothesis testing | [Hypothesis testing worked examples](hypothesis_testing_worked_examples.md), [ANOVA, chi-square and resampling](anova_chi_square_nonparametric.md), [casebook tests](stats_casebook_worked_problems.md#t-tests-paired-and-welch) | 8 | 22 |
| 4 | A/B testing and production experiments | [A/B testing](ab_testing.md), [production experimentation](production_experimentation.md), [experiment edge cases](experiment_design_edge_cases.md); [Project 1](projects/01_ab_test_srm_cuped/README.md) and the [A/B case notebook](projects/notebooks/ab_test_full_case.ipynb) | 9 | 31 |
| 5 | Regression and drivers | [Correlation and regression](regression_correlation.md), [model evaluation metrics](model_evaluation_metrics.md); [Project 2](projects/02_regression_drivers/README.md) | 8 | 39 |
| 6 | Causal inference and time series | [Causal inference](causal_inference_practical.md) with both worked examples, [time series fundamentals](time_series_fundamentals.md) with the diagnostics example, [time-series basics](time_series_basics.md); [Project 4](projects/04_causal_diff_in_diff/README.md), [Project 3](projects/03_time_series_forecast/README.md), [causal notebook](projects/notebooks/observational_causal_case.ipynb) | 10 | 49 |
| 7 | Bayesian ideas, classification metrics, resampling | [Bayesian methods](bayesian_methods.md), [model evaluation: classification metrics](model_evaluation_metrics.md), [clustering](clustering_anomaly_detection.md); [Project 6](projects/06_bootstrap_permutation/README.md), [Project 5](projects/05_segmentation_validation/README.md) | 8 | 57 |
| 8 | Interview consolidation | [Canonical answers](INTERVIEW_QA_MASTER_INDEX.md#canonical-answers-high-frequency-core), [gotchas](INTERVIEW_GOTCHAS.md), [from-scratch coding](interview_coding_from_scratch.md), [SQL + statistics](sql_stats_interview_qa.md), [stakeholder scripts](stakeholder_communication_qa.md), all 4 [mocks](mock_interviews_30min.md) | 7 | 64 |
| | **Total** | | **64** | |

**Minimum question set (about 215 questions):** the 4-week set, plus:

| Master-index section | Questions in section |
|---|---|
| [Round 6: comparing groups and practical tests](interview_qa_round6_practical.md#comparing-groups-and-practical-tests) | 11 |
| [StrataScratch: advanced A/B testing and causal inference](stratascratch_stats_ab_causal.md#advanced-ab-testing-and-causal-inference) | 6 |
| [Round 5: Bayesian statistics](interview_qa_round5.md#bayesian-statistics) | 8 |
| [Round 6: model evaluation and classification in practice](interview_qa_round6_practical.md#model-evaluation-and-classification-in-practice) | 12 |
| [Round 5: time series and ML-adjacent statistics](interview_qa_round5.md#time-series-and-ml-adjacent-statistics) | 8 |
| [From-scratch interview problems](interview_coding_from_scratch.md#problems) | 9 |
| [SQL + statistics interview problems](sql_stats_interview_qa.md#problems) | 10 |
| [Stakeholder communication scripts](stakeholder_communication_qa.md#scripts) | 12 |

## Core track (36 hours, about 3 weeks)

Seven stages. Each stage lists what to read **in order**, what to run, and a checkpoint. Read only the files listed; everything else is reference material for later. Hours include reading, running the code and doing the checkpoint.

| Stage | Topic | Hours | Running total |
|---|---|---|---|
| 1 | Describe data, probability and distributions | 5 | 5 |
| 2 | Sampling, CLT, bootstrap and confidence intervals | 5 | 10 |
| 3 | Hypothesis testing and choosing a test | 6 | 16 |
| 4 | A/B testing and production experiments | 6 | 22 |
| 5 | Regression and correlation | 5 | 27 |
| 6 | Applied projects and causal thinking | 6 | 33 |
| 7 | Interview consolidation | 3 | 36 |
| | **Total** | **36** | |

### Stage 1 — Describe data, probability and distributions (5 h)

1. [Descriptive statistics and outliers](descriptive_statistics_outliers.md): center, spread and outlier rules.
2. [Descriptive statistics extras](descriptive_statistics_extras.md): choosing a center, five-number summary, skewness, covariance.
3. [Probability theory](probability_theory.md): addition, multiplication, conditional probability and [Bayes' theorem](probability_theory.md#bayes-theorem).
4. [Distributions](distributions.md): the [quick reference](distributions.md#quick-reference) and [choosing a distribution](distributions.md#choosing-a-distribution).
5. Run [code/01](code/01_eda_location_variability.py) and [code/02](code/02_distributions.py).

**Checkpoint.** Answer these without notes, then compare:
- [Round 5: descriptive statistics](interview_qa_round5.md#descriptive-statistics)
- [Complete Statistics Q&A: descriptive statistics and outliers (8–13)](interview_qa_complete_statistics.md#descriptive-statistics-and-outliers-813)
- [Round 5: probability and counting](interview_qa_round5.md#probability-and-counting)

Pass if you can choose and justify a center and spread for skewed data, compute IQR fences, and solve the rare-disease base-rate question.

### Stage 2 — Sampling, CLT, bootstrap and confidence intervals (5 h)

1. [Sampling, the bootstrap, the CLT and confidence intervals](sampling_bootstrap_clt.md), including the [CI walk-through](sampling_bootstrap_clt.md#confidence-interval-walk-through).
2. [Data types, sampling and missing data](data_types_sampling_missing_data.md): [sampling techniques](data_types_sampling_missing_data.md#4-sampling-techniques) and [missing data](data_types_sampling_missing_data.md#5-missing-data).
3. [Hypothesis testing worked examples: estimates](hypothesis_testing_worked_examples.md#estimates).
4. Run [code/03](code/03_bootstrap_ci_clt.py).

**Checkpoint.**
- [Round 9: sampling, CLT, bootstrap and confidence intervals (20–26)](interview_qa_distributions_and_applied_round9.md#c-sampling-clt-bootstrap--confidence-intervals-2026)
- [Canonical answer: confidence intervals](INTERVIEW_QA_MASTER_INDEX.md#4-confidence-intervals)

Pass if you can explain SD vs SE, say how the margin of error changes with $n$, and interpret a 95% CI without saying "95% probability the parameter is in this interval".

### Stage 3 — Hypothesis testing and choosing a test (6 h)

1. [Hypothesis testing worked examples](hypothesis_testing_worked_examples.md): the [z vs t decision tree](hypothesis_testing_worked_examples.md#z-test-or-t-test), worked z and t tests, [Type I and II errors](hypothesis_testing_worked_examples.md#type-i-and-type-ii-errors).
2. [ANOVA, chi-square, non-parametric and resampling tests](anova_chi_square_nonparametric.md).
3. [Which test or method do I use?](which_test_or_method.md): [comparing groups](which_test_or_method.md#4-comparing-groups-and-testing-claims-psds-ch-3).
4. [Casebook](stats_casebook_worked_problems.md): [confidence intervals](stats_casebook_worked_problems.md#confidence-intervals-z-and-t), [t-tests](stats_casebook_worked_problems.md#t-tests-paired-and-welch), [chi-square](stats_casebook_worked_problems.md#chi-square-goodness-of-fit-and-independence).
5. Run [code/04](code/04_permutation_test.py), [code/05](code/05_anova_chisquare_multiple_testing.py) and [code/12](code/12_z_t_tests_worked_examples.py).

**Checkpoint.**
- [Round 5: hypothesis testing](interview_qa_round5.md#hypothesis-testing)
- [Round 9: hypothesis testing, power, multiple testing and pitfalls (27–34)](interview_qa_distributions_and_applied_round9.md#d-hypothesis-testing-power-multiple-testing--pitfalls-2734)
- [Canonical answer: p-values](INTERVIEW_QA_MASTER_INDEX.md#2-p-values)

Pass if you can pick the right test for paired data, two independent groups, 3+ groups and a contingency table, and explain a p-value correctly.

### Stage 4 — A/B testing and production experiments (6 h)

1. [A/B testing](ab_testing.md): design, [sample size](ab_testing.md#sample-size--power-calculation), [CUPED](ab_testing.md#cuped-controlled-experiment-using-pre-experiment-data).
2. [Production experimentation](production_experimentation.md): [SRM](production_experimentation.md#sample-ratio-mismatch-srm), [peeking](production_experimentation.md#peeking-and-sequential-testing), [interference](production_experimentation.md#interference-and-network-effects).
3. [Experiment design edge cases](experiment_design_edge_cases.md): [SRM](experiment_design_edge_cases.md#4-sample-ratio-mismatch) and [CUPED](experiment_design_edge_cases.md#7-cuped-variance-reduction).
4. [Casebook: an end-to-end A/B case](stats_casebook_worked_problems.md#an-end-to-end-ab-case).
5. Run [code/06](code/06_power_sample_size_bandit.py).
6. Do [Project 1: A/B test readout with SRM and CUPED](projects/01_ab_test_srm_cuped/README.md).

**Checkpoint.**
- [Round 5: experiments and A/B testing](interview_qa_round5.md#experiments-and-ab-testing)
- [Experiment design edge cases: interview questions](experiment_design_edge_cases.md#interview-questions)
- [Canonical answer: A/B testing, power and MDE](INTERVIEW_QA_MASTER_INDEX.md#5-ab-testing-power-and-mde)

Pass if you can design an A/B test end to end, compute an SRM chi-square, and explain how CUPED reduces variance.

### Stage 5 — Regression and correlation (5 h)

1. [Correlation and regression](regression_correlation.md): [assumptions and checks](regression_correlation.md#assumptions-line-and-how-to-check-them), [coefficients](regression_correlation.md#interpreting-coefficients), [influence](regression_correlation.md#influence-diagnostics).
2. [Model evaluation metrics](model_evaluation_metrics.md): regression metrics, cross-validation, regularization.
3. [Inferential statistics: multicollinearity](inferential_statistics.md#multicollinearity).
4. Run [code/07](code/07_regression_diagnostics.py).
5. Do [Project 2: regression-driver analysis](projects/02_regression_drivers/README.md).

**Checkpoint.**
- [Round 5: regression and correlation](interview_qa_round5.md#regression-and-correlation)
- [Round 10: regression and assumptions](interview_qa_industry_round10.md#regression--assumptions)
- [Canonical answer: VIF and multicollinearity](INTERVIEW_QA_MASTER_INDEX.md#11-vif-and-multicollinearity)

Pass if you can list the LINE assumptions and how to check each, explain VIF, and interpret a coefficient with other predictors held constant.

### Stage 6 — Applied projects and causal thinking (6 h)

1. [Practical causal inference](causal_inference_practical.md): confounding, DAGs and the observational methods table.
2. [Time-series basics](time_series_basics.md): [stationarity](time_series_basics.md#2-stationarity), [walk-forward validation](time_series_basics.md#4-why-random-traintest-splits-leak), [baselines](time_series_basics.md#6-simple-production-baselines).
3. [Clustering and anomaly detection](clustering_anomaly_detection.md).
4. Do two more projects: [Project 4: difference-in-differences](projects/04_causal_diff_in_diff/README.md) and [Project 3: time-series forecast](projects/03_time_series_forecast/README.md). If your work is more about segmentation or resampling, swap in [Project 5](projects/05_segmentation_validation/README.md) or [Project 6](projects/06_bootstrap_permutation/README.md).

**Checkpoint.**
- [Master index: causal intuition](INTERVIEW_QA_MASTER_INDEX.md#causal-intuition)
- [Master index: time series](INTERVIEW_QA_MASTER_INDEX.md#time-series)
- [Round 6: regression and causal questions in practice](interview_qa_round6_practical.md#regression-and-causal-questions-in-practice)

Pass if you can state the parallel-trends assumption, explain why a random train/test split leaks in time series, and write a short stakeholder summary of one project.

### Stage 7 — Interview consolidation (3 h)

1. [Must-know concepts](MUST_KNOW_CONCEPTS.md).
2. [Canonical answers](INTERVIEW_QA_MASTER_INDEX.md#canonical-answers-high-frequency-core): the 12 most repeated questions.
3. [Interview gotchas](INTERVIEW_GOTCHAS.md).
4. [Stakeholder communication scripts](stakeholder_communication_qa.md).
5. One timed [30-minute mock interview](mock_interviews_30min.md).
6. Tick what you can do on the [industry readiness checklist](industry_readiness_checklist.md).

## Track A: 2-week interview sprint (28 hours)

For interview prep. It favours question practice and skips most projects except the A/B readout.

| Day | Focus | Read / do | Hours |
|---|---|---|---|
| 1–2 | Descriptive, probability, distributions | Core stages 1 reading; [must-know concepts](MUST_KNOW_CONCEPTS.md) | 4 |
| 3–4 | Sampling, CLT, CIs, hypothesis tests | Core stages 2–3 reading; [which test guide](which_test_or_method.md) | 5 |
| 5–6 | A/B testing and experiments | Core stage 4 reading; [Project 1](projects/01_ab_test_srm_cuped/README.md) | 5 |
| 7 | Regression | Core stage 5 reading (skip Project 2) | 3 |
| 8 | Causal, time series, communication | [Causal inference](causal_inference_practical.md), [time-series basics](time_series_basics.md), [stakeholder scripts](stakeholder_communication_qa.md) | 3 |
| 9–10 | Question practice by topic | [Master Q&A index](INTERVIEW_QA_MASTER_INDEX.md), topic by topic; [gotchas](INTERVIEW_GOTCHAS.md) | 4 |
| 11–12 | Coding and SQL | [From-scratch coding](interview_coding_from_scratch.md); [SQL + statistics](sql_stats_interview_qa.md) | 2 |
| 13–14 | Mocks | All 4 [30-minute mocks](mock_interviews_30min.md), then review misses | 2 |
| | **Total** | | **28** |

## Track B: practical / work track (32 hours)

For applying statistics on the job. It keeps the core ideas but spends more time on projects and communication.

| Step | Focus | Read / do | Hours |
|---|---|---|---|
| 1 | Describe data and uncertainty | Core stages 1–2 (shortened: skip counting and distribution details) | 6 |
| 2 | Testing and choosing methods | Core stage 3; [pitfalls](statistics_pitfalls.md) | 4 |
| 3 | Experiments in production | Core stage 4 reading; [Project 1](projects/01_ab_test_srm_cuped/README.md) | 6 |
| 4 | Regression drivers | Core stage 5 reading; [Project 2](projects/02_regression_drivers/README.md) | 5 |
| 5 | Causal analysis | [Causal inference](causal_inference_practical.md); [Project 4](projects/04_causal_diff_in_diff/README.md) | 4 |
| 6 | Forecasting and segmentation | [Time-series basics](time_series_basics.md); [Project 3](projects/03_time_series_forecast/README.md); [Project 5](projects/05_segmentation_validation/README.md) | 5 |
| 7 | Communicating results | [Communicating uncertainty](communicating_uncertainty.md); [stakeholder scripts](stakeholder_communication_qa.md); write up one project with the template | 2 |
| | **Total** | | **32** |

## Track C: refresher (8 hours)

| Step | Do | Hours |
|---|---|---|
| 1 | [Must-know concepts](MUST_KNOW_CONCEPTS.md) and [formulas cheatsheet](formulas_cheatsheet.md) | 1.5 |
| 2 | [Which test or method](which_test_or_method.md) and [pitfalls](statistics_pitfalls.md) | 1.5 |
| 3 | [Canonical answers](INTERVIEW_QA_MASTER_INDEX.md#canonical-answers-high-frequency-core) and [gotchas](INTERVIEW_GOTCHAS.md) | 1.5 |
| 4 | [Production experimentation](production_experimentation.md) and [experiment edge cases](experiment_design_edge_cases.md) | 1.5 |
| 5 | One project, e.g. [Project 1](projects/01_ab_test_srm_cuped/README.md) or [Project 6](projects/06_bootstrap_permutation/README.md) | 2 |
| | **Total** | **8** |

## Skip for now

These are valuable, but they add volume without changing what you can do at the core level. Come back when a job, interview or project needs them.

- **Math foundations** ([math_foundations.md](math_foundations.md)): useful for ML interviews that ask for derivations; not needed for the core track.
- **Classification, statistical ML and unsupervised depth** (ROADMAP Phases 10–12, [model evaluation](model_evaluation_metrics.md), [clustering](clustering_anomaly_detection.md)): study after the core track, or alongside an ML repo.
- **GLMs, mixed models and survival** ([glm_and_advanced_regression.md](glm_and_advanced_regression.md)): only if your work needs count, grouped or time-to-event data.
- **Bayesian depth** ([bayesian_intuition.md](bayesian_intuition.md), [bayesian_methods.md](bayesian_methods.md)): learn the prior/posterior idea and credible vs confidence intervals; leave hierarchical models and MCMC for later.
- **Extra rounds of questions** (rounds 7–13 additions, Codebasics exercise pages, OCR notes): use them only through the master index when a topic needs more practice.
- **Repeated worked examples** across rounds: do one worked example per idea, not all of them.

## How to use the Q&A banks without reading them linearly

The banks hold hundreds of questions across many files. Treat them as a practice pool, not a book.

1. **Go by topic, not by round.** Open the [master Q&A index](INTERVIEW_QA_MASTER_INDEX.md#index-by-topic), pick the topic of the stage you just finished, and answer 5–10 questions from the linked sections.
2. **Answer before reading.** Say or write your answer in 30–60 seconds, then compare. Mark misses.
3. **Mix types.** Each stage checkpoint above already picks a conceptual, a numerical and an interpretation question set.
4. **Revisit misses only.** Keep a short list of missed questions and redo them two or three days later.
5. **Use flashcards for recall**, not first learning: the flashcard sections in [round 4](interview_qa_book_round4.md#flashcards), [round 5](interview_qa_round5.md#flashcards) and [round 6](interview_qa_round6_practical.md#flashcards).
6. **Finish with mocks**, not with more banks: the [30-minute mocks](mock_interviews_30min.md).

## How this page relates to the ROADMAP

- The [ROADMAP](ROADMAP.md) covers Phases 0–13 in full, including math foundations, classification, ML and unsupervised learning. At its own pace of about 1 hour a day, its phase estimates add up to roughly 80–98 hours before the ongoing interview phase.
- This page is a shorter route: it covers the statistics core, experiments, regression and applied projects in 36 hours, and leaves the ML-heavy phases and extra question rounds for later.
- Use this page to decide **what to do next**; use the ROADMAP when you want **everything on a topic**.
