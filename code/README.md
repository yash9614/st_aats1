# Code — Practical Statistics for Data Scientists (Python)

Runnable Python scripts for each chapter of *Practical Statistics for Data Scientists*, 2nd ed. They use synthetic data (fixed random seeds), so no downloads are needed.

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python code/01_eda_location_variability.py
```

| Script | Chapter | What it shows |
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

Each script prints its results, and a few use `assert` to check a known answer. Tested with Python 3.13, numpy 2.5, scipy 1.18, pandas 3.1, statsmodels 0.15 and scikit-learn 1.10.

Chapter notes: [docs/pdf_notes/practical_statistics_for_data_scientists/](../docs/pdf_notes/practical_statistics_for_data_scientists/README.md)
