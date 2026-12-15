# Clustering and Anomaly Detection

> **Sources:** Krish Naik notes and notebooks in [Nrish_Karik_SataDience/ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML) (`Kmeans clustering`, `Hierarichal Clustering`, `kmeans vss heirarichal`, `DBCAN`, `silhoutteclustering`, `1.0-Anomaly Detection Isolation Forest`, `DBSCAN Implementation`, `Isolation Anamoly Detection`), explained in my own words. Complements [PSDS Ch 7 notes](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md). Code: [code/10_pca_clustering.py](code/10_pca_clustering.py), [code/15_clustering_anomaly_detection.py](code/15_clustering_anomaly_detection.py). Part of the [ROADMAP](ROADMAP.md).

## Choosing a method

| Method | Cluster shape | Needs K? | Handles noise? | Scales to big n? |
|--------|---------------|----------|----------------|------------------|
| K-means | Convex, roughly spherical | Yes | No (outliers distort the centroids) | Yes |
| Hierarchical (agglomerative) | Depends on the linkage | No (cut the dendrogram) | Somewhat | No (about $O(n^2)$ memory) |
| DBSCAN | **Arbitrary shapes** | No (needs `eps` and `min_samples`) | **Yes (labels noise as −1)** | Yes, with spatial indexes |
| Gaussian mixture | Elliptical, soft memberships | Yes (choose by BIC) | No | Medium |

## DBSCAN

- **Core point:** has at least `min_samples` points, itself included, within radius $\varepsilon$.
- **Border point:** isn't a core point but lies within $\varepsilon$ of one.
- **Noise point:** neither. It gets the label −1.
- Clusters are chains of core points that can reach each other, plus their border points.
- **Choosing $\varepsilon$:** plot the sorted distance from each point to its k-th nearest neighbour and pick the "knee". Scale the features first.
- On two interleaving moons, K-means gets ARI = 0.48 because it cuts the moons straight, while DBSCAN gets ARI = 1.0.

## Silhouette score

For a point $i$ in cluster $C$:

$$
a(i)=\frac{1}{\lvert C\rvert-1}\sum_{j\in C, j\ne i} d(i,j),\qquad
b(i)=\min_{C'\ne C}\frac{1}{\lvert C'\rvert}\sum_{j\in C'} d(i,j),\qquad
s(i)=\frac{b(i)-a(i)}{\max\{a(i),b(i)\}}
$$

- $s(i)$ close to 1 means the point is well matched to its cluster. Around 0 means it's on a boundary. Negative means it's probably in the wrong cluster.
- The mean silhouette over all points is used to choose K, alongside the elbow method. The script checks a manual calculation against `sklearn.metrics.silhouette_samples`.

## Isolation Forest (anomaly detection)

- Build many random trees. Each one picks a random feature and a random split value.
- **Anomalies are isolated in fewer splits**, so their path length $h(x)$ is short.
- The anomaly score for a sample of size $m$:

$$
s(x,m)=2^{-\frac{E[h(x)]}{c(m)}},\qquad c(m)=2H(m-1)-\frac{2(m-1)}{m},\quad H(k)\approx\ln k+0.5772
$$

- $s$ close to 1 means an anomaly, and $s$ well below 0.5 means normal. The `contamination` parameter sets the flagging threshold.
- Other approaches: z-score or IQR rules for one variable ([descriptive_statistics_outliers.md](descriptive_statistics_outliers.md)), DBSCAN noise points, and regression residuals.

```mermaid
flowchart TD
    A[Unlabelled data] --> S[Scale features]
    S --> Q{Goal}
    Q -->|groups, known K, convex| KM[K-means: elbow + silhouette]
    Q -->|groups, want hierarchy| HC[Agglomerative + dendrogram]
    Q -->|odd shapes / noise| DB[DBSCAN: eps from k-distance plot]
    Q -->|soft membership| GM[Gaussian mixture + BIC]
    Q -->|find outliers| AN{How many features?}
    AN -->|one| ZI[z-score / IQR fences]
    AN -->|many| IF[Isolation Forest / DBSCAN noise]
```

---

[ROADMAP](ROADMAP.md) · [Must-know](MUST_KNOW_CONCEPTS.md) · [PSDS Ch 7](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md)
