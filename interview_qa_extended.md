# Extended Interview Q&A (45 questions)

> These cover the topics added in round 2: distributions and transformations, descriptive extras, z and t tests, model evaluation, regularization, clustering and anomaly detection, and math foundations. They draw on the Krish Naik notes in [Nrish_Karik_SataDience](https://github.com/yash9614/Nrish_Karik_SataDience) ([Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats), [ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML)). Questions and answers are in my own words. For more, see the [PSDS interview Q&A (50)](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md) and [statistics_interview_questions.md](statistics_interview_questions.md).

## Descriptive statistics

1. **Why is the sample variance divided by $n-1$?** Deviations are measured from $\bar x$, which is estimated from the same data, so one degree of freedom is used up. Dividing by $n$ would underestimate $\sigma^2$ on average.
2. **How do you find outliers with the five-number summary?** Compute the IQR $=Q_3-Q_1$ and flag points outside $[Q_1-1.5\,IQR,\ Q_3+1.5\,IQR]$. See [descriptive_statistics_extras.md](descriptive_statistics_extras.md).
3. **In a right-skewed distribution, how are the mean, median and mode ordered?** Mean > median > mode, and the upper quartile gap is larger: $Q_3-Q_2 > Q_2-Q_1$.
4. **Which measure would you use to impute missing values?** The mode for categorical columns, the median for skewed numeric columns, and the mean for roughly symmetric numeric columns.
5. **Covariance vs correlation?** Covariance has units and no fixed range. Correlation is covariance divided by both SDs, so it is unitless and lies in $[-1,1]$.
6. **What does $\operatorname{Cov}(X,X)$ equal?** $\operatorname{Var}(X)$.
7. **How does the number of histogram bins affect interpretation?** Too few bins hide structure such as multimodality, and too many show noise. Try several bin counts or use a KDE.

## Probability and distributions

8. **PMF vs PDF vs CDF?** A PMF gives $P(X=x)$ for discrete variables. A PDF gives density, and probability is the area under it. The CDF gives $P(X\le x)$ for both, and for continuous variables the PDF is its derivative.
9. **Why is $P(X=a)=0$ for a continuous variable?** A single point has zero width, so the area under the PDF there is zero.
10. **What is the mean and variance of a Bernoulli(p)?** Mean $p$, variance $p(1-p)$. The variance is largest at $p=0.5$.
11. **When would you model data as Poisson?** For counts of independent events in a fixed interval at a constant rate, such as customers per hour at a bank. Check that mean ≈ variance.
12. **What are the mean and variance of U(a, b)?** $(a+b)/2$ and $(b-a)^2/12$. For U(10, 40), $P(X\ge20)=20/30\approx0.67$.
13. **What is a log-normal distribution? Give examples.** $\log X$ is normal. Incomes, time spent reading articles, city sizes. Taking logs makes it symmetric.
14. **What is a power-law or Pareto distribution and the 80/20 rule?** A heavy-tailed distribution where a few items account for most of the total, such as wealth, word frequencies or website traffic. It looks linear on a log-log plot.
15. **How can you make skewed data more normal?** Log, square-root, Box-Cox (positive values only) or Yeo-Johnson (handles negatives). Check the result with a QQ-plot.
16. **How do you check whether data is normal?** A QQ-plot, a histogram or KDE, skewness and kurtosis, and formal tests such as Shapiro-Wilk or Kolmogorov-Smirnov. With big $n$, formal tests reject even tiny departures.
17. **What does the empirical rule say?** For a normal distribution, about 68%, 95% and 99.7% of values lie within 1, 2 and 3 SDs of the mean.

## Inference and testing

18. **Point estimate vs interval estimate?** A single value, such as $\bar x$, vs a range with stated confidence, such as a 95% CI.
19. **When do you use a z-test vs a t-test?** A z-test when σ is known and $n\ge30$. Otherwise a t-test, with $df=n-1$.
20. **A sample of 36 has mean 169.5, the claimed mean is 168 and σ = 3.9. Test at 5%.** $z = 1.5/0.65 = 2.31 > 1.96$ and $p\approx0.021$, so reject $H_0$.
21. **Why does the t distribution have heavier tails than the normal?** Using $s$ instead of $\sigma$ adds uncertainty, especially for small $n$. As $df\to\infty$, t approaches z.
22. **Paired or two-sample t-test for before/after data?** Paired. It removes the between-subject variation, which gives far more power.
23. **Explain Type I vs Type II errors with the court analogy.** Type I is convicting an innocent person (rejecting a true $H_0$). Type II is freeing a guilty one (failing to reject a false $H_0$).
24. **"We fail to reject $H_0$". Why not "accept $H_0$"?** Absence of evidence is not evidence of absence. The test may simply lack power.
25. **What does a 95% CI that excludes $\mu_0$ tell you?** A two-sided test at $\alpha=0.05$ would reject $H_0:\mu=\mu_0$.

## Model evaluation and regularization

26. **MAE vs MSE vs RMSE?** MAE is robust and in the original units. MSE is differentiable but in squared units and punishes outliers. RMSE is in the original units and still punishes large errors.
27. **Why can $R^2$ mislead, and what fixes it?** $R^2$ never decreases when you add predictors. Adjusted $R^2$ penalizes the number of predictors, and cross-validated error is best of all.
28. **Precision vs recall: which matters for spam filtering and which for cancer screening?** Precision for spam, because you don't want to lose real mail. Recall for cancer screening, because you don't want to miss a patient.
29. **What is the F-beta score?** $(1+\beta^2)\frac{PR}{\beta^2P+R}$. $\beta>1$ weights recall more, and $\beta<1$ weights precision more.
30. **Name the cross-validation types and when to use each.** K-fold is the default. Stratified k-fold for imbalanced classes. LOOCV for tiny data. Time-series split for temporal data, never shuffled.
31. **How do you recognize overfitting?** Very low training error but much higher validation error, i.e. high variance. Underfitting means both errors are high (high bias).
32. **What is the bias-variance decomposition?** Expected error = bias² + variance + irreducible noise.
33. **Ridge vs lasso?** Ridge (L2) shrinks all coefficients and handles multicollinearity. Lasso (L1) zeroes some coefficients out, so it selects features. Elastic net combines the two.
34. **Why standardize before regularizing?** The penalty depends on coefficient size, which depends on each feature's scale.
35. **What is the out-of-bag score?** For a random forest, it's the accuracy on rows each tree didn't see in its bootstrap sample, a free validation estimate.

## Clustering and anomaly detection

36. **When does DBSCAN beat K-means?** Non-convex clusters such as moons or rings, an unknown number of clusters, and data with noise or outliers.
37. **What are core, border and noise points in DBSCAN?** A core point has at least `min_samples` points within $\varepsilon$. A border point is within $\varepsilon$ of a core point. A noise point is neither.
38. **How do you choose eps for DBSCAN?** Use the k-distance plot elbow, with k = min_samples, and scale the data first.
39. **Define the silhouette score.** $s=(b-a)/\max(a,b)$, where $a$ is the mean distance to the point's own cluster and $b$ is the mean distance to the nearest other cluster. The range is −1 to 1, and higher is better.
40. **How does Isolation Forest detect anomalies?** Random splits isolate anomalies quickly, so a short average path length gives a high anomaly score, $s=2^{-E[h(x)]/c(m)}$.
41. **K-means vs hierarchical clustering?** K-means needs K, is fast, and suits big data. Hierarchical needs no K, gives a dendrogram, and suits small data.

## Math foundations

42. **What is an eigenvector, and why does PCA use them?** A direction that a matrix only stretches, $A\mathbf u=\lambda\mathbf u$. The covariance matrix's eigenvectors are the directions of maximum variance, and the eigenvalues are those variances.
43. **Feature extraction vs feature selection?** Extraction, like PCA, creates new combined features. Selection, like lasso or correlation filtering, keeps a subset of the original features.
44. **Derive the OLS slope for simple regression.** Set $\partial/\partial\beta_0$ and $\partial/\partial\beta_1$ of the SSE to 0. This gives $\beta_1=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2}$ and $\beta_0=\bar y-\beta_1\bar x$. See [math_foundations.md](math_foundations.md).
45. **Why doesn't logistic regression use MSE?** MSE with a sigmoid gives a non-convex cost with local minima. Log-loss is convex and is the maximum-likelihood objective.

---

[ROADMAP](ROADMAP.md) · [Must-know](MUST_KNOW_CONCEPTS.md) · [README](README.md)
