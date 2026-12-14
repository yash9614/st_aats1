# Interview Questions — Practical Statistics for Data Scientists

> Questions I wrote from the book's concepts, with short answers in my own words. Each one links back to the chapter notes. See also the repo's [statistics_interview_questions.md](../../../statistics_interview_questions.md) and [codebasics_statistics_interview_questions.md](../../../codebasics_statistics_interview_questions.md).

## EDA (Ch 1)

1. **When would you report the median instead of the mean?** For skewed data or data with outliers, such as income or house prices. The median is robust, and the mean gets pulled by extreme values.
2. **What is a trimmed mean, and why use it?** It averages the data after dropping a fixed share of the smallest and largest values. It is a compromise between the mean's efficiency and the median's robustness.
3. **Why divide the sample variance by $n-1$?** The deviations are measured from $\bar x$, which is itself estimated from the data. That costs one degree of freedom, and dividing by $n$ would underestimate $\sigma^2$.
4. **Name robust measures of spread.** The IQR and the median absolute deviation (MAD). For normal data, $\sigma\approx1.4826\,\text{MAD}$.
5. **Can two variables be strongly related but have $r \approx 0$?** Yes. Pearson's $r$ only captures linear association. A U-shape is the classic example.
6. **How would you visualize 1M points of two numeric variables?** With hexagonal binning or contour/density plots, because a scatterplot overplots.

## Sampling (Ch 2)

7. **What is the difference between SD and standard error?** The SD measures the spread of individual values. The SE measures the spread of a statistic, such as the mean, across samples: $s/\sqrt n$.
8. **Explain the bootstrap and one limitation.** Resample the data with replacement and recompute the statistic many times to get its sampling distribution. Limitation: it can't compensate for a small or biased sample.
9. **What is selection bias? Give examples.** The data is non-representative because of how it was chosen. Examples are survivorship, data snooping, and stopping a test early when the results look good.
10. **What is regression to the mean?** Extreme measurements tend to be followed by more average ones, because part of the extremeness was luck.
11. **Does the CLT mean the data becomes normal for large $n$?** No. The *sampling distribution of the mean* becomes approximately normal. The data's own distribution doesn't change.
12. **Which distribution models time between arrivals? Failures with a rising hazard?** Exponential, and Weibull with shape greater than 1.
13. **When is the normal approximation to the binomial reasonable?** When $np$ and $n(1-p)$ are both reasonably large, roughly 10 or more.

## Experiments and testing (Ch 3)

14. **Why is a control group needed in an A/B test?** Without it, you can't separate the treatment effect from time trends and other outside influences.
15. **Define a p-value. What does it *not* tell you?** It is $P(\text{a result this extreme}\mid H_0)$. It doesn't give the probability that $H_0$ is true, and it doesn't measure the size of the effect.
16. **How does a permutation test work?** Pool the groups, shuffle, re-split into groups of the original sizes, and recompute the statistic. The p-value is the share of shuffled results at least as extreme as the observed one.
17. **You ran 20 tests and one is significant at 0.05. What now?** Expect about one false positive by chance, since $1-0.95^{20}\approx 64\%$. Use Bonferroni, Holm or FDR, or confirm on a holdout set or in a new test.
18. **When would you use ANOVA instead of t-tests?** With three or more groups. One omnibus F-test avoids inflating the Type I error across many pairwise tests.
19. **Chi-square vs Fisher's exact test?** Both test independence in contingency tables. Use Fisher's when the expected counts are small (below about 5).
20. **What is a multi-arm bandit, and when is it better than an A/B test?** It shifts traffic toward better-performing arms as data comes in (epsilon-greedy, Thompson sampling). It's better when the cost of showing an inferior variant matters more than a clean estimate of the effect.
21. **Which four quantities are linked in a power analysis?** Effect size, sample size, alpha and power. Fix three and the fourth follows.
22. **Type I vs Type II error?** Type I is a false positive (probability $\alpha$). Type II is a false negative (probability $\beta$). Power is $1-\beta$.

## Regression (Ch 4)

