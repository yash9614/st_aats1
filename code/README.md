# Code — Practical Statistics for Data Scientists (Python)

Runnable Python scripts. 01–10 follow the chapters of *Practical Statistics for Data Scientists*, 2nd ed. 11–16 cover the round-2 topics from the Krish Naik notes in [Nrish_Karik_SataDience](https://github.com/yash9614/Nrish_Karik_SataDience). 17–18 reproduce the round-3 [casebook](../stats_casebook_worked_problems.md), adapted from the Krish Naik "Complete Statistics" folder, and 19 simulates the [PSDS deep dives](../docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md). 20–22 reproduce the round-4 [worked examples](../worked_examples_book_round4.md) from *Practical Statistics for Data Scientists*. 23 checks the numerical answers in the round-5 [question bank](../interview_qa_round5.md). They use synthetic data (fixed random seeds), so no downloads are needed.

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python code/01_eda_location_variability.py
```

| Script | Chapter / source | What it shows |
|--------|---------|---------------|
| [01_eda_location_variability.py](01_eda_location_variability.py) | 1 | Mean vs median vs trimmed mean, SD vs MAD and IQR, frequency table, Pearson vs Spearman, expected value |
| [02_distributions.py](02_distributions.py) | 2 | Normal, t, binomial (plus normal approximation), Poisson, exponential, Weibull, chi-square, F, QQ check |
| [03_bootstrap_ci_clt.py](03_bootstrap_ci_clt.py) | 2 | CLT simulation, SE formula vs bootstrap, percentile and BCa CIs, coverage check |
| [04_permutation_test.py](04_permutation_test.py) | 3 | Permutation test (manual and scipy), Welch t, Mann–Whitney, conversion-rate permutation |
| [05_anova_chisquare_multiple_testing.py](05_anova_chisquare_multiple_testing.py) | 3 | One-way ANOVA (F and permutation), Kruskal–Wallis, chi-square, Fisher exact, Bonferroni/Holm/BH |
| [06_power_sample_size_bandit.py](06_power_sample_size_bandit.py) | 3 | Sample size for CTR lifts, power (analytic and simulated), Thompson sampling vs epsilon-greedy |
| [07_regression_diagnostics.py](07_regression_diagnostics.py) | 4 | Multiple regression with dummies, CI vs PI, VIF, leverage and Cook's D, Breusch–Pagan, WLS, CV RMSE, polynomial and spline |
| [08_classification_metrics.py](08_classification_metrics.py) | 5 | Naive Bayes, LDA, logistic (plus odds ratios), confusion metrics, ROC/AUC, lift, cutoffs, class weights |
| [09_knn_trees_ensembles.py](09_knn_trees_ensembles.py) | 6 | KNN with and without scaling and choice of K, full vs pruned tree, random forest OOB and importance, boosting grid search |
| [10_pca_clustering.py](10_pca_clustering.py) | 7 | PCA loadings and explained variance, K-means elbow and silhouette, hierarchical linkages, GMM with BIC |
| [11_descriptive_five_number_skew.py](11_descriptive_five_number_skew.py) | KN Stats | Five-number summary and fences ((n+1) percentile rule), percentile rank, skewness vs quartile gaps, covariance |
| [12_z_t_tests_worked_examples.py](12_z_t_tests_worked_examples.py) | KN Stats | Two- and one-tailed z-tests, one-sample t, statsmodels ztest, paired vs Welch, t vs z critical values, CI |
| [13_distributions_transformations.py](13_distributions_transformations.py) | KN Stats | Uniform (continuous and discrete), Bernoulli, log-normal, Pareto 80/20, log-log slope, Box-Cox, Yeo-Johnson, PDF = dCDF/dx |
| [14_model_evaluation_cv_regularization.py](14_model_evaluation_cv_regularization.py) | KN ML | MAE/MSE/RMSE, adjusted R², precision/recall/F1/F-beta, KFold/Stratified/TimeSeries/LOOCV, bias-variance, RidgeCV/LassoCV/ElasticNetCV |
| [15_clustering_anomaly_detection.py](15_clustering_anomaly_detection.py) | KN ML | DBSCAN vs K-means on moons, core/border/noise points, silhouette by hand, Isolation Forest scores |
| [16_ols_gradient_descent_pca_math.py](16_ols_gradient_descent_pca_math.py) | KN Stats/ML | OLS closed form vs gradient descent vs matrix form, R² = 1 − SSR/SST, PCA via eigen-decomposition and projection |
| [17_casebook_inferential_tests.py](17_casebook_inferential_tests.py) | KN Complete Statistics | Two-tailed z-test, z vs t CIs, one-proportion z, chi-square GOF, tips chi-square by hand vs scipy (Yates), ANOVA table by hand + Tukey HSD, paired t, OLS slope test, A/B (Welch t, chi-square, Fisher) |
| [18_descriptive_casebook_outliers.py](18_descriptive_casebook_outliers.py) | KN Complete Statistics | Population vs sample variance and CV, quartile methods, page-load outlier and log, z-score masking vs IQR vs MAD, kurtosis, Simpson's paradox |
| [19_book_gap_simulations.py](19_book_gap_simulations.py) | 1–4 | Vast search effect and target shuffling, regression to the mean, SRS vs stratified vs cluster vs systematic SEs, weighted median, failure-rate CI and rule of three, two-way ANOVA with interaction |
| [20_worked_examples_descriptive.py](20_worked_examples_descriptive.py) | 1–2 | Location and weighted estimates, SD vs robust spread, bin width, correlation caveats, expected value, contingency table and Cramér's V, bootstrap median CI, SE vs n, binomial/Poisson/exponential/Weibull, long tails, non-response bias, CLT |
| [21_worked_examples_inference.py](21_worked_examples_inference.py) | 3–4 | A/B two-proportion test and CI, sample size, exhaustive vs random permutation, Bonferroni/Holm/BH, ANOVA with eta-squared and Tukey, chi-square by resampling, degrees of freedom, regression CI vs PI, sign flip, confounding, WLS, robust SEs |
| [22_worked_examples_ml_unsupervised.py](22_worked_examples_ml_unsupervised.py) | 5–7 | Confusion metrics, naive Bayes by hand, LDA vs logistic, odds ratios, AUC by pairs, gains and lift, cutoffs and costs, KNN scaling and distances, impurity, tree depth, forest importance, PCA scaling, K-means and linkage, Gower, correspondence residuals |
| [23_round5_answer_checks.py](23_round5_answer_checks.py) | Round 5 | Checks the numerical answers in the round-5 question bank (probability, descriptive, distributions, CIs, tests, odds ratios, Bayesian update) |
| [24_round6_answer_checks.py](24_round6_answer_checks.py) | Round 6 | Checks the numerical answers in the round-6 practical question bank and concepts page (business metrics, surveys, estimation, experiments, rank tests, model evaluation, forecasting, decisions); deterministic, fixed seeds |
| [25_stats_math_worked_examples.py](25_stats_math_worked_examples.py) | Round 7 | Checks the worked numbers added from the Nrish_Karik_SataDience/Stats notes: vectors, cosine similarity, projection, matrices, transformations, inverse, eigenvalues, gradient descent steps, card probability, binomial, Poisson and adjusted R²; deterministic |
| [26_round8_distributions_inference.py](26_round8_distributions_inference.py) | Round 8 | Checks Bernoulli, z-scores, uniform, log-normal, Pareto, QQ quantiles, the CLT simulation, the confidence interval, the coin p-value and Type II errors; deterministic |
| [27_round8_bayes_tests_pca.py](27_round8_bayes_tests_pca.py) | Round 8 | Checks the Bayes problems, Spearman table, PCA by hand, multiple regression and the train/test split; deterministic |
| [28_round9_practical_distributions.py](28_round9_practical_distributions.py) | Round 9 | Verifies all 14 practical distribution examples (Normal, Binomial/Poisson/Normal GOF, Geometric/NegBin, Hypergeometric, Exponential/SciPy trap, Gamma, Weibull, Rule of Three, Log/Box-Cox/Yeo-Johnson, Beta, Student's t, Chi-square variance CI, Iris ANOVA, large-n normality trap); deterministic |
| [29_round9_interview_checks.py](29_round9_interview_checks.py) | Round 9 | Verifies numerical answers in the Round 9 interview Q&A bank (log-normal back-transform bias, FWER, SRM, CUPED, Bayes base-rate, Z-score masking vs IQR, 3-region CV); deterministic |
| [30_round12_pdf_interview_checks.py](30_round12_pdf_interview_checks.py) | Round 12 | Verifies numerical answers in the Round 12 interview Q&A bank (shooting-star complement, die-to-1–7 rejection sampling, two-children conditioning, double-headed coin Bayes, CI coverage, Type I/II rates, power, interaction slopes, VIF, CLT skewness, missing-within-1-SD shares); deterministic |
| [31_round13_scanned_notes_checks.py](31_round13_scanned_notes_checks.py) | Round 13 | Verifies numerical answers in the Round 13 Q&A bank from scanned probability notes (counting by enumeration, Bayes posteriors, expectations, distribution probabilities, covariance, waiting times by simulation) |
| [32_from_scratch_interview_checks.py](32_from_scratch_interview_checks.py) | Review feedback | From-scratch interview implementations without `scipy.stats`: permutation tests, bootstrap percentile CIs, OLS, Welch t-test and two-proportion z-test (with normal and t tails), confusion-matrix metrics and ROC-AUC, weighted statistics, IQR flags and SRM chi-square; self-checking with assertions; stdlib + numpy only |
| [33_time_series_basics.py](33_time_series_basics.py) | Review feedback | Worked numbers for [time_series_basics.md](../time_series_basics.md): ACF, seasonal differencing, MAE/RMSE/MAPE/sMAPE/MASE, naive, seasonal-naive, moving-average and SES baselines, and walk-forward validation; stdlib + numpy only |

Each script prints its results, and a few use `assert` to check a known answer. Tested with Python 3.13, numpy 2.6.0, scipy 1.18.1, pandas 3.1.2, statsmodels 0.15.0 and scikit-learn 1.10.0 (pinned in [requirements.txt](../requirements.txt)). Applied projects live in [projects/](../projects/README.md).

Chapter notes: [docs/pdf_notes/practical_statistics_for_data_scientists/](../docs/pdf_notes/practical_statistics_for_data_scientists/README.md)

"KN" means the Krish Naik notes in [Nrish_Karik_SataDience](https://github.com/yash9614/Nrish_Karik_SataDience) (Stats and ML folders). "KN Complete Statistics" means the [Complete Statistics folder](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics) of krishnaik06/The-Grand-Complete-Data-Science-Materials. See the [ROADMAP](../ROADMAP.md) for where each script fits.
