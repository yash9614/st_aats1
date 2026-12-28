# Glossary of Statistics Terms

A searchable A–Z glossary of core terms for data science interviews and work. Use your browser's find (Ctrl+F or Cmd+F) to jump to a term. Each entry has topic tags, a short definition, and a link to the note that explains it. For the book-specific vocabulary list, see the [PSDS glossary](docs/pdf_notes/practical_statistics_for_data_scientists/glossary.md); for one-line recall, see [MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md).

**Tags:** `EDA` · `Probability` · `Distributions` · `Sampling` · `Inference` · `Testing` · `Experiments` · `Regression` · `Bayesian` · `Metrics` · `Unsupervised` · `Causal` · `TimeSeries` · `Bias` · `Communication`

## Contents

- [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [Z](#z)

## A

- **A/B test** `Experiments`: a randomized comparison of two variants on a chosen metric. [A/B testing](ab_testing.md#what-is-ab-testing)
- **ACF (autocorrelation function)** `TimeSeries`: correlation of a series with its own lagged values. [ACF and PACF](time_series_basics.md#3-acf-and-pacf-reading-intuition)
- **Adjusted $R^2$** `Regression`: $R^2$ penalized for the number of predictors, so adding useless variables does not raise it. [Regression metrics](model_evaluation_metrics.md#regression-metrics)
- **Alpha ($\alpha$)** `Testing`: the chosen Type I error rate, often 0.05. [Type I and Type II errors](hypothesis_testing_worked_examples.md#type-i-and-type-ii-errors)
- **ANOVA** `Testing`: compares means across three or more groups by splitting variance into between-group and within-group parts. [One-way ANOVA](anova_chi_square_nonparametric.md#one-way-anova)
- **AUC (ROC-AUC)** `Metrics`: probability that a random positive is scored above a random negative. [Classification metrics](model_evaluation_metrics.md#classification-metrics)

## B

- **Back-transformation bias** `Regression`: exponentiating a prediction on the log scale gives the median, not the mean, because $\mathbb{E}[e^Y] \ne e^{\mathbb{E}[Y]}$. [Log-transform gotcha](INTERVIEW_GOTCHAS.md#7-log-transforming-the-target-vs-the-features)
- **Base-rate fallacy** `Probability`: ignoring prevalence when interpreting a test result. [Rare-event test](bayesian_methods.md#worked-example-rare-event-test-base-rate-fallacy)
- **Bayes' theorem** `Probability`: $P(A\mid B) = P(B\mid A)P(A)/P(B)$, updating beliefs with evidence. [Bayesian methods](bayesian_methods.md#bayes-theorem-as-updating)
- **Benjamini–Hochberg** `Testing`: a procedure controlling the false discovery rate. [Holm and BH](practical_concepts_and_numbers_round6.md#8-multiple-metrics-holm-and-benjaminihochberg)
- **Bias (estimator)** `Inference`: the difference between an estimator's expected value and the true parameter. [Sampling and bias](sampling_bootstrap_clt.md#sampling-and-bias)
- **Bias–variance tradeoff** `Metrics`: prediction error splits into bias squared, variance and irreducible noise. [Bias-variance](model_evaluation_metrics.md#bias-variance-underfitting-vs-overfitting)
- **Bonferroni correction** `Testing`: tests each of $m$ hypotheses at $\alpha/m$ to control the family-wise error rate. [Multiple testing](anova_chi_square_nonparametric.md#multiple-testing)
- **Bootstrap** `Sampling`: resampling with replacement to estimate the sampling distribution of a statistic. [The bootstrap](sampling_bootstrap_clt.md#the-bootstrap)
- **Boxplot** `EDA`: shows median, quartiles, whiskers and potential outliers. [Five-number summary](descriptive_statistics_extras.md#percentiles-quartiles-and-the-five-number-summary)

## C

- **Calibration** `Metrics`: agreement between predicted probabilities and observed frequencies. [Log loss and calibration](practical_concepts_and_numbers_round6.md#15-probability-quality-log-loss-and-calibration-error)
- **Central Limit Theorem (CLT)** `Sampling`: sample means become approximately normal as $n$ grows, for i.i.d. data with finite variance. [CLT](sampling_bootstrap_clt.md#sampling-distribution-and-the-clt)
- **Chi-square test** `Testing`: compares observed and expected counts for goodness of fit or independence. [Chi-square tests](anova_chi_square_nonparametric.md#chi-square-tests)
- **Cluster sampling** `Sampling`: sample whole groups, then observe units inside them. [Sampling techniques](data_types_sampling_missing_data.md#4-sampling-techniques)
- **Coefficient of variation** `EDA`: SD divided by the mean, a unitless measure of relative spread. [Measures of dispersion](descriptive_statistics_extras.md#measures-of-dispersion)
- **Confidence interval** `Inference`: a range from a procedure that covers the true parameter in a stated share of repeated samples. [Confidence intervals](sampling_bootstrap_clt.md#confidence-intervals)
- **Confounding** `Causal`: a third variable that affects both treatment and outcome, distorting their association. [Confounding](causal_inference_practical.md#confounding)
- **Correlation (Pearson)** `EDA`: linear association scaled to $[-1, 1]$. [Covariance and correlation](descriptive_statistics_extras.md#covariance-and-correlation)
- **Credible interval** `Bayesian`: an interval containing the parameter with a stated posterior probability. [Credible vs confidence intervals](bayesian_intuition.md#credible-intervals-vs-confidence-intervals)
- **Cross-validation** `Metrics`: repeatedly splitting data into training and validation folds to estimate out-of-sample performance. [Cross-validation types](model_evaluation_metrics.md#cross-validation-types)
- **CUPED** `Experiments`: variance reduction using pre-experiment covariates, $Y - \theta(X - \bar X)$. [CUPED](experiment_design_edge_cases.md#7-cuped-variance-reduction)

## D

- **Degrees of freedom** `Inference`: independent pieces of information left after estimating parameters. [Degrees of freedom](hypothesis_testing_worked_examples.md#degrees-of-freedom-intuitively)
- **Dendrogram** `Unsupervised`: a tree showing the order and distance of merges in hierarchical clustering. [Dendrogram diagram](VISUAL_DIAGRAMS_GUIDE.md#4-hierarchical-clustering-dendrogram-and-linkage-choice)
- **Difference-in-differences** `Causal`: compares before/after changes between a treated and an untreated group. [Difference-in-differences](practical_concepts_and_numbers_round6.md#13-difference-in-differences)
- **Differencing** `TimeSeries`: replacing $y_t$ with $y_t - y_{t-1}$ (or $y_t - y_{t-m}$) to remove trend or seasonality. [Stationarity](time_series_basics.md#2-stationarity)

## E

- **Effect size** `Testing`: the magnitude of a difference, independent of sample size. [Power and effect size](inferential_statistics.md#statistical-power--effect-size)
- **Expected value** `Probability`: the probability-weighted average of a random variable. [Probability theory](probability_theory.md)
- **Exponential smoothing** `TimeSeries`: weighted average of past values with weights decaying exponentially. [Baselines](time_series_basics.md#6-simple-production-baselines)

## F

- **F1 score** `Metrics`: harmonic mean of precision and recall. [Classification metrics](model_evaluation_metrics.md#classification-metrics)
- **False discovery rate** `Testing`: expected share of false positives among rejected hypotheses. [Multiple testing](anova_chi_square_nonparametric.md#multiple-testing)
- **Family-wise error rate** `Testing`: probability of at least one false positive across a set of tests. [Peeking and multiple testing](INTERVIEW_GOTCHAS.md#5-peeking-optional-stopping-and-multiple-testing)

## G

- **Guardrail metric** `Experiments`: a metric that must not get worse when a change ships. [Guardrails and OEC](experiment_design_edge_cases.md#6-guardrail-metrics-and-the-oec)

## H

- **Heteroscedasticity** `Regression`: residual variance that changes with fitted values or predictors. [Assumptions (LINE)](regression_correlation.md#assumptions-line-and-how-to-check-them)
- **Hierarchical clustering** `Unsupervised`: builds nested clusters by successively merging (or splitting) groups. [Hierarchical clustering](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md#3-hierarchical-clustering)
- **Hypothesis test** `Testing`: a rule that uses data to decide whether to reject a null hypothesis. [Hypothesis testing](inferential_statistics.md#hypothesis-testing)

## I

- **Independence** `Probability`: knowing one event gives no information about the other, $P(A \cap B) = P(A)P(B)$. [Probability theory](probability_theory.md)
- **Interaction** `Regression`: the effect of one predictor depends on the level of another. [Interaction gotcha](INTERVIEW_GOTCHAS.md#3-interpreting-interaction-terms)
- **IQR (interquartile range)** `EDA`: $Q_3 - Q_1$, the spread of the middle half of the data. [IQR method](descriptive_statistics_outliers.md#iqr-method)
- **Intention to treat** `Experiments`: analyse users as randomized, including those who never used the feature. [StrataScratch A/B questions](stratascratch_stats_ab_causal.md#advanced-ab-testing-and-causal-inference)

## K

- **K-means** `Unsupervised`: partitions observations into $k$ clusters by minimizing within-cluster squared distances. [K-means](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md#2-k-means-clustering)
- **Kurtosis** `EDA`: describes tail heaviness relative to a normal distribution. [Descriptive statistics extras](descriptive_statistics_extras.md)

## L

- **Law of Large Numbers** `Sampling`: the sample mean converges to the population mean as $n$ grows. [Round 12: LLN vs CLT](interview_qa_round12_pdf_compilation.md#21-what-is-the-law-of-large-numbers-and-how-is-it-different-from-the-clt)
- **Linkage** `Unsupervised`: rule for the distance between clusters (single, complete, average, Ward). [Linkage choice](VISUAL_DIAGRAMS_GUIDE.md#4-hierarchical-clustering-dendrogram-and-linkage-choice)
- **Log-normal distribution** `Distributions`: a right-skewed distribution whose logarithm is normal. [Log-normal](distributions.md#log-normal-power-law-and-pareto)

## M

- **MAD (median absolute deviation)** `EDA`: median of absolute deviations from the median, a robust spread measure. [Modified z-score](descriptive_statistics_outliers.md#modified-z-score-median-absolute-deviation)
- **MAE / RMSE** `Metrics`: mean absolute error and root mean squared error of predictions or forecasts. [Forecast accuracy](practical_concepts_and_numbers_round6.md#17-forecast-accuracy-mae-rmse-and-mape)
- **MAPE** `TimeSeries`: mean absolute percentage error; undefined when actuals are zero. [Forecasting metrics](time_series_basics.md#5-forecasting-metrics)
- **MAR / MCAR / MNAR** `EDA`: missing at random, missing completely at random, missing not at random. [Missing data](data_types_sampling_missing_data.md#5-missing-data)
- **MASE** `TimeSeries`: MAE scaled by the in-sample naive (or seasonal naive) MAE. [Forecasting metrics](time_series_basics.md#5-forecasting-metrics)
- **MDE (minimum detectable effect)** `Experiments`: the smallest effect an experiment is designed to detect with given power. [Sample size / power](ab_testing.md#sample-size--power-calculation)
- **Median** `EDA`: the middle value of ordered data, robust to outliers. [Choosing a center](descriptive_statistics_extras.md#choosing-a-measure-of-central-tendency)
- **Multicollinearity** `Regression`: predictors that are strongly linearly related, inflating coefficient variance. [Multicollinearity](inferential_statistics.md#multicollinearity)
- **Multiple testing** `Testing`: running many tests raises the chance of false positives. [Multiple testing](anova_chi_square_nonparametric.md#multiple-testing)

## N

- **Normal distribution** `Distributions`: symmetric bell curve defined by mean and SD. [Normal distribution](descriptive_statistics_outliers.md#normal-distribution)
- **Novelty effect** `Experiments`: an early reaction to a new feature that fades over time. [Novelty and primacy](experiment_design_edge_cases.md#3-novelty-and-primacy-effects)
- **Null hypothesis** `Testing`: the default claim, usually "no difference", tested against data. [Null vs alternative](inferential_statistics.md#null-vs-alternative-hypothesis)

## O

- **OEC** `Experiments`: overall evaluation criterion, the primary success metric of an experiment. [Guardrails and OEC](experiment_design_edge_cases.md#6-guardrail-metrics-and-the-oec)
- **OLS (ordinary least squares)** `Regression`: fits coefficients by minimizing the sum of squared residuals. [Simple and multiple regression](regression_correlation.md#simple-and-multiple-linear-regression)
- **Outlier** `EDA`: an observation far from the rest of the data. [Outlier detection](descriptive_statistics_outliers.md#outlier-detection)
- **Overfitting** `Metrics`: fitting noise in training data, leading to poor generalization. [Bias-variance](model_evaluation_metrics.md#bias-variance-underfitting-vs-overfitting)

## P

- **p-value** `Testing`: probability, under the null, of a result at least as extreme as observed. [p-value](inferential_statistics.md#p-value)
- **PACF** `TimeSeries`: partial autocorrelation, correlation at a lag after removing shorter lags. [ACF and PACF](time_series_basics.md#3-acf-and-pacf-reading-intuition)
- **Paired test** `Testing`: test on within-pair differences for matched observations. [Paired vs unpaired](hypothesis_testing_worked_examples.md#worked-example-4--paired-vs-unpaired)
- **Permutation test** `Testing`: builds the null distribution by shuffling group labels. [Permutation tests](anova_chi_square_nonparametric.md#permutation-tests)
- **Power** `Testing`: probability of rejecting the null when it is false, $1 - \beta$. [Power and effect size](inferential_statistics.md#statistical-power--effect-size)
- **Precision** `Metrics`: share of predicted positives that are correct. [Classification metrics](model_evaluation_metrics.md#classification-metrics)
- **Prediction interval** `Regression`: range for a single future observation, wider than a confidence interval for the mean. [Confidence vs prediction intervals](regression_correlation.md#confidence-vs-prediction-intervals)
- **Primacy effect** `Experiments`: users need time to adapt, so early results understate long-term impact. [Novelty and primacy](experiment_design_edge_cases.md#3-novelty-and-primacy-effects)
- **Prior / posterior** `Bayesian`: belief before and after seeing data. [Prior, likelihood, posterior](bayesian_intuition.md#prior-likelihood-posterior)

## R

- **$R^2$** `Regression`: share of variance in the outcome explained by the model. [Regression metrics](model_evaluation_metrics.md#regression-metrics)
- **Recall** `Metrics`: share of actual positives that are found. [Classification metrics](model_evaluation_metrics.md#classification-metrics)
- **Regression to the mean** `Bias`: extreme observations tend to be followed by less extreme ones. [Regression to the mean](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md#2-regression-to-the-mean)
- **Regularization** `Regression`: penalizing coefficient size (ridge, lasso, elastic net) to reduce overfitting. [Regularization](model_evaluation_metrics.md#regularization-ridge-lasso-and-elastic-net)
- **Residuals** `Regression`: observed minus fitted values, used to check assumptions. [Assumptions (LINE)](regression_correlation.md#assumptions-line-and-how-to-check-them)

## S

- **Sample ratio mismatch (SRM)** `Experiments`: observed allocation differs from the planned allocation more than chance allows. [SRM](experiment_design_edge_cases.md#4-sample-ratio-mismatch)
- **Sampling distribution** `Sampling`: distribution of a statistic over repeated samples. [Sampling distribution and the CLT](sampling_bootstrap_clt.md#sampling-distribution-and-the-clt)
- **Seasonality** `TimeSeries`: pattern repeating at a fixed period. [Trend, seasonality and cycles](time_series_basics.md#1-trend-seasonality-and-cycles)
- **Selection bias** `Bias`: bias from a sample chosen in a way related to the outcome. [Selection bias](causal_inference_practical.md#selection-bias)
- **Simpson's paradox** `Causal`: an aggregate trend reverses or disappears when data are split by a lurking variable. [Simpson's paradox](stats_casebook_worked_problems.md#simpsons-paradox)
- **Skewness** `EDA`: asymmetry of a distribution. [Skewness](descriptive_statistics_extras.md#histograms-kde-and-skewness)
- **Spearman correlation** `EDA`: Pearson correlation of ranks, measuring monotonic association. [Spearman](data_types_sampling_missing_data.md#7-spearman-rank-correlation-stats3-notes)
- **Standard deviation** `EDA`: square root of variance, spread in the original units. [Measures of spread](descriptive_statistics_outliers.md#measures-of-spread)
- **Standard error** `Inference`: standard deviation of a statistic's sampling distribution, e.g. $s/\sqrt n$ for the mean. [CLT and standard error](docs/pdf_notes/practical_statistics_for_data_scientists/ch02_data_and_sampling_distributions.md#3-sampling-distribution-clt-and-standard-error)
- **Stationarity** `TimeSeries`: statistical properties such as mean, variance and autocorrelation do not change over time. [Stationarity](time_series_basics.md#2-stationarity)
- **Stratified sampling** `Sampling`: sample within subgroups to represent each one. [Sampling designs diagram](VISUAL_DIAGRAMS_GUIDE.md#1-sampling-designs-comparison)
- **Survivorship bias** `Bias`: drawing conclusions only from units that survived a selection process. [Survivorship bias](interview_qa_round12_pdf_compilation.md#8-what-is-survivorship-bias-give-an-example)
- **SUTVA** `Experiments`: a unit's outcome depends only on its own treatment. [SUTVA and network effects](experiment_design_edge_cases.md#1-sutva-and-network-effects)

## T

- **t-distribution** `Distributions`: bell-shaped distribution with heavier tails than the normal, used when $\sigma$ is estimated. [z-test or t-test?](hypothesis_testing_worked_examples.md#z-test-or-t-test)
- **Trimmed mean** `EDA`: mean after removing a fixed fraction from each end. [Choosing a center](descriptive_statistics_extras.md#choosing-a-measure-of-central-tendency)
- **Type I error** `Testing`: rejecting a true null (false positive). [Type I and Type II errors](hypothesis_testing_worked_examples.md#type-i-and-type-ii-errors)
- **Type II error** `Testing`: failing to reject a false null (false negative). [Type I and Type II errors](hypothesis_testing_worked_examples.md#type-i-and-type-ii-errors)

## U

- **Underfitting** `Metrics`: a model too simple to capture the pattern, with high bias. [Diagnostic flowchart](VISUAL_DIAGRAMS_GUIDE.md#2-biasvariance-tradeoff-and-underfittingoverfitting-diagnostic)

## V

- **Variance** `EDA`: average squared deviation from the mean (divide by $n-1$ for samples). [Measures of dispersion](descriptive_statistics_extras.md#measures-of-dispersion)
- **VIF** `Regression`: variance inflation factor, $1/(1-R_j^2)$, measuring multicollinearity. [VIF](interview_qa_round12_pdf_compilation.md#19-what-is-the-variance-inflation-factor-vif)

## W

- **Walk-forward validation** `TimeSeries`: evaluate forecasts by training on the past and testing on the next period, moving forward in time. [Random splits leak](time_series_basics.md#4-why-random-traintest-splits-leak)
- **Welch's t-test** `Testing`: two-sample t-test that does not assume equal variances. [Welch two-sample t-test](stats_casebook_worked_problems.md#case-t2-welch-two-sample-t-test)
- **Winsorizing** `EDA`: capping extreme values at chosen percentiles. [Winsorizing](practical_concepts_and_numbers_round6.md#2-winsorizing)

## Z

- **z-score** `EDA`: number of standard deviations a value is from the mean. [Z-score method](descriptive_statistics_outliers.md#z-score-method)
- **Zero-inflated metric** `Distributions`: a metric with many zeros plus a skewed positive part, such as revenue per user. [Zero-inflated gotcha](INTERVIEW_GOTCHAS.md#8-zero-inflated-and-heavy-tailed-metrics)

---

Related: [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md) · [MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md) · [ROADMAP.md](ROADMAP.md)
