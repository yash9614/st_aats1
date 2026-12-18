"""Round 8 checks: Bayes problems, Spearman, PCA by hand, multiple regression.

Deterministic. Run from the repository root: python code/27_round8_bayes_tests_pca.py
"""
import numpy as np
from scipy import stats
from sklearn.decomposition import PCA

FAILS = []


def check(name, got, want, tol=5e-4, rtol=1e-5):
    ok = np.allclose(np.asarray(got, dtype=float), np.asarray(want, dtype=float), atol=tol, rtol=rtol)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: {np.round(got, 4)} (note: {want})")
    if not ok:
        FAILS.append(name)


# Bayes bag: 3 red, 2 yellow, without replacement
check("P(first red, second yellow)", 3 / 5 * 2 / 4, 0.3)
check("P(first yellow, second yellow)", 2 / 5 * 1 / 4, 0.1)
check("P(first yellow, second red)", 2 / 5 * 3 / 4, 0.3)
check("P(second yellow)", 3 / 5 * 2 / 4 + 2 / 5 * 1 / 4, 0.4)

# Machines
pd_ = 0.6 * 0.01 + 0.4 * 0.02
check("P(defective)", pd_, 0.014)
check("P(A | defective)", 0.006 / pd_, 0.4286, 1e-4)
check("P(B | defective)", 0.008 / pd_, 0.5714, 1e-4)

# Medical test
pp = 0.01 * 0.99 + 0.99 * 0.05
check("P(positive)", pp, 0.0594)
check("P(disease | positive)", 0.0099 / pp, 0.1667, 1e-4)
check("natural frequencies", 99 / (99 + 495), 0.1667, 1e-4)

# Spearman on the notes' table
X = np.array([1, 3, 5, 7, 0])
Y = np.array([2, 4, 6, 8, 7])
rx, ry = stats.rankdata(X), stats.rankdata(Y)
check("ranks of x", rx, [2, 3, 4, 5, 1])
check("ranks of y", ry, [1, 2, 3, 5, 4])
d2 = np.sum((rx - ry) ** 2)
check("sum d^2", d2, 12)
check("Spearman by formula", 1 - 6 * d2 / (5 * 24), 0.4)
check("Spearman scipy", stats.spearmanr(X, Y).statistic, 0.4)
check("Pearson", stats.pearsonr(X, Y).statistic, 0.4930, 1e-4)

# Range example
check("range before outlier", 16 - 12, 4)
check("range after outlier", 60 - 12, 48)

# PCA by hand
D = np.array([[2, 1], [3, 4], [5, 3], [6, 6], [8, 6]], dtype=float)
check("means", D.mean(axis=0), [4.8, 4.0])
C = np.cov(D.T)
check("covariance matrix", C, [[5.70, 4.25], [4.25, 4.50]])
w, v = np.linalg.eigh(C)
lam = w[::-1]
check("eigenvalues", lam, [9.392, 0.808], 1e-3)
check("eigenvalue sum = total variance", lam.sum(), 10.2)
check("explained variance ratios", lam / lam.sum(), [0.9208, 0.0792], 1e-4)
p = PCA().fit(D)
u1 = p.components_[0]
check("PC1 direction", np.abs(u1), [0.7549, 0.6558], 1e-4)
scores = (D - D.mean(axis=0)) @ p.components_.T
s1 = scores[:, 0] * np.sign(scores[-1, 0])  # orient so the last point is positive
check("PC1 scores", s1,
      [-4.081, -1.359, -0.505, 2.218, 3.727], 1e-3)
rec = np.outer(scores[:, 0], p.components_[0]) + D.mean(axis=0)
check("reconstruction from PC1", rec, [[1.719, 1.323], [3.774, 3.109], [4.419, 3.669],
                                       [6.474, 5.454], [7.614, 6.444]], 1e-3)
check("reconstruction error = (n-1) lambda2", np.sum((D - rec) ** 2), 4 * lam[1], 1e-6)
check("reconstruction error value", np.sum((D - rec) ** 2), 3.231, 1e-3)

Z = (D - D.mean(axis=0)) / D.std(axis=0, ddof=1)
ps = PCA().fit(Z)
check("standardized eigenvalues", ps.explained_variance_, [1.8392, 0.1608], 1e-4)
check("standardized PC1 explained", ps.explained_variance_ratio_[0], 0.9196, 1e-4)
check("standardized PC1 direction", np.abs(ps.components_[0]), [0.7071, 0.7071], 1e-4)

# Multiple regression
size = np.array([0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.4, 3.0])
rooms = np.array([2, 3, 3, 3, 4, 4, 5, 5.0])
price = np.array([95, 120, 135, 160, 190, 205, 240, 290.0])
Xm = np.c_[np.ones(8), size, rooms]
bth = np.linalg.lstsq(Xm, price, rcond=None)[0]
check("multiple regression coefficients", bth, [21.549, 79.263, 6.093], 1e-3)
pred = Xm @ bth
r2 = 1 - np.sum((price - pred) ** 2) / np.sum((price - price.mean()) ** 2)
check("multiple regression R^2", r2, 0.9995, 1e-4)
b1 = np.linalg.lstsq(np.c_[np.ones(8), size], price, rcond=None)[0]
check("size-only slope", b1[1], 87.512, 1e-3)
check("correlation size vs rooms", np.corrcoef(size, rooms)[0, 1], 0.9489, 1e-4)

# Train/test split
check("70% of 1000", 0.7 * 1000, 700)
check("30% of 1000", 0.3 * 1000, 300)

print()
if FAILS:
    raise SystemExit(f"{len(FAILS)} checks failed: {FAILS}")
print("All round 8 Bayes/Spearman/PCA/regression checks passed.")
