"""Model evaluation: MAE/MSE/RMSE/R2/adj-R2, precision/recall/F-beta, cross-validation types,
bias-variance (under/overfitting), and ridge/lasso/elastic net.

Topics from ML/MSE,RMSE,MAE.pdf, ML/5.3-Performance Metrics, ML/Types Of Cross Validation, ML/8-Overfitting,
ML/Ridge,Lasso And Elasticnet in yash9614/Nrish_Karik_SataDience.
Run: python code/14_model_evaluation_cv_regularization.py
"""
import numpy as np
from sklearn.datasets import make_regression, make_classification
from sklearn.linear_model import LinearRegression, Lasso, LogisticRegression
from sklearn.metrics import (mean_absolute_error, mean_squared_error, r2_score,
                             precision_score, recall_score, f1_score, fbeta_score, confusion_matrix)
from sklearn.model_selection import (train_test_split, cross_val_score, KFold, StratifiedKFold,
                                     LeaveOneOut, TimeSeriesSplit)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

rng = np.random.default_rng(0)

# --- Regression metrics, and how one outlier affects them
y_true = np.array([3.0, 5.0, 2.5, 7.0, 4.0])
y_pred = np.array([2.5, 5.0, 3.0, 8.0, 4.0])
for label, yp in (("clean", y_pred), ("one big miss", np.r_[y_pred[:-1], 14.0])):
    mse = mean_squared_error(y_true, yp)
    print(f"{label:12s} MAE={mean_absolute_error(y_true, yp):.3f} MSE={mse:.3f} RMSE={np.sqrt(mse):.3f}")

X, y, true_coef = make_regression(n_samples=120, n_features=8, n_informative=3, noise=15, coef=True, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=1)
m = LinearRegression().fit(Xtr, ytr)
r2 = r2_score(yte, m.predict(Xte)); n, p = Xte.shape
adj = 1 - (1 - r2) * (n - 1) / (n - p - 1)
print(f"R2={r2:.3f}, adjusted R2={adj:.3f} (penalises the {p} predictors)")
# Adding pure-noise features raises train R2 but lowers adjusted R2
Xn = np.hstack([Xtr, rng.normal(size=(len(Xtr), 20))])
r2n = LinearRegression().fit(Xn, ytr).score(Xn, ytr)
r2o = m.score(Xtr, ytr)
adj_o = 1 - (1 - r2o) * (len(Xtr) - 1) / (len(Xtr) - 8 - 1)
adj_n = 1 - (1 - r2n) * (len(Xtr) - 1) / (len(Xtr) - 28 - 1)
print(f"train R2 {r2o:.3f} -> {r2n:.3f} with 20 noise cols; adj R2 {adj_o:.3f} -> {adj_n:.3f}")

# --- Classification: precision, recall, F1, F-beta
Xc, yc = make_classification(n_samples=2000, weights=[0.85, 0.15], random_state=3)
Xa, Xb, ya, yb = train_test_split(Xc, yc, stratify=yc, random_state=3)
pred = LogisticRegression(max_iter=1000).fit(Xa, ya).predict(Xb)
tn, fp, fn, tp = confusion_matrix(yb, pred).ravel()
print(f"\nTP={tp} FP={fp} FN={fn} TN={tn}")
print(f"precision={precision_score(yb, pred):.3f} recall={recall_score(yb, pred):.3f} F1={f1_score(yb, pred):.3f} "
      f"F0.5={fbeta_score(yb, pred, beta=0.5):.3f} (precision-weighted, e.g. spam) "
      f"F2={fbeta_score(yb, pred, beta=2):.3f} (recall-weighted, e.g. disease)")

# --- Cross-validation schemes
lr = LogisticRegression(max_iter=1000)
for name, cv in (("KFold(5)", KFold(5, shuffle=True, random_state=0)),
                 ("StratifiedKFold(5)", StratifiedKFold(5, shuffle=True, random_state=0)),
                 ("TimeSeriesSplit(5)", TimeSeriesSplit(5))):
    s = cross_val_score(lr, Xc, yc, cv=cv)
    print(f"{name:20s} acc={s.mean():.3f} ± {s.std():.3f}")
loo = cross_val_score(LinearRegression(), X[:40], y[:40], cv=LeaveOneOut(), scoring="neg_mean_absolute_error")
print(f"LOOCV on 40 rows: {len(loo)} fits, MAE={-loo.mean():.2f}")

# --- Bias-variance: polynomial degree vs train/test error
x = np.sort(rng.uniform(-3, 3, 60)); yy = np.sin(x) + rng.normal(0, 0.3, 60)
xtr, xte, ytr2, yte2 = train_test_split(x.reshape(-1, 1), yy, random_state=0)
print("\ndegree  train_RMSE  test_RMSE")
for d in (1, 3, 15):
    mdl = make_pipeline(PolynomialFeatures(d), StandardScaler(), LinearRegression()).fit(xtr, ytr2)
    tr = np.sqrt(mean_squared_error(ytr2, mdl.predict(xtr))); te = np.sqrt(mean_squared_error(yte2, mdl.predict(xte)))
    tag = "underfit (high bias)" if d == 1 else ("overfit (high variance)" if d == 15 else "good fit")
    print(f"{d:6d}  {tr:10.3f}  {te:9.3f}   {tag}")

# --- Ridge / Lasso / Elastic Net (alpha chosen by built-in CV, like the reference notebooks' LassoCV/ElasticNetCV)
from sklearn.linear_model import RidgeCV, LassoCV, ElasticNetCV
Xs = StandardScaler().fit_transform(X)
alphas = np.logspace(-2, 2, 30)
models = {"OLS": LinearRegression(), "RidgeCV": RidgeCV(alphas=alphas),
          "LassoCV": LassoCV(alphas=alphas, cv=5, random_state=0),
          "ElasticNetCV(l1=0.5)": ElasticNetCV(alphas=alphas, l1_ratio=0.5, cv=5, random_state=0)}
for name, mdl in models.items():
    mdl.fit(Xs, y)
    cv = -cross_val_score(mdl, Xs, y, cv=5, scoring="neg_root_mean_squared_error").mean()
    a = getattr(mdl, "alpha_", None)
    print(f"{name:22s} alpha={'-' if a is None else f'{a:.3f}':>7s} zero coefs={int(np.sum(np.abs(mdl.coef_) < 1e-8))}/8  CV RMSE={cv:.2f}")
# A strong L1 penalty performs feature selection: only informative features survive
strong = Lasso(alpha=5).fit(Xs, y)
kept = np.flatnonzero(np.abs(strong.coef_) > 1e-8).tolist()
truth = np.flatnonzero(true_coef).tolist()
print(f"Lasso(alpha=5) keeps features {kept}; truly informative features: {truth}")
assert kept == truth