23. **Confidence interval vs prediction interval?** A CI covers the uncertainty about a mean or coefficient. A prediction interval covers a single new value, so it also includes the individual error and is wider.
24. **Why use $P-1$ dummies for a factor with $P$ levels?** With an intercept, all $P$ dummies would be perfectly collinear.
25. **A coefficient has the "wrong" sign. Why might that be?** Correlated predictors or a confounder. The coefficient is the effect with the other predictors held fixed, as in the bedrooms vs square footage example.
26. **How do you detect multicollinearity?** With a correlation matrix and the VIF, $1/(1-R_j^2)$. Values above about 5–10 are a concern.
27. **What are leverage and Cook's distance?** Leverage (the hat value) measures how unusual a record's predictors are. Cook's distance combines leverage and residual size to measure how much the record changes the fit.
28. **What is heteroskedasticity, and why does it matter?** Residual variance that is not constant. The coefficients stay unbiased, but the standard errors and p-values are wrong. Use WLS or robust SEs.
29. **How do you handle a nonlinear relationship?** Polynomial terms, splines (with knots), or a GAM. Use partial residual plots to spot it.
30. **How do you compare regression models?** Cross-validated RMSE, adjusted $R^2$, AIC or BIC. Prefer the simpler model when they are close.

## Classification (Ch 5)

31. **Why is naive Bayes "naive"?** It assumes predictors are independent given the class. The probabilities come out biased, but the rankings are often useful.
32. **How do you interpret a logistic coefficient?** As a change in log-odds. $e^{b}$ is the odds ratio for a one-unit increase in the predictor.
33. **Why is accuracy misleading for imbalanced data?** With 1% positives, always predicting 0 gives 99% accuracy. Use recall, precision, AUC or lift instead.
34. **What does AUC measure?** The probability that a randomly chosen positive is ranked above a randomly chosen negative. 0.5 is random and 1 is perfect.
35. **Precision vs recall trade-off?** Lowering the cutoff raises recall but lowers precision. Choose the cutoff based on the business costs.
36. **Name techniques for imbalanced classes.** Undersampling, oversampling, up- or down-weighting, SMOTE, cost-based cutoffs, and metrics like AUC and lift.
37. **LDA vs logistic regression?** LDA assumes normal predictors with a shared covariance matrix. Logistic regression makes fewer distributional assumptions and is more common today.

## Statistical ML (Ch 6)

38. **Why standardize the predictors for KNN?** Distances are dominated by large-scale variables.
39. **How do you choose K in KNN?** By validation. A small K overfits and a large K oversmooths.
40. **Gini vs entropy?** Both measure node impurity and usually lead to similar splits. Gini is slightly cheaper to compute.
41. **Why prune a decision tree?** A fully grown tree memorizes noise. Prune with a minimum leaf size or a complexity parameter chosen by cross-validation.
42. **Bagging vs boosting?** Bagging fits models in parallel on bootstrap samples and averages them, which reduces variance. Boosting fits models sequentially on the remaining errors, which reduces bias and needs regularization.
43. **What makes a random forest "random"?** Bootstrap samples of the rows, plus a random subset of the features at each split. This decorrelates the trees.
44. **What is the OOB error?** The error on each tree's out-of-bag records (about 37% of the data), which gives a built-in validation estimate.
45. **Which XGBoost hyperparameters fight overfitting?** The learning rate (eta), max_depth, subsample, colsample, lambda and alpha (L2 and L1 penalties), plus early stopping.

## Unsupervised (Ch 7)

46. **What does PCA do, and why scale first?** It finds uncorrelated linear combinations of the variables that capture the most variance. Without scaling, high-variance units dominate.
47. **How do you choose the number of principal components?** With a scree plot elbow or a cumulative-variance threshold.
48. **How do you pick K in K-means?** The elbow in within-cluster SS, the silhouette score, and how interpretable and useful the clusters are.
49. **K-means vs hierarchical vs GMM?** K-means is fast, assumes roughly spherical clusters, and needs K up front. Hierarchical gives a dendrogram, needs no K up front, and suits smaller $n$. A GMM gives soft memberships with K chosen by BIC.
50. **How do you cluster mixed numeric and categorical data?** Use Gower's distance with hierarchical clustering or PAM.

---

[⬅ Ch 7](ch07_unsupervised_learning.md) · [Index](README.md)
