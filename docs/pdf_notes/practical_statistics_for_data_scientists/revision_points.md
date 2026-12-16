# Revision Points: Key Ideas from Each Chapter

> **Round 4 addition.** A one-page-per-chapter condensation of the "Key Ideas" boxes and chapter summaries in *Practical Statistics for Data Scientists*, 2nd ed. Everything is rephrased for quick revision; for detail, follow the chapter links. Pair with [MUST_KNOW_CONCEPTS.md](../../../MUST_KNOW_CONCEPTS.md) and the [glossary](glossary.md).

| Chapter | Notes |
|---|---|
| 1 Exploratory Data Analysis | [ch01](ch01_exploratory_data_analysis.md) |
| 2 Data and Sampling Distributions | [ch02](ch02_data_and_sampling_distributions.md) |
| 3 Statistical Experiments and Significance Testing | [ch03](ch03_experiments_and_significance_testing.md) |
| 4 Regression and Prediction | [ch04](ch04_regression_and_prediction.md) |
| 5 Classification | [ch05](ch05_classification.md) |
| 6 Statistical Machine Learning | [ch06](ch06_statistical_machine_learning.md) |
| 7 Unsupervised Learning | [ch07](ch07_unsupervised_learning.md) |

---

## Chapter 1: Exploratory Data Analysis

- **Data types matter** because software uses them to decide how to plot, encode and model a column. The types are numeric (continuous or discrete) and categorical (binary or ordinal).
- **Rectangular data** (rows = records, columns = features) is the basic structure, and the vocabulary differs by field.
- **Location:** the mean is the default but is pulled by outliers. The median and trimmed mean are more robust.
- **Variability:** the variance and SD are standard but outlier-sensitive. The mean absolute deviation, MAD and percentiles are more robust.
- **Distribution:** a frequency table or histogram shows the shape at a glance, a boxplot summarizes it and compares groups, and a density plot smooths the histogram.
- **Categorical data:** summarize with proportions and bar charts. The expected value weights each value by its probability.
- **Correlation:** a standardized measure from −1 to +1 of how two numeric variables move together. Values near zero can occur by chance.
- **Several variables:** hexbin and contour plots for many points, contingency tables for two categorical variables, boxplots or violins for numeric vs categorical.

**Summary idea:** look at the data first. Summaries and plots build the intuition that later modelling depends on.

## Chapter 2: Data and Sampling Distributions

- **Random sampling still matters with big data.** Bias means systematic error from data that doesn't represent the population. Quality often beats quantity.
- **Avoid selection bias** by stating the hypothesis first and using randomization and random sampling. Data mining, data snooping and picking interesting events after the fact all risk bias.
- **Sampling distribution:** how a statistic varies from sample to sample. Estimate it with the bootstrap or with CLT-based formulas, and summarize it with the **standard error**.
- **Bootstrap:** resample with replacement. It works for almost any statistic, including ones with no formula, and averaging bootstrap-model predictions (bagging) beats a single model.
- **Confidence intervals** show an estimate as a range. More data narrows it, and lower confidence narrows it too. The bootstrap is a general way to build one.
- **Normal distribution:** historically central, because it made uncertainty computable. Raw data is usually not normal, but errors, averages and totals often are. z-scores put data on a standard scale.
- **Long tails:** assuming normality underestimates extreme events.
- **t-distribution:** a family of normal-like curves with heavier tails, used for means, differences of means and regression coefficients.
- **Binomial:** yes/no outcomes; approximately normal for large $n$ when $p$ isn't near 0 or 1.
- **Chi-square and F:** chi-square measures how far counts depart from a null model; F compares variation due to factors with overall variation.
- **Poisson family:** Poisson for event counts at a constant rate, exponential for the time between events, Weibull when the rate changes over time.

**Summary idea:** random selection reduces bias, and sampling distributions, from formulas or the bootstrap, quantify the error that comes from random variation.

## Chapter 3: Statistical Experiments and Significance Testing

