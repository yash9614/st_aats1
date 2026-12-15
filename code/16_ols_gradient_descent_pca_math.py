"""Math foundations: OLS closed form vs gradient descent, R2 from SSR/SST, and PCA via eigen-decomposition / projection.

Topics from Stats (linear algebra, derivatives, chain rule, PCA) and ML/linearregressionOLS.pdf in
yash9614/Nrish_Karik_SataDience.
Run: python code/16_ols_gradient_descent_pca_math.py
"""
import numpy as np
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(5)
# Simple linear regression: weight -> height
x = rng.uniform(40, 100, 50)
y = 100 + 0.9 * x + rng.normal(0, 6, 50)

# OLS closed form (from setting partial derivatives of SSE to zero)
b1 = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2)
b0 = y.mean() - b1 * x.mean()
print(f"OLS closed form: b0={b0:.3f}, b1={b1:.4f}")

# Gradient descent on MSE cost J = (1/2m) * sum((b0 + b1*x - y)^2), using standardized x
xs = (x - x.mean()) / x.std()
t0 = t1 = 0.0; lr = 0.1
for it in range(2000):
    err = t0 + t1 * xs - y
    t0 -= lr * err.mean()           # dJ/dt0
    t1 -= lr * (err * xs).mean()    # dJ/dt1 (chain rule)
gd_b1 = t1 / x.std(); gd_b0 = t0 - gd_b1 * x.mean()
print(f"gradient descent: b0={gd_b0:.3f}, b1={gd_b1:.4f}")
assert abs(gd_b1 - b1) < 1e-6 and abs(gd_b0 - b0) < 1e-4

# Matrix form: beta = (X^T X)^{-1} X^T y, solved stably with lstsq
Xd = np.column_stack([np.ones_like(x), x])
beta = np.linalg.lstsq(Xd, y, rcond=None)[0]
sk = LinearRegression().fit(x.reshape(-1, 1), y)
print(f"matrix form: {np.round(beta, 4).tolist()}  sklearn: [{sk.intercept_:.4f}, {sk.coef_[0]:.4f}]")

# R2 = 1 - SSR/SST
yhat = b0 + b1 * x
ssr = np.sum((y - yhat) ** 2); sst = np.sum((y - y.mean()) ** 2)
print(f"R2 = 1 - {ssr:.1f}/{sst:.1f} = {1 - ssr / sst:.4f}")

# PCA from scratch: eigenvectors of the covariance matrix of standardized data
Z = rng.multivariate_normal([0, 0, 0], [[1, 0.8, 0.3], [0.8, 1, 0.2], [0.3, 0.2, 1]], size=1000)
Zs = (Z - Z.mean(0)) / Z.std(0)
C = np.cov(Zs, rowvar=False)
vals, vecs = np.linalg.eigh(C)
order = np.argsort(vals)[::-1]; vals, vecs = vals[order], vecs[:, order]
print(f"\neigenvalues={np.round(vals, 3).tolist()}, explained ratio={np.round(vals / vals.sum(), 3).tolist()}")
pca = PCA().fit(Zs)
print(f"sklearn explained ratio={np.round(pca.explained_variance_ratio_, 3).tolist()}")
assert np.allclose(np.abs(vecs[:, 0]), np.abs(pca.components_[0]), atol=1e-6)
# Projection onto PC1 (unit vector u): score = z . u ; variance of scores = top eigenvalue
u = vecs[:, 0]
print(f"|u|={np.linalg.norm(u):.3f}, var(projection on PC1)={np.var(Zs @ u, ddof=1):.3f} = lambda1={vals[0]:.3f}")
# Check the eigen equation C u = lambda u
assert np.allclose(C @ u, vals[0] * u)
