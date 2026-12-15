"""DBSCAN vs K-means on non-convex clusters, silhouette score by hand, and Isolation Forest anomaly detection.

Topics from ML/DBCAN.pdf, ML/silhoutteclustering.pdf, ML/1.0-Anomaly Detection Isolation Forest.pdf and the matching
notebooks in yash9614/Nrish_Karik_SataDience.
Run: python code/15_clustering_anomaly_detection.py
"""
import numpy as np
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN, KMeans
from sklearn.metrics import silhouette_score, silhouette_samples, adjusted_rand_score
from sklearn.ensemble import IsolationForest
from scipy.spatial.distance import cdist

X, y = make_moons(n_samples=400, noise=0.06, random_state=0)
X = StandardScaler().fit_transform(X)

km = KMeans(2, n_init=10, random_state=0).fit(X)
db = DBSCAN(eps=0.3, min_samples=5).fit(X)
print(f"K-means ARI vs truth = {adjusted_rand_score(y, km.labels_):.3f} (convex clusters only)")
print(f"DBSCAN  ARI vs truth = {adjusted_rand_score(y, db.labels_):.3f}, clusters={len(set(db.labels_) - {-1})}, "
      f"noise points={np.sum(db.labels_ == -1)}")
core = np.zeros(len(X), bool); core[db.core_sample_indices_] = True
print(f"core points={core.sum()}, border points={np.sum(~core & (db.labels_ != -1))}")

# Silhouette by hand: s(i) = (b(i) - a(i)) / max(a(i), b(i))
labels = km.labels_
D = cdist(X, X)
s = np.empty(len(X))
for i in range(len(X)):
    same = labels == labels[i]
    a = D[i, same].sum() / (same.sum() - 1)
    b = min(D[i, labels == k].mean() for k in set(labels) if k != labels[i])
    s[i] = (b - a) / max(a, b)
print(f"\nsilhouette (manual) = {s.mean():.4f}, sklearn = {silhouette_score(X, labels):.4f}")
assert np.allclose(s, silhouette_samples(X, labels))
for k in (2, 3, 4, 6):
    print(f"  K-means K={k}: silhouette={silhouette_score(X, KMeans(k, n_init=10, random_state=0).fit_predict(X)):.3f}")

# Isolation Forest: anomalies are isolated in fewer random splits (short path length)
rng = np.random.default_rng(1)
normal = rng.normal(0, 1, size=(500, 2))
outliers = rng.uniform(-6, 6, size=(15, 2))
Z = np.vstack([normal, outliers]); truth = np.r_[np.zeros(500), np.ones(15)]
iso = IsolationForest(n_estimators=200, contamination=0.03, random_state=0).fit(Z)
flag = iso.predict(Z) == -1
print(f"\nIsolation Forest flagged {flag.sum()} points; caught {int(flag[truth == 1].sum())}/15 planted outliers")
# Anomaly score s(x, m) = 2^(-E[h(x)] / c(m)); sklearn's score_samples returns -s
c = lambda m: 2 * (np.log(m - 1) + np.euler_gamma) - 2 * (m - 1) / m
print(f"c(256) = {c(256):.2f}; mean score normal={-iso.score_samples(normal).mean():.3f}, outliers={-iso.score_samples(outliers).mean():.3f}")
