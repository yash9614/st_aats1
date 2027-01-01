# Project 5: Segmentation with Validation

**Question.** Can observations be split into meaningful segments using measurements alone, and are the segments stable? This stands in for customer segmentation, where there are usually no labels; here species labels exist but are held back and used only to validate.

**Data.** seaborn's `penguins` dataset: 344 penguins of 3 species. Two rows lack body measurements, leaving 342. Clustering uses four measurements: bill length, bill depth, flipper length and body mass. Script: [analysis.py](analysis.py). Recorded output: [output.txt](output.txt).

## 1. EDA

- Flipper length and body mass are strongly correlated (0.871). Bill depth correlates negatively with flipper length (−0.584).
- Species counts: Adelie 151, Gentoo 123, Chinstrap 68.
- PCA: the first two components explain 68.8% and 19.3% of the variance of the standardized features.

## 2. Method choice and justification

- **Standardize first**, because the features have very different scales (body mass in thousands of grams, bill depth around 17 mm).
- **K-means** as the main method: simple, scalable, and suitable for compact groups.
- **Hierarchical clustering** (ward, average, complete linkage) to check whether the result depends on the algorithm.
- **Validation** with silhouette (internal), bootstrap stability, and the adjusted Rand index (ARI) against the held-back species.

## 3. Choosing K and assumption checks

| K | Inertia | Silhouette |
|---|---|---|
| 2 | 565.708 | 0.532 |
| 3 | 379.393 | 0.447 |
| 4 | 300.400 | 0.400 |
| 5 | 232.605 | 0.379 |
| 6 | 204.393 | 0.368 |
| 7 | 187.029 | 0.331 |

Silhouette is highest at K = 2, but the held-back labels show three species. Internal criteria and the business meaning of segments can disagree, so both are reported.

| Method | Silhouette | ARI vs species |
|---|---|---|
| K-means K = 2 | 0.532 | 0.655 |
| K-means K = 3 | 0.447 | 0.793 |
| Hierarchical ward K = 3 | 0.454 | 0.916 |
| Hierarchical average K = 3 | 0.442 | 0.637 |
| Hierarchical complete K = 3 | 0.452 | 0.895 |

## 4. Analysis: K-means with K = 3

| Segment | n | Bill length | Bill depth | Flipper length | Body mass | Mean silhouette |
|---|---|---|---|---|---|---|
| 0 | 87 | 47.5 | 18.8 | 196.9 | 3,902.0 | 0.301 |
| 1 | 123 | 47.5 | 15.0 | 217.2 | 5,076.0 | 0.568 |
| 2 | 132 | 38.2 | 18.1 | 188.4 | 3,584.7 | 0.431 |

Segment vs species:

| Segment | Adelie | Chinstrap | Gentoo |
|---|---|---|---|
| 0 | 24 | 63 | 0 |
| 1 | 0 | 0 | 123 |
| 2 | 127 | 5 | 0 |

- 5 points have a negative silhouette.
- **Stability:** across 200 bootstrap reclusterings, ARI against the full-data segmentation has mean 0.939, 5th percentile 0.844 and minimum 0.770.
- **Seed sensitivity:** with single random starts, ARI across 50 seeds has minimum 0.467 and mean 0.913, so multiple starts (`n_init`) matter.
- **Scaling:** without standardization, K-means with K = 3 has silhouette 0.577 but ARI vs species of only 0.314. Body mass dominates the distances, and the higher silhouette is misleading.
- **K = 2:** one cluster contains all 123 Gentoo penguins; the other contains all 151 Adelie and all 68 Chinstrap.

## 5. Interpretation

The measurements recover a clear "large penguin" segment (segment 1, exactly the Gentoo penguins) and split the rest into two overlapping segments that mostly match Adelie and Chinstrap. The K = 3 segmentation is stable under bootstrap resampling. K = 2 scores better on silhouette but merges two species, which shows why a segmentation should be validated against what the segments will be used for, not only by an internal score. Segment profiles can be described in plain language: large-bodied with shallow bills; medium with long, deep bills; small with short bills.

## 6. Stakeholder write-up template

> **Goal:** [what decisions will the segments support?]
> **Inputs:** [features, scaling, rows removed].
> **Number of segments:** [K], chosen by [criteria], noting [any disagreement between criteria].
> **Segments:** [name]: [size], [defining traits]. Repeat per segment.
> **Validation:** stability [bootstrap ARI]; agreement with known groups if available [ARI].
> **How to use them:** [targeting, reporting], and [limits].

## 7. Extensions

- Add Gaussian mixture models and choose K by BIC.
- Try DBSCAN and see whether it finds the same groups.
- Profile segments with variables not used for clustering (island, sex).
- Repeat the bootstrap stability check for K = 2 and K = 4.
- Validate segments against an outcome that was not used to build them. For example, in an employee or customer segmentation, compare a held-out outcome such as attrition or churn across segments with a chi-square test, and report Cramér's V as well as the p-value. A public example of this pattern, with a candid limitations section, is [anay-singh-gh/Employee-Segmentation-Clustering-Model](https://github.com/anay-singh-gh/Employee-Segmentation-Clustering-Model) (MIT license). Its silhouette at K = 3 is 0.086, a useful contrast with the well-separated penguins here.
- Check that segment names are not tied to arbitrary cluster IDs, so they survive retraining.

Related notes: [clustering and anomaly detection](../../clustering_anomaly_detection.md).
