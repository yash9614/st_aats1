# Chapter 6 — Statistical Machine Learning

> Summary notes in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020). Code: [09_knn_trees_ensembles.py](../../../code/09_knn_trees_ensembles.py).

These are data-driven methods with no global model structure imposed (unlike linear regression), so they can capture nonlinearity and interactions.

## 1. K-Nearest Neighbors (KNN)

1. Find the K records most similar to the new one.
2. **Classification**: take a majority vote, or the share of 1s as a propensity. **Regression**: average the neighbours' outcomes.

**Distance metrics**:
- Euclidean, $\sqrt{\sum (x_i-u_i)^2}$
- Manhattan, $\sum \lvert x_i-u_i \rvert$
- Mahalanobis, which accounts for correlation between predictors and is computed with the covariance matrix

**Preparing the predictors**:
- **One-hot encode** categorical predictors, keeping all $P$ levels (unlike regression).
- **Standardize** with $z=(x-\bar x)/s$. Otherwise a large-scale variable such as income dominates the distance.

**Choosing K**:
- A small K overfits (it captures noise). A large K over-smooths.
- Choose K by validation; values between 1 and 20 are typical, and an odd K avoids ties.

**KNN as a feature engine**: add the KNN prediction as a new feature for a second-stage model (a simple form of ensembling).

## 2. Tree models (CART)

- **Recursive partitioning**: at each node, try every predictor and every split value, and choose the split that minimizes impurity in the resulting partitions. Repeat inside each partition.
- **Impurity measures** for class proportions $p_k$:

$$
\text{Gini} = \sum_k p_k(1-p_k),\qquad
\text{Entropy} = -\sum_k p_k\log_2 p_k
$$

  Misclassification rate is a third option. For regression trees, use the squared deviation from the node mean.
- **Stopping and pruning**: set a minimum partition size and a minimum impurity decrease, or use a complexity parameter ($cp$, or `ccp_alpha` in scikit-learn) chosen by cross-validation. A fully grown tree overfits.
- **Strengths**: easy-to-explain rules, no scaling needed, and they handle interactions. **Weakness**: a single tree has high variance and modest accuracy.

## 3. Bagging and random forests

- **Bagging** (bootstrap aggregating) fits many models on bootstrap samples and averages them, which reduces variance.
- A **random forest** adds a twist: each split considers only a random subset of predictors (often $\sqrt{p}$ for classification). This **decorrelates** the trees.
- The **out-of-bag (OOB) error** is a free validation estimate, because each tree skips about 37% of the records.
- **Variable importance** comes in two forms:
  1. **Accuracy decrease**: how much accuracy drops when a variable's values are permuted. This is more reliable.
  2. **Gini decrease**: the impurity reduction a variable contributes.
- Key hyperparameters are `nodesize` / `min_samples_leaf`, `maxnodes`, `mtry` / `max_features` and the number of trees.

## 4. Boosting

- Fit models **sequentially**. Each new model focuses on the errors of the previous ones: AdaBoost re-weights the misclassified records, and **gradient boosting** fits the residuals, i.e. the gradient of the loss.
- **Stochastic gradient boosting** subsamples records and columns at each round. **XGBoost** is the popular, efficient implementation.
- It is prone to overfitting, so tune the **learning rate (eta)**, **subsample**, **max_depth**, **n_estimators** and **regularization** (`lambda` = L2, `alpha` = L1) with **cross-validation**.

| Method | Reduces | Trees built | Interpretability |
|--------|---------|-------------|------------------|
| Single tree | — | 1 | High |
| Bagging / random forest | Variance | In parallel, independently | Medium (importance) |
| Boosting | Bias (and variance with regularization) | Sequentially | Medium (importance, SHAP) |

```mermaid
flowchart LR
    subgraph Bagging / Random Forest
      B1[Bootstrap sample 1] --> T1[Tree 1]
      B2[Bootstrap sample 2] --> T2[Tree 2]
      B3[Bootstrap sample B] --> T3[Tree B]
      T1 --> AV[Average / vote]
      T2 --> AV
      T3 --> AV
    end
    subgraph Boosting
      M1[Model 1] --> E1[Residuals / weights]
      E1 --> M2[Model 2]
      M2 --> E2[Residuals]
      E2 --> M3[Model 3]
      M3 --> SUM[Weighted sum]
    end
```

---

[⬅ Ch 5 Classification](ch05_classification.md) · [Index](README.md) · [Ch 7 Unsupervised ➡](ch07_unsupervised_learning.md)
