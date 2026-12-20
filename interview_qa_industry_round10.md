# Industry-Relevant Statistics Interview Questions (Round 10)

Focused on statistics as used in real Data Science / ML roles. Topics drawn from the ML materials in [Nrish_Karik_SataDience/ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML) (regression, performance metrics, cross-validation, overfitting, regularization, clustering, anomaly detection, PCA) plus standard production DS practice.

All answers are original and interview-ready.

---

## Regression & Assumptions

**1. What are the key assumptions of linear regression? How do you check them?**

Assumptions:
- Linearity of the relationship between X and Y
- Independence of errors
- Homoscedasticity (constant variance of residuals)
- Normality of residuals (mainly for inference)
- No perfect multicollinearity

Checks:
- Residual vs fitted plot (linearity + homoscedasticity)
- Q-Q plot of residuals (normality)
- VIF or correlation matrix (multicollinearity)
- Durbin-Watson for autocorrelation in time series

**2. When would you prefer ridge over lasso, and vice versa?**

- **Ridge (L2)**: When you believe most features are useful and you mainly want to shrink coefficients (handles multicollinearity well). Never sets coefficients exactly to zero.
- **Lasso (L1)**: When you want feature selection (sparse model). Useful with many irrelevant features.
- **Elastic Net**: When you have groups of correlated features.

Always standardize features before applying regularization.

**3. What is the difference between a confidence interval and a prediction interval in regression?**

- Confidence interval: Uncertainty around the estimated mean response at a given X.
- Prediction interval: Uncertainty around a single future observation. Always wider because it includes residual variance.

---

## Model Evaluation & Metrics

**4. You have a heavily imbalanced classification problem (1% positive class). Why is accuracy a bad metric? What would you use instead?**

Accuracy can be high by predicting the majority class. Prefer:
- Precision / Recall / F1 (or F-beta)
- PR-AUC (better than ROC-AUC for imbalance)
- Cost-sensitive metrics aligned with business cost of FP vs FN
- Confusion matrix + threshold tuning

**5. Explain bias-variance tradeoff with a practical example.**

- High bias (underfitting): Model too simple → high train and test error. Fix: more features, less regularization, more complex model.
- High variance (overfitting): Low train error, high test error. Fix: more data, regularization, cross-validation, simpler model, ensembles.

Example: Polynomial regression of increasing degree on noisy data.

**6. What is the purpose of a validation set vs a test set?**

- Validation set: Used during development to tune hyperparameters and select models.
- Test set: Held out completely and used only once for final unbiased performance estimate.

Never tune on the test set.

---

## Cross-Validation

**7. When would you use stratified k-fold instead of regular k-fold?**

When the target is imbalanced (classification) or you want to preserve the distribution of an important categorical variable in every fold.

**8. Why is time-series cross-validation different from regular k-fold?**

You must respect temporal order. Train only on past data and validate on future data. Never randomly shuffle time-series data.

**9. What is out-of-bag (OOB) evaluation in Random Forests?**

Each tree is trained on a bootstrap sample (~63% of data). The remaining ~37% (OOB) can be used as a built-in validation set without needing a separate hold-out.

---

## Clustering & Unsupervised

**10. How do you choose the number of clusters in K-Means?**

- Elbow method (inertia)
- Silhouette score
- Domain knowledge
- Gap statistic

Silhouette is generally preferred over pure elbow.

**11. What are the limitations of K-Means? When would you use DBSCAN instead?**

K-Means limitations:
- Assumes spherical clusters of similar size
- Sensitive to outliers and initialization
- Requires specifying K

DBSCAN is better for:
- Arbitrary shaped clusters
- Noise / outlier detection
- When you don’t know K in advance

**12. How does Isolation Forest detect anomalies?**

It isolates points by randomly partitioning features. Anomalies are easier to isolate (fewer splits needed) and receive higher anomaly scores.

---

## Production & Practical Questions

**13. A model’s offline metrics look great but online A/B test shows no lift. What could be wrong?**

Possible causes:
- Offline metric doesn’t match business metric
- Data leakage in offline evaluation
- Distribution shift between train and production
- Interference / network effects
- Underpowered experiment
- Novelty effect
- Instrumentation bugs

**14. How would you detect and handle multicollinearity in a regression model used for inference?**

Detection: VIF > 5–10, high pairwise correlations, unstable coefficients.

Handling:
- Remove one of the correlated features
- Combine them (PCA, domain-based)
- Use ridge regression (if prediction is the goal)
- For pure inference, prefer removing or combining variables so coefficients remain interpretable

**15. When is the Central Limit Theorem not enough for you to use a normal-based confidence interval?**

- Very small sample size with heavily skewed data
- Discrete / count data with low expected counts
- Heavy tails or extreme outliers
- When the parameter of interest is not a mean (e.g., median, quantile)

In these cases prefer bootstrap, exact tests, or non-parametric methods.

---

## Quick Flashcards

| Question | Short Answer |
|----------|--------------|
| What does a high VIF indicate? | Multicollinearity |
| Preferred metric for imbalanced classification? | PR-AUC or F1 / F-beta |
| Ridge vs Lasso main difference? | Ridge shrinks, Lasso can zero out |
| When to use stratified CV? | Imbalanced classes |
| OOB in Random Forest? | Built-in validation from unused bootstrap samples |
| Prediction interval vs CI? | PI includes residual variance, wider |
| DBSCAN advantage over K-Means? | Arbitrary shapes + noise handling |

---

*These questions are designed for DS / ML interviews where statistical reasoning is applied to modeling, evaluation, and production decisions.*
