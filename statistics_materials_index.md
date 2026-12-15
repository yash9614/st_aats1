# Statistics Materials Index

## Start Here

- **[ROADMAP.md](ROADMAP.md)**: phased learning path (Phase 0–13)
- **[MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md)**: 60 concepts for quick recall

## Core Notes (this repository)

| File | Description |
|------|-------------|
| [formulas_cheatsheet.md](formulas_cheatsheet.md) | Formulas for descriptive stats, distributions, CIs, and tests |
| [descriptive_statistics_outliers.md](descriptive_statistics_outliers.md) | Center, spread, normal distribution, outlier detection (Z-score, IQR, MAD) |
| [inferential_statistics.md](inferential_statistics.md) | CLT, CIs, hypothesis testing, p-values, multicollinearity, A/B testing, bias |
| [ab_testing.md](ab_testing.md) | Dedicated A/B testing guide (design, production model versions, network effects, CUPED, SRM) |
| [concepts_notes.md](concepts_notes.md) | Short notes on deterministic bucketing, Bayes rare events, dice-game EV, RDD, exact binomial test, Poisson rates, recommendation systems, MapReduce |
| [practical_python_examples.md](practical_python_examples.md) | Runnable numpy patterns including SRM check |
| [codebasics_key_takeaways.md](codebasics_key_takeaways.md) | Official Codebasics key takeaways |
| [statistics_interview_questions.md](statistics_interview_questions.md) | High-priority conceptual questions (CLT, p-value, multicollinearity, A/B, outliers) |
| [statistics_interview_answers.md](statistics_interview_answers.md) | Concise answers to the conceptual questions |
| [practical_interview_questions.md](practical_interview_questions.md) | Coding-style questions |
| [practical_interview_solutions.md](practical_interview_solutions.md) | Working Python solutions with notes and edge-case handling |
| [probability_theory.md](probability_theory.md) | Probability rules, Bayes, total probability, expected value and variance, counting |
| [distributions.md](distributions.md) | Distribution reference table, chooser diagram, worked examples |
| [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md) | Sampling bias, CLT, SE, bootstrap, confidence intervals |
| [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md) | ANOVA, chi-square, Fisher's exact, permutation and rank tests, multiple testing |
| [regression_correlation.md](regression_correlation.md) | Correlation, OLS, diagnostics, prediction intervals, nonlinear regression |
| [bayesian_methods.md](bayesian_methods.md) | Bayesian updating, Beta-Binomial, Thompson sampling, naive Bayes and its variants |
| [descriptive_statistics_extras.md](descriptive_statistics_extras.md) | Five-number summary, fences, skewness, covariance, choosing a center |
| [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md) | z vs t, worked z, t and paired tests, estimates, Type I/II errors |
| [model_evaluation_metrics.md](model_evaluation_metrics.md) | Regression and classification metrics, cross-validation, bias-variance, regularization |
| [clustering_anomaly_detection.md](clustering_anomaly_detection.md) | DBSCAN, silhouette, Isolation Forest, choosing a clustering method |
| [math_foundations.md](math_foundations.md) | Linear algebra and calculus for statistics and ML |
| [interview_qa_extended.md](interview_qa_extended.md) | 45 more interview Q&As |

## Book Notes: Practical Statistics for Data Scientists (2nd ed.)

| File | Description |
|------|-------------|
| [Index](docs/pdf_notes/practical_statistics_for_data_scientists/README.md) | Chapter map, study order, links to code |
| [Ch 1 EDA](docs/pdf_notes/practical_statistics_for_data_scientists/ch01_exploratory_data_analysis.md) | Data types, location, variability, distributions, correlation |
| [Ch 2 Sampling](docs/pdf_notes/practical_statistics_for_data_scientists/ch02_data_and_sampling_distributions.md) | Bias, sampling distributions, bootstrap, CIs, distributions |
| [Ch 3 Experiments](docs/pdf_notes/practical_statistics_for_data_scientists/ch03_experiments_and_significance_testing.md) | A/B tests, permutation tests, p-values, t-tests, multiple testing, ANOVA, chi-square, bandits, power |
| [Ch 4 Regression](docs/pdf_notes/practical_statistics_for_data_scientists/ch04_regression_and_prediction.md) | Simple and multiple regression, factors, interpretation, diagnostics, splines |
| [Ch 5 Classification](docs/pdf_notes/practical_statistics_for_data_scientists/ch05_classification.md) | Naive Bayes, LDA, logistic regression, metrics, imbalanced data |
| [Ch 6 Statistical ML](docs/pdf_notes/practical_statistics_for_data_scientists/ch06_statistical_machine_learning.md) | KNN, trees, bagging, random forest, boosting |
| [Ch 7 Unsupervised](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md) | PCA, K-means, hierarchical, model-based clustering, scaling |
| [Interview Q&A](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md) | 50 questions with answers |
| [code/](code/README.md) | 16 runnable Python scripts + [requirements.txt](requirements.txt) |

