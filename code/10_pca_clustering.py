"""Chapter 7: PCA, K-means (elbow), hierarchical clustering, Gaussian mixtures (BIC), scaling.

Run: python code/10_pca_clustering.py
"""
import numpy as np
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score
from scipy.cluster.hierarchy import linkage, fcluster

rng = np.random.default_rng(2)
# PCA on correlated "stock returns": one market factor drives five series
market = rng.normal(size=(500, 1))
returns = market @ np.array([[1.0, 0.9, 0.8, 0.7, 0.2]]) + rng.normal(scale=0.4, size=(500, 5))
pca = PCA().fit(StandardScaler().fit_transform(returns))
print("explained variance ratio:", np.round(pca.explained_variance_ratio_, 3).tolist())
print("PC1 loadings:", np.round(pca.components_[0], 3).tolist())

X, true = make_blobs(n_samples=600, centers=4, cluster_std=1.2, random_state=3)
X[:, 1] *= 50  # unscaled feature would dominate distances
Xs = StandardScaler().fit_transform(X)

print("\nK-means inertia (elbow) and silhouette:")
for k in range(2, 7):
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(Xs)
    print(f"  K={k}: inertia={km.inertia_:8.1f} silhouette={silhouette_score(Xs, km.labels_):.3f}")

for method in ("single", "complete", "average", "ward"):
    labels = fcluster(linkage(Xs, method=method), t=4, criterion="maxclust")
    print(f"hierarchical {method:8s}: cluster sizes {np.bincount(labels)[1:].tolist()}")

bics = {k: GaussianMixture(k, random_state=0).fit(Xs).bic(Xs) for k in range(1, 7)}
print("\nGMM BIC by K:", {k: round(v, 1) for k, v in bics.items()})
print("best K by BIC =", min(bics, key=bics.get))
