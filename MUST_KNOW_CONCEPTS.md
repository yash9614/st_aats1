# Must-Know Statistics Concepts (Quick Recall)

The ~70 concepts that come up most in data-science interviews and work, one or two lines each, with a link to the deeper note. The order follows the [ROADMAP](ROADMAP.md).

```mermaid
mindmap
  root((Statistics for DS))
    Data and design
      Scales NOIR
      Sampling designs
      Missing data
      Simpson's paradox
    Describe
      Mean median mode
      Variance SD IQR
      Skewness
      Correlation
    Probability
      Conditional
      Bayes
      Expected value
    Distributions
      Binomial Poisson
      Normal and z
      t chi-square F
      Log-normal Pareto
    Inference
      CLT and SE
      Bootstrap
      Confidence intervals
      p-values and errors
    Experiments
      A/B tests
      Power
      Multiple testing
      Bandits
    Models
      Regression
      Logistic
      Metrics and CV
      Bias-variance
      Trees and ensembles
      PCA and clustering
```

## Descriptive statistics
1. **Mean, median and mode.** The mean is pulled by outliers. Use the median for skewed data and the mode for categories. → [descriptive_statistics_extras.md](descriptive_statistics_extras.md)
2. **Variance and SD.** These measure the average squared deviation and its square root. The sample version divides by $n-1$ (Bessel's correction). → [descriptive_statistics_outliers.md](descriptive_statistics_outliers.md)
3. **IQR and the five-number summary.** min, $Q_1$, median, $Q_3$, max. Values outside $Q_1-1.5\,IQR$ or $Q_3+1.5\,IQR$ are flagged as outliers. → [descriptive_statistics_extras.md](descriptive_statistics_extras.md)
4. **Robust statistics.** The median, trimmed mean and MAD resist outliers. → [PSDS Ch 1](docs/pdf_notes/practical_statistics_for_data_scientists/ch01_exploratory_data_analysis.md)
5. **Skewness.** In right-skewed data, mean > median > mode. Left skew reverses the order.
6. **Covariance vs correlation.** Covariance depends on units. Correlation is covariance scaled to $[-1,1]$.
7. **Pearson vs Spearman.** Pearson measures linear association. Spearman measures monotonic association using ranks, so it is robust.
8. **Correlation ≠ causation.** Look for confounders, reverse causality and selection.

## Probability
9. **Conditional probability.** $P(A\mid B)=P(A\cap B)/P(B)$. → [probability_theory.md](probability_theory.md)
10. **Independent vs mutually exclusive.** Independent means $P(A\cap B)=P(A)P(B)$. Mutually exclusive means $P(A\cap B)=0$.
11. **Bayes' theorem and base rates.** A rare condition plus an accurate test can still give mostly false positives. → [bayesian_methods.md](bayesian_methods.md)
12. **Expected value.** $\sum x\,p(x)$. It underlies decisions and A/B economics.
13. **Law of total probability.** It gives the denominator of Bayes' theorem.

## Distributions
14. **PMF, PDF and CDF.** A PMF gives point probabilities for discrete variables. A PDF is a density whose area equals probability. The CDF is $P(X\le x)$, and the PDF is its derivative. → [distributions.md](distributions.md)
15. **Bernoulli and binomial.** One trial vs the count of successes in $n$ trials. Mean $np$, variance $np(1-p)$.
16. **Poisson.** Counts per interval. Mean = variance = $\lambda$.
17. **Normal and the empirical rule.** 68% of values fall within 1σ, 95% within 2σ, 99.7% within 3σ.
18. **z-score.** $(x-\mu)/\sigma$, the number of SDs from the mean.
19. **Uniform.** Every value in $[a,b]$ is equally likely. Mean $(a+b)/2$, variance $(b-a)^2/12$.
20. **Log-normal.** $\log X$ is normal (incomes, durations).
21. **Power law and Pareto.** Heavy tails and the 80/20 pattern. Use log or Box-Cox transforms.
22. **t, chi-square and F.** The reference distributions for means, counts and variance ratios.
23. **QQ-plot.** Points on a straight line mean the data is close to the reference distribution.

## Sampling and inference
24. **Sampling bias and selection bias.** How data was collected matters more than how much there is. → [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md)
25. **CLT.** Sample means are approximately normal for large $n$, whatever the shape of the data.
26. **Standard error.** $s/\sqrt n$. Quadruple $n$ to halve it.
27. **Bootstrap.** Resample with replacement to get the sampling distribution of any statistic.
28. **Confidence interval.** A procedure that captures the true value in $x\%$ of repeated samples.
29. **Point vs interval estimates.** A single value, such as $\bar x$, vs a range with stated confidence. → [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md)
30. **Regression to the mean.** Extreme values are followed by more typical ones.

## Hypothesis testing and experiments
31. **$H_0$ and $H_1$.** $H_0$ assumes "no effect". The test asks whether the data is surprising under $H_0$.
32. **p-value.** $P(\text{a result this extreme}\mid H_0)$. It is **not** $P(H_0\mid\text{data})$.
33. **Type I and II errors and power.** False positive ($\alpha$), false negative ($\beta$), power $=1-\beta$.
34. **z vs t.** Use z when σ is known and $n\ge30$, otherwise t. → [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md)
35. **One- vs two-tailed tests.** Use one tail only for a directional hypothesis stated in advance.
36. **Paired vs independent tests.** Paired tests remove between-subject noise.
37. **Chi-square test.** Independence or goodness of fit for counts. Use Fisher's exact test for small counts. → [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md)
38. **ANOVA.** Tests three or more means at once with $F$ = between-group variance / within-group variance.
39. **Permutation and rank tests.** Use them when assumptions fail.
40. **Multiple testing.** Control it with Bonferroni, Holm or FDR.
41. **A/B test design.** Randomization, one primary metric, power-based sample size, no peeking, SRM checks. → [ab_testing.md](ab_testing.md)
42. **Multi-arm bandits.** Explore vs exploit. Thompson sampling.

## Regression and models
43. **OLS.** Minimizes squared residuals. $\hat\beta=(X^\top X)^{-1}X^\top y$. → [regression_correlation.md](regression_correlation.md)
44. **$R^2$ vs adjusted $R^2$.** Adjusted $R^2$ penalizes useless predictors.
45. **LINE assumptions.** Linearity, independence, normal errors, equal variance.
46. **Multicollinearity and VIF.** Unstable coefficients. Worry when VIF is above about 5–10.
47. **CI vs prediction interval.** A prediction interval adds the individual noise, so it is wider.
48. **Ridge, lasso and elastic net.** L2 shrinks, L1 zeroes coefficients out (feature selection), elastic net mixes the two. → [model_evaluation_metrics.md](model_evaluation_metrics.md)
49. **MAE, MSE and RMSE.** MAE is robust. MSE and RMSE punish large errors, and RMSE is in the original units.
50. **Logistic regression.** Linear in log-odds. $e^{b}$ is an odds ratio.
51. **Confusion-matrix metrics.** Precision, recall, F1 and F-beta. Use recall-heavy metrics for disease screening and precision-heavy ones for spam.
52. **ROC/AUC and lift.** Ranking quality across all cutoffs.
53. **Imbalanced data.** Accuracy misleads. Use resampling, class weights, cost-based cutoffs.
54. **Cross-validation.** k-fold, stratified, leave-one-out, time-series splits.
55. **Bias-variance trade-off.** Underfitting is high bias. Overfitting is high variance.
56. **Trees, random forests and boosting.** Impurity-based splits; bagging reduces variance; boosting fits residuals. → [PSDS Ch 6](docs/pdf_notes/practical_statistics_for_data_scientists/ch06_statistical_machine_learning.md)
57. **PCA.** Uncorrelated directions of maximum variance. Scale the data first. → [math_foundations.md](math_foundations.md)
58. **K-means, hierarchical clustering and DBSCAN.** Spherical clusters with K up front; a dendrogram; density-based clusters that find arbitrary shapes and noise. → [clustering_anomaly_detection.md](clustering_anomaly_detection.md)
59. **Silhouette score.** $(b-a)/\max(a,b)$. Near 1 means well-separated clusters.
60. **Isolation Forest.** Anomalies are isolated in fewer random splits.

## Data, design and robustness (round 3)
61. **Measurement scales (NOIR).** Nominal, ordinal, interval, ratio. The scale decides which summaries and tests are valid. → [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md)
62. **Sampling designs.** SRS; stratified (lower SE); systematic (watch for periodic lists); cluster (cheap, higher SE); convenience (biased).
63. **Missing-data mechanisms.** MCAR (deletion OK), MAR (impute from observed columns, MICE), MNAR (sensitivity analysis).
64. **Simpson's paradox.** Subgroup trends reverse when pooled because of a confounder. Stratify or randomize. → [casebook](stats_casebook_worked_problems.md#simpsons-paradox)
65. **Outlier masking.** Outliers inflate the SD and hide from $\lvert z\rvert>3$. Prefer IQR fences or the median/MAD modified z.
66. **Kurtosis and CV.** Kurtosis measures tail heaviness (excess 0 for the normal). CV $=s/\bar x$ compares relative spread.
67. **Chebyshev's inequality.** At least $1-1/k^2$ of any distribution lies within $k$ SD.
68. **One-proportion z-test and two-tailed p.** $z=(\hat p-p_0)/\sqrt{p_0(1-p_0)/n}$. Two-sided $p=2(1-\Phi(\lvert z\rvert))$.
69. **Yates vs Fisher.** scipy's 2×2 chi-square uses Yates by default. Use Fisher's exact test when expected counts are below 5.
70. **ANOVA family and post-hoc.** One-way, repeated measures, factorial (interactions). After a significant F, use Tukey HSD.
71. **Vast search effect and target shuffling.** Many tries guarantee false finds. Permute the target and repeat the whole search. → [PSDS deep dives](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md)
72. **Regression to the mean.** Extreme scores are partly luck and move back towards the mean. Use a control group.


---

[ROADMAP](ROADMAP.md) · [README](README.md) · [Index](statistics_materials_index.md)