## Topics Covered (aligned with common StrataScratch / FAANG questions)

### Descriptive
- Mean, median, mode (when to prefer each)
- Variance, standard deviation, IQR
- Normal distribution & empirical rule
- Outlier detection: Z-score, IQR, modified z-score (MAD)
- Numerically stable online mean & variance (Welford)

### Inferential & Probability
- Central Limit Theorem
- Confidence intervals & margin of error (sample-size scaling)
- Hypothesis testing workflow
- p-values (definition and effect of sample size)
- Type I / Type II errors and power
- One-sample and two-sample Z-tests, t-tests
- Exact binomial test (minimum-likelihood definition)
- Comparing two Poisson rates (log rate ratio)
- Chi-squared tests
- Multicollinearity detection (correlation matrix, VIF)
- A/B testing (design, analysis, network effects, CUPED, SRM, deterministic bucketing)
- Relative lift confidence intervals (delta method)
- Bayes’ rule for rare-event detectors
- Expected value of sequential decision problems (dice game)
- Regression discontinuity designs
- Sampling bias types

### Added from Practical Statistics for Data Scientists
- Robust estimates (trimmed mean, MAD), density plots, hexbin and contour plots, contingency tables
- Selection bias, regression to the mean, bootstrap, sampling distributions
- Distributions: binomial, Poisson, exponential, Weibull, t, chi-square, F; QQ-plots and long tails
- Permutation tests, Welch t-test, ANOVA, Fisher's exact test, multiple testing (Bonferroni, Holm, FDR), degrees of freedom
- Multi-arm bandits, power and sample size
- Regression diagnostics, confidence vs prediction intervals, dummy coding, interactions, splines and GAMs
- Naive Bayes, LDA, logistic regression, ROC/AUC, lift, imbalanced data
- KNN, decision trees, random forests, boosting (XGBoost)
- PCA, K-means, hierarchical clustering, Gaussian mixtures, Gower's distance

### Added in round 2 (Krish Naik notes, Nrish_Karik_SataDience)
- PMF/PDF/CDF, Bernoulli median and mode, uniform, log-normal, power law, Pareto, Box-Cox and Yeo-Johnson
- Five-number summary with fences, skewness and quartile gaps, covariance worked example
- z vs t decision, worked z, t and paired tests, point vs interval estimates
- MAE/MSE/RMSE, adjusted R², F-beta, cross-validation types, OOB, bias-variance, ridge/lasso/elastic net
- DBSCAN, silhouette score, Isolation Forest
- Vectors, projections, eigenvectors, PCA geometry, OLS derivation, gradient descent

### Modeling / Systems
- Ordinary least squares with standard errors
- Weighted least squares
- Ridge regression (unpenalized intercept)
- Variance Inflation Factor
- Recommendation system design (candidate generation, ranking, evaluation)
- MapReduce join + top-N performers

## External Sources

- StrataScratch statistics & probability articles and questions
- Codebasics Math & Stats takeaway PDFs
- Practical coding-style statistics interview questions
- *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020)
- [yash9614/Nrish_Karik_SataDience](https://github.com/yash9614/Nrish_Karik_SataDience) Stats and ML folders (Krish Naik notes)

## Related Repository

Practical NLP notes and solved notebooks: [yash9614/grnd_a](https://github.com/yash9614/grnd_a)

---

**Last updated**: December 2026
