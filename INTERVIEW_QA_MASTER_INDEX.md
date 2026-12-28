# Master Interview Q&A Index and Canonical Answers

One searchable map of every interview Q&A bank in this repo, grouped by topic, plus one gold-standard answer for each high-frequency question. The original banks are **unchanged** and remain the place to drill; this file only points to them.

**How to use it**

1. Pick a topic below and open the linked sections.
2. Before reading an answer, say your own answer out loud in 30–60 seconds.
3. For the most repeated questions, compare yourself with the [canonical answers](#canonical-answers-high-frequency-core).
4. For timed practice, use the [30-minute mock interviews](mock_interviews_30min.md). For traps, use the [gotchas list](INTERVIEW_GOTCHAS.md).

**Tags:** [Conceptual] explain an idea · [Numerical] compute a number · [Coding] write code · [SQL] write a query · [Case] open-ended scenario or interpretation.

## Contents

- [Bank inventory](#bank-inventory)
- [Index by topic](#index-by-topic)
  - [Descriptive statistics and EDA](#descriptive-statistics-and-eda)
  - [Probability and Bayes](#probability-and-bayes)
  - [Distributions](#distributions)
  - [Sampling, CLT and bootstrap](#sampling-clt-and-bootstrap)
  - [Hypothesis testing](#hypothesis-testing)
  - [A/B testing and experiments](#ab-testing-and-experiments)
  - [Regression and OLS](#regression-and-ols)
  - [Bayesian methods](#bayesian-methods)
  - [Classification metrics](#classification-metrics)
  - [Unsupervised learning](#unsupervised-learning)
  - [Causal intuition](#causal-intuition)
  - [Time series](#time-series)
  - [SQL + statistics](#sql--statistics)
  - [Coding](#coding)
  - [Communication](#communication)
- [Canonical answers (high-frequency core)](#canonical-answers-high-frequency-core)

## Bank inventory

| Bank | Questions | Main style | Answers |
|------|-----------|------------|---------|
| [Conceptual questions](statistics_interview_questions.md) | 24 | [Conceptual] | [statistics_interview_answers.md](statistics_interview_answers.md) |
| [Codebasics questions](codebasics_statistics_interview_questions.md) | 41 | [Conceptual], beginner to advanced | [codebasics_statistics_interview_answers.md](codebasics_statistics_interview_answers.md) |
| [Practical / coding-style questions](practical_interview_questions.md) | 17 | [Coding] | [practical_interview_solutions.md](practical_interview_solutions.md) |
| [PSDS book questions](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md) | 50 | [Conceptual] | same file |
| [Extended Q&A](interview_qa_extended.md) | 45 | [Conceptual] | same file |
| [Complete Statistics Q&A (round 3)](interview_qa_complete_statistics.md) | 38 | [Conceptual] | same file |
| [Book round 4](interview_qa_book_round4.md) | 80 (+92 flashcards) | [Conceptual], [Case], [Numerical] | same file |
| [Round 5](interview_qa_round5.md) | 123 (+70 flashcards) | tagged by style and difficulty | same file |
| [Round 6 practical](interview_qa_round6_practical.md) | 104 (+58 flashcards) | [Numerical], [Case] | same file |
| [Round 9 distributions and applied](interview_qa_distributions_and_applied_round9.md) | 45 | [Conceptual], [Numerical] | same file |
| [Round 10 industry](interview_qa_industry_round10.md) | 15 | [Conceptual], [Case] | same file |
| [Round 12 compilation](interview_qa_round12_pdf_compilation.md) | 29 | [Conceptual], [Numerical] | same file |
| [Round 13 probability notes](interview_qa_round13_scanned_probability_notes.md) | 52 | [Numerical] probability | same file |
| [StrataScratch stats, A/B and causal](stratascratch_stats_ab_causal.md) | 20 | [Case] | same file |
| **Existing total** | **683** | | |
| [From-scratch coding problems (new)](interview_coding_from_scratch.md) | 9 | [Coding] | same file, checked by [code/32](code/32_from_scratch_interview_checks.py) |
| [Time-series basics (new)](time_series_basics.md) | 10 | [Conceptual], [Numerical] | same file, checked by [code/33](code/33_time_series_basics.py) |
| [SQL + statistics (new)](sql_stats_interview_qa.md) | 10 | [SQL] | same file |
| [Experiment design edge cases (new)](experiment_design_edge_cases.md) | 10 | [Case] | same file |
| [Stakeholder communication (new)](stakeholder_communication_qa.md) | 12 | [Case] | same file |
| [30-minute mock interviews (new)](mock_interviews_30min.md) | 4 mocks × 8 questions | mixed | answer keys in toggles |

## Index by topic

Each row links to a section. "Questions" is the number of questions in that section.

### Descriptive statistics and EDA

| Section | Questions | Tags |
|---------|-----------|------|
| [Conceptual: descriptive statistics and outliers](statistics_interview_questions.md#descriptive-statistics--outliers) | 3 | [Conceptual] |
| [Codebasics: beginner](codebasics_statistics_interview_questions.md#beginner) (mean vs median, bell curve) | 11 | [Conceptual] |
| [PSDS: EDA (Ch 1)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md#eda-ch-1) | 6 | [Conceptual] |
| [Extended: descriptive statistics](interview_qa_extended.md#descriptive-statistics) | 7 | [Conceptual] |
| [Complete Statistics: descriptive statistics and outliers](interview_qa_complete_statistics.md#descriptive-statistics-and-outliers-813) | 6 | [Conceptual] |
| [Round 5: descriptive statistics](interview_qa_round5.md#descriptive-statistics) | 11 | [Conceptual] [Numerical] |
| [Round 6: business metrics and descriptive numbers](interview_qa_round6_practical.md#business-metrics-and-descriptive-numbers) | 14 | [Numerical] |
| [Round 12: describing data, outliers and missing values](interview_qa_round12_pdf_compilation.md#f-describing-data-outliers-and-missing-values-24-27) | 4 | [Conceptual] |
| [StrataScratch: robust statistics and time series](stratascratch_stats_ab_causal.md#robust-statistics-and-time-series) | 4 | [Conceptual] |
| Notes: [outliers](descriptive_statistics_outliers.md#outlier-detection), [five-number summary](descriptive_statistics_extras.md#percentiles-quartiles-and-the-five-number-summary), [Spearman worked](descriptive_statistics_extras.md#round-8-range-spearman-rank-correlation-worked-and-common-mistakes) | — | notes |

### Probability and Bayes

| Section | Questions | Tags |
|---------|-----------|------|
| [Conceptual: probability](statistics_interview_questions.md#probability) | 3 | [Conceptual] |
| [Extended: probability and distributions](interview_qa_extended.md#probability-and-distributions) | 10 | [Conceptual] |
| [Round 5: probability and counting](interview_qa_round5.md#probability-and-counting) | 16 | [Conceptual] [Numerical] |
| [Round 12: probability puzzles](interview_qa_round12_pdf_compilation.md#a-probability-puzzles-1-4) | 4 | [Numerical] |
| [Round 13: counting](interview_qa_round13_scanned_probability_notes.md#a-counting-1-13) | 13 | [Numerical] |
| [Round 13: conditional probability and Bayes](interview_qa_round13_scanned_probability_notes.md#b-conditional-probability-and-bayes-14-19) | 6 | [Numerical] |
| [Round 13: expectation by indicators and conditioning](interview_qa_round13_scanned_probability_notes.md#c-expectation-by-indicators-and-conditioning-20-25) | 6 | [Numerical] |
| [Round 13: waiting times and recursive expectation](interview_qa_round13_scanned_probability_notes.md#f-waiting-times-and-recursive-expectation-45-52) | 8 | [Numerical] |
| [Round 13: covariance, correlation and conditional expectation](interview_qa_round13_scanned_probability_notes.md#e-covariance-correlation-and-conditional-expectation-39-44) | 6 | [Numerical] |
| [Coding: Bayes' rule for a rare-event detector](practical_interview_questions.md#11-bayes-rule-for-a-rare-event-detector) | 1 | [Coding] |
| [Coding: expected value of a dice game](practical_interview_questions.md#12-expected-value-of-a-dice-game) | 1 | [Coding] |

### Distributions

| Section | Questions | Tags |
|---------|-----------|------|
| [Round 5: random variables and distributions](interview_qa_round5.md#random-variables-and-distributions) | 17 | [Conceptual] [Numerical] |
| [Round 9: distributions and parameter intuition](interview_qa_distributions_and_applied_round9.md#a-distributions--parameter-intuition-112) | 12 | [Conceptual] |
| [Round 9: normality checks, Q-Q plots and transformations](interview_qa_distributions_and_applied_round9.md#b-normality-checks-q-q-plots--transformations-1319) | 7 | [Conceptual] [Case] |
| [Round 12: distributions, CLT and resampling](interview_qa_round12_pdf_compilation.md#e-distributions-clt-and-resampling-20-23) | 4 | [Conceptual] |
| [Round 13: random variables and distributions](interview_qa_round13_scanned_probability_notes.md#d-random-variables-and-distributions-26-38) | 13 | [Numerical] |
| Notes: [choosing a distribution](distributions.md#choosing-a-distribution), [practical distribution examples](distributions_practical_examples.md) | — | notes |

### Sampling, CLT and bootstrap

| Section | Questions | Tags |
|---------|-----------|------|
| [Conceptual: Central Limit Theorem](statistics_interview_questions.md#central-limit-theorem) | 3 | [Conceptual] |
| [Complete Statistics: data, sampling and missing values](interview_qa_complete_statistics.md#data-sampling-and-missing-values-17) | 7 | [Conceptual] |
| [PSDS: sampling (Ch 2)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md#sampling-ch-2) | 7 | [Conceptual] |
| [Round 5: sampling and estimation](interview_qa_round5.md#sampling-and-estimation) | 15 | [Conceptual] [Numerical] |
| [Round 6: surveys and sampling in practice](interview_qa_round6_practical.md#surveys-and-sampling-in-practice) | 13 | [Numerical] [Case] |
| [Round 9: sampling, CLT, bootstrap and confidence intervals](interview_qa_distributions_and_applied_round9.md#c-sampling-clt-bootstrap--confidence-intervals-2026) | 7 | [Conceptual] |
| [Round 12: sampling designs and sampling bias](interview_qa_round12_pdf_compilation.md#b-sampling-designs-and-sampling-bias-5-9) | 5 | [Conceptual] |
| [Round 12: CLT](interview_qa_round12_pdf_compilation.md#20-what-is-the-central-limit-theorem-and-why-is-it-important) | 1 | [Conceptual] |
| Diagram: [sampling designs comparison](VISUAL_DIAGRAMS_GUIDE.md#1-sampling-designs-comparison) | — | visual |

### Hypothesis testing

| Section | Questions | Tags |
|---------|-----------|------|
| [Conceptual: p-value and hypothesis testing](statistics_interview_questions.md#p-value--hypothesis-testing) | 5 | [Conceptual] |
| [Conceptual: confidence intervals and sample size](statistics_interview_questions.md#confidence-intervals--sample-size) | 3 | [Conceptual] |
| [Extended: inference and testing](interview_qa_extended.md#inference-and-testing) | 8 | [Conceptual] |
| [Complete Statistics: estimation and tests](interview_qa_complete_statistics.md#estimation-and-tests-1430) | 17 | [Conceptual] |
| [PSDS: experiments and testing (Ch 3)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md#experiments-and-testing-ch-3) | 9 | [Conceptual] |
| [Round 5: hypothesis testing](interview_qa_round5.md#hypothesis-testing) | 17 | [Conceptual] [Numerical] |
| [Round 6: estimation and uncertainty in practice](interview_qa_round6_practical.md#estimation-and-uncertainty-in-practice) | 9 | [Numerical] |
| [Round 6: comparing groups and practical tests](interview_qa_round6_practical.md#comparing-groups-and-practical-tests) | 11 | [Numerical] [Case] |
| [Round 9: hypothesis testing, power, multiple testing and pitfalls](interview_qa_distributions_and_applied_round9.md#d-hypothesis-testing-power-multiple-testing--pitfalls-2734) | 8 | [Conceptual] |
| [Round 12: p-values, confidence intervals, errors and power](interview_qa_round12_pdf_compilation.md#c-inference-p-values-confidence-intervals-errors-and-power-10-14) | 5 | [Conceptual] |
| [StrataScratch: hypothesis testing and inference](stratascratch_stats_ab_causal.md#hypothesis-testing-and-inference) | 5 | [Conceptual] |
| [Coding: two-proportion z-test](practical_interview_questions.md#3-two-proportion-z-test) | 1 | [Coding] |

### A/B testing and experiments

| Section | Questions | Tags |
|---------|-----------|------|
| [Conceptual: A/B testing](statistics_interview_questions.md#ab-testing) | 4 | [Conceptual] [Case] |
| [Round 5: experiments and A/B testing](interview_qa_round5.md#experiments-and-ab-testing) | 10 | [Conceptual] [Case] |
| [Round 6: experiments and A/B tests in practice](interview_qa_round6_practical.md#experiments-and-ab-tests-in-practice) | 16 | [Numerical] [Case] |
| [Round 9: A/B testing, Bayes and causal traps](interview_qa_distributions_and_applied_round9.md#e-ab-testing-bayes--causal-traps-3540) | 6 | [Case] |
| [Round 12: choosing a test for a coupon experiment](interview_qa_round12_pdf_compilation.md#g-experiments-and-time-series-28-29) | 2 | [Case] |
| [StrataScratch: A/B testing and experimentation](stratascratch_stats_ab_causal.md#ab-testing-and-experimentation) | 5 | [Case] |
| [New: experiment design edge cases](experiment_design_edge_cases.md#interview-questions) | 10 | [Case] |
| Notes: [production experimentation](production_experimentation.md), [A/B testing guide](ab_testing.md) | — | notes |
| Diagram: [experiment design and interference / peeking flow](VISUAL_DIAGRAMS_GUIDE.md#5-experiment-design-interference-and-peeking-diagnostic) | — | visual |

### Regression and OLS

| Section | Questions | Tags |
|---------|-----------|------|
| [Conceptual: multicollinearity](statistics_interview_questions.md#multicollinearity) | 3 | [Conceptual] |
| [PSDS: regression (Ch 4)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md#regression-ch-4) | 8 | [Conceptual] |
| [Round 5: regression and correlation](interview_qa_round5.md#regression-and-correlation) | 13 | [Conceptual] [Numerical] |
| [Round 6: regression and causal questions in practice](interview_qa_round6_practical.md#regression-and-causal-questions-in-practice) | 11 | [Numerical] [Case] |
| [Round 10: regression and assumptions](interview_qa_industry_round10.md#regression--assumptions) | 3 | [Conceptual] |
| [Round 12: regression interpretation and assumptions](interview_qa_round12_pdf_compilation.md#d-regression-interpretation-and-assumptions-15-19) | 5 | [Conceptual] |
| [Round 12: interaction](interview_qa_round12_pdf_compilation.md#17-what-is-a-statistical-interaction) | 1 | [Conceptual] |
| [Round 12: VIF](interview_qa_round12_pdf_compilation.md#19-what-is-the-variance-inflation-factor-vif) | 1 | [Conceptual] |
| [Coding: OLS coefficients and standard errors](practical_interview_questions.md#8-ols-coefficients-and-standard-errors) | 1 | [Coding] |
| [Coding: VIF](practical_interview_questions.md#5-variance-inflation-factor-vif) | 1 | [Coding] |
| [New: OLS from scratch](interview_coding_from_scratch.md#problem-4-simple-and-multiple-ols-from-scratch) | 1 | [Coding] |

### Bayesian methods

| Section | Questions | Tags |
|---------|-----------|------|
| [Round 5: Bayesian statistics](interview_qa_round5.md#bayesian-statistics) | 8 | [Conceptual] |
| [StrataScratch: Bayes and Beta–Binomial](stratascratch_stats_ab_causal.md#hypothesis-testing-and-inference) (questions 8–9) | 2 | [Conceptual] |
| Notes: [Bayesian intuition](bayesian_intuition.md), [Beta–Binomial and Thompson sampling](bayesian_methods.md#betabinomial-model-for-conversion-rates) | — | notes |

### Classification metrics

| Section | Questions | Tags |
|---------|-----------|------|
| [PSDS: classification (Ch 5)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md#classification-ch-5) | 7 | [Conceptual] |
| [Extended: model evaluation and regularization](interview_qa_extended.md#model-evaluation-and-regularization) | 10 | [Conceptual] |
| [Round 6: model evaluation and classification in practice](interview_qa_round6_practical.md#model-evaluation-and-classification-in-practice) | 12 | [Numerical] [Case] |
| [Round 10: model evaluation and metrics](interview_qa_industry_round10.md#model-evaluation--metrics) | 3 | [Conceptual] |
| [Round 10: cross-validation](interview_qa_industry_round10.md#cross-validation) | 3 | [Conceptual] |
| [PSDS: statistical ML (Ch 6)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md#statistical-ml-ch-6) | 8 | [Conceptual] |
| [New: confusion matrix and ROC-AUC from scratch](interview_coding_from_scratch.md#problem-6-confusion-matrix-precision-recall-f1-and-roc-auc-from-scratch) | 1 | [Coding] |
| Diagram: [ROC vs precision-recall and threshold movement](VISUAL_DIAGRAMS_GUIDE.md#3-roc-vs-precision-recall-curves-and-threshold-movement) | — | visual |

### Unsupervised learning

| Section | Questions | Tags |
|---------|-----------|------|
| [Extended: clustering and anomaly detection](interview_qa_extended.md#clustering-and-anomaly-detection) | 6 | [Conceptual] |
| [PSDS: unsupervised (Ch 7)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md#unsupervised-ch-7) | 5 | [Conceptual] |
| [Round 10: clustering and unsupervised](interview_qa_industry_round10.md#clustering--unsupervised) | 3 | [Conceptual] |
| Diagram: [hierarchical clustering dendrogram and linkage](VISUAL_DIAGRAMS_GUIDE.md#4-hierarchical-clustering-dendrogram-and-linkage-choice) | — | visual |

### Causal intuition

| Section | Questions | Tags |
|---------|-----------|------|
| [Complete Statistics: bias, design and communication](interview_qa_complete_statistics.md#bias-design-and-communication-3138) | 8 | [Conceptual] [Case] |
| [StrataScratch: advanced A/B testing and causal inference](stratascratch_stats_ab_causal.md#advanced-ab-testing-and-causal-inference) | 6 | [Case] |
| [Coding: regression discontinuity estimate](practical_interview_questions.md#13-regression-discontinuity-estimate) | 1 | [Coding] |
| Notes: [practical causal inference](causal_inference_practical.md), [Simpson's paradox case](stats_casebook_worked_problems.md#simpsons-paradox) | — | notes |

### Time series

| Section | Questions | Tags |
|---------|-----------|------|
| [Round 5: time series and ML-adjacent statistics](interview_qa_round5.md#time-series-and-ml-adjacent-statistics) | 8 | [Conceptual] |
| [Round 6: time series, forecasting and survival in practice](interview_qa_round6_practical.md#time-series-forecasting-and-survival-in-practice) | 10 | [Numerical] |
| [Round 12: how time-series data can be declared stationary](interview_qa_round12_pdf_compilation.md#g-experiments-and-time-series-28-29) | 1 | [Conceptual] |
| [New: time-series basics Q&A](time_series_basics.md#interview-questions-with-worked-numbers) | 10 | [Conceptual] [Numerical] |
| Notes: [time series fundamentals](time_series_fundamentals.md), [forecast accuracy](practical_concepts_and_numbers_round6.md#17-forecast-accuracy-mae-rmse-and-mape) | — | notes |

### SQL + statistics

| Section | Questions | Tags |
|---------|-----------|------|
| [New: SQL + statistics interview problems](sql_stats_interview_qa.md#problems) | 10 | [SQL] |

The earlier banks rarely combine SQL with statistical reasoning; this new file fills that gap.

### Coding

| Section | Questions | Tags |
|---------|-----------|------|
| [Practical / coding-style questions](practical_interview_questions.md) | 17 | [Coding] |
| [Round 5: Python and coding-style statistics](interview_qa_round5.md#python-and-coding-style-statistics) | 8 | [Coding] |
| [New: from-scratch interview problems](interview_coding_from_scratch.md#problems) | 9 | [Coding] |

### Communication

| Section | Questions | Tags |
|---------|-----------|------|
| [Complete Statistics: bias, design and communication](interview_qa_complete_statistics.md#bias-design-and-communication-3138) | 8 | [Case] |
| [Round 6: decisions, risk and uncertainty in practice](interview_qa_round6_practical.md#decisions-risk-and-uncertainty-in-practice) | 8 | [Case] |
| [StrataScratch: communicating uncertainty](stratascratch_stats_ab_causal.md#advanced-ab-testing-and-causal-inference) (question 20) | 1 | [Case] |
| [New: stakeholder communication scripts](stakeholder_communication_qa.md#scripts) | 12 | [Case] |
| Notes: [communicating uncertainty](communicating_uncertainty.md) | — | notes |

## Canonical answers (high-frequency core)

One answer per repeated topic. Each has a 30–60 second spoken version, the key formula, and the caveat interviewers listen for. Links point to the deeper notes.

### 1. Type I and Type II errors

**Answer.** A Type I error rejects a true null: a false positive, with probability $\alpha$. A Type II error fails to reject a false null: a false negative, with probability $\beta$. Power is $1-\beta$, the chance of detecting a real effect. Lowering $\alpha$ makes Type I errors rarer but Type II errors more common, unless the sample grows. Which error is worse depends on the decision: shipping a broken change vs missing a real improvement.

**Key formula.** $\alpha = P(\text{reject } H_0 \mid H_0 \text{ true})$, $\beta = P(\text{fail to reject } H_0 \mid H_0 \text{ false})$, power $=1-\beta$.

**Caveat.** $\alpha$ is chosen before seeing data; $\beta$ depends on the true effect size, sample size and variance.

More: [Type I and Type II errors](hypothesis_testing_worked_examples.md#type-i-and-type-ii-errors), [numeric example](hypothesis_testing_worked_examples.md#type-i-and-type-ii-errors-definitions-and-a-numeric-example).

### 2. p-values

**Answer.** A p-value is the probability, *assuming the null hypothesis is true*, of a result at least as extreme as the one observed. A small p-value means the data are surprising under the null. It is not the probability that the null is true, not the probability that the result happened by chance alone in the everyday sense, and not the size of the effect.

**Key formula.** Two-sided z-test: $p = 2\,P(Z \ge |z|)$, with $z = (\hat\theta - \theta_0)/\text{SE}$.

**Caveat.** With huge samples, tiny and unimportant effects get tiny p-values. Always report the effect size and a confidence interval next to it.

More: [the p-value in one picture](hypothesis_testing_worked_examples.md#the-p-value-in-one-picture), [gotchas: p-value fallacies](INTERVIEW_GOTCHAS.md#4-p-value-fallacies-and-statistical-vs-practical-significance).

### 3. Central Limit Theorem

**Answer.** For i.i.d. observations with finite mean $\mu$ and variance $\sigma^2$, the sampling distribution of the sample mean becomes approximately normal as $n$ grows, regardless of the shape of the population. That is why normal-based confidence intervals and z/t tests work for means of skewed data once $n$ is large enough.

**Key formula.** $\bar X \approx N\!\left(\mu, \frac{\sigma^2}{n}\right)$, so $\text{SE}(\bar X) = \sigma/\sqrt{n}$.

**Caveat.** The CLT is about the *sample mean*, not the raw data. It needs finite variance (heavy-tailed data converge slowly), and it does not remove bias from a non-random sample. The Law of Large Numbers is different: it says $\bar X \to \mu$, not what shape the distribution has.

More: [sampling distribution and the CLT](sampling_bootstrap_clt.md#sampling-distribution-and-the-clt), [CLT simulation](sampling_bootstrap_clt.md#round-8-clt-simulation-and-a-confidence-interval-walk-through).

### 4. Confidence intervals

**Answer.** A 95% confidence interval is produced by a procedure that captures the true parameter in 95% of repeated samples. For one computed interval, the parameter is fixed, so we say we are 95% confident, not that there is a 95% probability the parameter is inside. A narrow interval means a precise estimate.

**Key formula.** $\bar x \pm z_{1-\alpha/2}\,\dfrac{s}{\sqrt n}$ (use $t_{n-1}$ when $\sigma$ is unknown and $n$ is small).

**Caveat.** The interval covers sampling error only, not bias from bad sampling, measurement error or confounding.

More: [confidence intervals](sampling_bootstrap_clt.md#confidence-intervals), [walk-through](sampling_bootstrap_clt.md#confidence-interval-walk-through).

### 5. A/B testing, power and MDE

**Answer.** Randomly split users into control and treatment, pick one primary metric and guardrails, and compute the sample size in advance from the baseline rate, the minimum detectable effect (MDE), $\alpha$ and power. After the test, check sample ratio mismatch, then compare the metric with a test and a confidence interval. Ship only if the lift is statistically and practically significant and guardrails are safe.

**Key formula.** Per-arm size for two proportions (equal split, two-sided):
$$n \approx \frac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2}$$

**Caveat.** Smaller MDE means a much larger sample (halving the MDE roughly quadruples $n$). Do not stop early just because the p-value dipped below 0.05.

More: [sample size / power calculation](ab_testing.md#sample-size--power-calculation), [experiment edge cases](experiment_design_edge_cases.md).

### 6. Bias–variance tradeoff

**Answer.** Expected prediction error splits into bias squared (error from wrong assumptions, underfitting), variance (sensitivity to the particular training sample, overfitting) and irreducible noise. Simple models have high bias and low variance; very flexible models have low bias and high variance. The best model balances the two, which is why we tune complexity on validation data.

**Key formula.** $\mathbb{E}\left[(y-\hat f(x))^2\right] = \text{Bias}[\hat f(x)]^2 + \text{Var}[\hat f(x)] + \sigma^2$.

**Caveat.** High training score with a much lower validation score suggests high variance; low scores on both suggest high bias.

More: [bias-variance: underfitting vs overfitting](model_evaluation_metrics.md#bias-variance-underfitting-vs-overfitting), [diagnostic flowchart](VISUAL_DIAGRAMS_GUIDE.md#2-biasvariance-tradeoff-and-underfittingoverfitting-diagnostic).

### 7. MCAR, MAR and MNAR

**Answer.** MCAR: missingness is unrelated to any data, observed or not, so dropping incomplete rows is unbiased but wastes data. MAR: missingness depends only on observed variables (for example, older users skip a question less often), so imputing from those variables can be unbiased. MNAR: missingness depends on the missing value itself (high earners hide income), so the data alone cannot fix it; you need assumptions or new data collection.

**Caveat.** You cannot prove MCAR vs MNAR from the observed data alone; domain knowledge matters.

More: [missing data](data_types_sampling_missing_data.md#5-missing-data).

### 8. Pearson vs Spearman correlation

**Answer.** Pearson measures *linear* association using the raw values. Spearman is Pearson correlation applied to the *ranks*, so it measures any monotonic association and is robust to outliers and skew. Use Spearman for skewed data, ordinal data, or curved but consistently increasing relationships.

**Key formula.** $r = \dfrac{\sum (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum (x_i-\bar x)^2 \sum (y_i-\bar y)^2}}$; Spearman applies the same formula to ranks.

**Caveat.** Both near zero does not mean no relationship: a U-shape can have zero correlation.

More: [covariance and correlation](descriptive_statistics_extras.md#covariance-and-correlation), [Spearman rank correlation](data_types_sampling_missing_data.md#7-spearman-rank-correlation-stats3-notes).

### 9. Simpson's paradox

**Answer.** A trend that appears in aggregated data can disappear or reverse when the data are split by a lurking variable. It happens when group sizes and group rates differ together. The fix is to look at the stratified results and decide, from the causal story, whether the aggregate or the stratified view answers the question.

**Caveat.** The paradox is not a calculation error; both numbers can be correct. The mistake is choosing the wrong level for the decision.

More: [Simpson's paradox case](stats_casebook_worked_problems.md#simpsons-paradox), [worked gotcha](INTERVIEW_GOTCHAS.md#1-simpsons-paradox), [SQL version](sql_stats_interview_qa.md#problem-2-expose-simpsons-paradox-overall-vs-stratified).

### 10. Paired vs two-sample tests

**Answer.** Use a paired test when each observation in one group is naturally matched to one in the other: the same user before and after, or matched pairs. Analyse the within-pair differences with a one-sample test. Use a two-sample test when the groups are independent, such as different users in control and treatment. Pairing removes between-subject variation and usually increases power.

**Key formula.** Paired: $t = \bar d / (s_d/\sqrt n)$. Welch two-sample: $t = (\bar x_1 - \bar x_2)/\sqrt{s_1^2/n_1 + s_2^2/n_2}$.

**Caveat.** Repeated events from the same user are not independent. Aggregate to the randomization unit (usually the user) before a two-sample test.

More: [paired vs unpaired worked example](hypothesis_testing_worked_examples.md#worked-example-4--paired-vs-unpaired), [gotcha](INTERVIEW_GOTCHAS.md#2-paired-vs-two-sample-tests-and-the-user-vs-event-grain).

### 11. VIF and multicollinearity

**Answer.** Multicollinearity means predictors are strongly linearly related. It does not hurt prediction much, but it inflates the variance of individual coefficients, so signs and p-values become unstable. The variance inflation factor for predictor $j$ comes from regressing it on the other predictors. A common rule of thumb is VIF > 5 or 10 signals a problem.

**Key formula.** $\text{VIF}_j = \dfrac{1}{1-R_j^2}$.

**Caveat.** Fixes: drop or combine redundant variables, use ridge regression, or collect more data. If the goal is prediction only, multicollinearity is often acceptable.

More: [multicollinearity](inferential_statistics.md#multicollinearity), [VIF coding question](practical_interview_solutions.md#5-variance-inflation-factor-vif).

### 12. Precision, recall and ROC-AUC

**Answer.** Precision is the share of predicted positives that are truly positive: $TP/(TP+FP)$. Recall (sensitivity) is the share of actual positives that are found: $TP/(TP+FN)$. F1 is their harmonic mean. ROC-AUC is the probability that a random positive is scored above a random negative; it measures ranking quality across all thresholds. With heavy class imbalance, the precision-recall curve is more informative than ROC, because ROC's false-positive rate stays low when negatives are plentiful.

**Key formula.** $F_1 = \dfrac{2PR}{P+R}$; $\text{AUC} = P(\text{score}^+ > \text{score}^-)$.

**Caveat.** Accuracy misleads when classes are imbalanced. Choose the threshold from business costs, not by default at 0.5.

More: [classification metrics](model_evaluation_metrics.md#classification-metrics), [ROC vs PR diagram](VISUAL_DIAGRAMS_GUIDE.md#3-roc-vs-precision-recall-curves-and-threshold-movement).

---

Related: [GLOSSARY.md](GLOSSARY.md) · [INTERVIEW_GOTCHAS.md](INTERVIEW_GOTCHAS.md) · [mock_interviews_30min.md](mock_interviews_30min.md) · [ROADMAP.md](ROADMAP.md) · [README.md](README.md)