- **A/B testing:** groups are treated identically except for the treatment, and assignment should be random.
- **Null hypothesis:** the "nothing special happened" model. A test asks whether the observed effect is plausible under it.
- **Permutation test:** pool, shuffle, split, recompute, repeat, then see where the observed statistic falls.
- **p-value:** the probability of results at least as extreme as observed, if the null is true. **Alpha** is the threshold for calling a result unusual. Formal significance testing matters less in data science than in published research.
- **t-tests:** before computers, standardized statistics were compared with reference distributions. The t-statistic is the classic example.
- **Multiple testing:** many comparisons raise the chance of chance findings. Adjust p-values, and in data mining use labelled holdout data.
- **Degrees of freedom:** part of standardizing statistics for t and F reference distributions, and the reason a factor gets $P-1$ dummies.
- **ANOVA:** extends A/B comparisons to several groups and splits variation into treatment, interaction and error components.
- **Chi-square:** tests whether counts fit independence, using the chi-square reference distribution.
- **Bandits:** adapt traffic towards better treatments during the experiment, reducing exposure to inferior ones and handling many treatments.
- **Power and sample size:** decide in advance the effect to detect, the power and alpha, and the test.

**Summary idea:** randomization supports causal conclusions, and resampling lets you judge how much chance alone could explain, without heavy formalism.

## Chapter 4: Regression and Prediction

- Regression fits a line (or hyperplane) between predictors and a response, producing **fitted values** and **residuals**, usually by least squares. It serves both **prediction** and **explanation**.
- **Multiple regression:** judge with RMSE and $R^2$. Coefficient SEs show how reliable each variable's contribution is. Stepwise selection automates variable choice, and weighted regression lets some records count more.
- **Prediction:** don't extrapolate beyond the data. Confidence intervals describe coefficients or means; prediction intervals describe single new values and are wider. Both can be bootstrapped.
- **Factors:** encode with $P-1$ dummies. Factors with many levels may need grouping, and ordered factors can be a single numeric variable.
- **Interpretation:** correlated predictors make individual coefficients unstable or counter-intuitive. Watch for multicollinearity, confounders and interactions.
- **Diagnostics:** look for outliers, influential points, heteroskedasticity, non-normal or correlated errors, and nonlinearity (partial residual plots).
- **Nonlinear fits:** polynomials, splines (smooth pieces joined at knots) and GAMs (which choose the smoothness automatically).

## Chapter 5: Classification

- **Naive Bayes:** full Bayesian classification needs probabilities for every combination of predictors, which is impractical. Naive Bayes assumes predictors are independent given the class, which works surprisingly well for prediction.
- **Discriminant analysis:** an early classifier that finds linear combinations of predictors separating the classes, using the covariance structure.
- **Logistic regression:** like linear regression but with a logit link, fitted by maximum likelihood. Coefficients are in log-odds. Judge it with deviance, AIC and classification metrics.
- **Evaluation:** the confusion matrix gives accuracy, precision, recall and specificity. ROC curves and AUC measure ranking across cutoffs. Lift shows how much better than random the top-scored records are.
- **Imbalanced data:** accuracy misleads. Use undersampling, oversampling or weights, synthetic generation (SMOTE), cost-based cutoffs, and look at the predictions.

## Chapter 6: Statistical Machine Learning

- **KNN:** predicts from the nearest records. Needs scaling, a distance metric and a choice of K, and can act as a feature generator.
- **Trees:** split recursively to make nodes purer, stop or prune to avoid overfitting, predict averages for regression, and are easy to explain but unstable alone.
- **Bagging and random forests:** average many trees fitted on bootstrap samples. Forests also sample predictors at each split, which decorrelates the trees. They give variable importance and have a few hyperparameters.
- **Boosting:** builds trees in sequence, each correcting the previous ones' errors. XGBoost adds regularization and many tuning options, usually set by cross-validation.

## Chapter 7: Unsupervised Learning

- **PCA:** combines numeric predictors into uncorrelated components ordered by variance. Loadings show how components relate to the original variables. Correspondence analysis plays a similar visual role for categorical data.
- **K-means:** assigns records to the nearest of K centres and updates the centres. Choose K with the elbow or other criteria, and interpret clusters by their centres.
- **Hierarchical clustering:** merges the closest clusters step by step and displays the merges in a dendrogram. The linkage rule defines the distance between clusters.
- **Model-based clustering:** assumes clusters come from different distributions (usually normal) and picks the number of clusters by balancing fit against the number of parameters.
- **Scaling:** put variables on comparable scales (standardization) so that no variable dominates just because of its units. Gower's distance handles mixed data.

**Summary idea:** PCA and K-means are the main tools for reducing numeric data, and both need scaling. When clusters are well separated, all methods agree. Hierarchical clustering handles mixed types and gives a dendrogram, model-based clustering has a statistical foundation, and K-means scales to very large data.
