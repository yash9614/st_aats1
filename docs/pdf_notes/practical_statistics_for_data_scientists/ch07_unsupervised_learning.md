# Chapter 7 — Unsupervised Learning

> Summary notes in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020). Code: [10_pca_clustering.py](../../../code/10_pca_clustering.py).

Unsupervised learning finds structure without a labelled outcome. It is used for clustering, dimension reduction and EDA, and can be the first step of a supervised pipeline, for example one model per cluster.

## 1. Principal Components Analysis (PCA)

- Builds new variables called **principal components**: weighted linear combinations of the numeric predictors, with weights called **loadings**.
  - PC1 explains the most variance.
  - Each later component explains the most of what remains.
  - The components are mutually uncorrelated.
- They are computed from the covariance (or correlation) matrix, either through its eigenvectors or through the SVD.
- **Scree plot**: variance per component. Keep components up to the "elbow" or up to a cumulative share of the variance.
- **Scale the variables first** unless they share units. Otherwise a large-variance variable dominates.
- In the book's stock-returns example, PC1 is a broad "market" factor with similar loadings on all stocks.
- **Correspondence analysis** is the analogue for categorical data, mostly used for graphical exploration of small tables.

## 2. K-means clustering

1. Pick K and initialize K cluster means.
2. Assign each record to the nearest mean.
3. Recompute the means. Repeat steps 2–3 until the assignments stop changing.

- The algorithm minimizes the **within-cluster sum of squares**: $\sum_k\sum_{i\in k}\lVert x_i-\bar{x}_k\rVert^2$.
- It depends on the starting point, so use several random starts (`n_init`) or k-means++ initialization.
- **Interpreting clusters**: look at cluster sizes and the cluster means (centroids) per variable.
- **Choosing K**: the elbow method (the drop in within-cluster SS), the silhouette score, the gap statistic. Practical usefulness matters most, and there is no single statistically optimal K.

## 3. Hierarchical clustering

- **Agglomerative**: start with each record as its own cluster and repeatedly merge the two closest clusters.
- The **dendrogram** records the merge history. Cut it at a height to get K clusters.
- **Linkage (dissimilarity between clusters)**:

| Linkage | Distance between clusters | Tendency |
|---------|---------------------------|----------|
| Single | Closest pair of points | "Chaining", long straggly clusters |
| Complete | Farthest pair of points | Compact clusters of similar size |
| Average | Mean of all pairwise distances | In between |
| Ward | Increase in within-cluster SS | Compact, K-means-like |

- Its compute cost grows quickly with $n$, so it suits smaller data. It is good at exposing outlying groups.

## 4. Model-based clustering

- Assumes the data comes from a **mixture of multivariate normal distributions**, each with its own mean vector $\mu$ and covariance matrix $\Sigma$:

$$
f(x)=\sum_{k=1}^{K}\pi_k\,\mathcal{N}(x\mid\mu_k,\Sigma_k)
$$

- It is fit with the EM algorithm. Choose K (and the covariance structure) with **BIC**, which balances fit against the number of parameters.
- It gives soft (probabilistic) cluster memberships and is more principled, but more compute-heavy and sensitive to its distributional assumptions.

## 5. Scaling and categorical variables

- **Standardize** the variables (z-scores) so that no variable dominates just because of its units. Robust alternatives exist.
- **Dominant variables**: even after scaling, one variable can drive the clusters. Check the results.
- **Gower's distance** handles mixed data. It scales each variable's distance to the 0–1 range (range-normalized for numeric variables, 0/1 mismatch for categorical ones) and averages them. Combine it with hierarchical clustering or PAM.
- Mixing binary and continuous variables in K-means usually lets the binary variables dominate.

```mermaid
flowchart TD
    U[Unlabelled data] --> S[Scale variables]
    S --> R{Goal}
    R -->|reduce dimensions| P[PCA / correspondence analysis]
    R -->|find groups| C{Data size and type}
    C -->|large numeric| K[K-means: elbow, silhouette]
    C -->|smaller, want hierarchy| H[Hierarchical: dendrogram, linkage]
    C -->|want probabilities| G[Gaussian mixture: BIC]
    C -->|mixed types| W[Gower distance + hierarchical / PAM]
```

---

[⬅ Ch 6 Statistical ML](ch06_statistical_machine_learning.md) · [Index](README.md) · [Interview Q&A ➡](interview_questions.md)
