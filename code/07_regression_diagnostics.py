"""Chapter 4: multiple regression, CIs vs prediction intervals, dummies, diagnostics, splines.

Run: python code/07_regression_diagnostics.py
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor, OLSInfluence
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(4)
n = 400
# Synthetic housing data (inspired by the book's King County example)
sqft = rng.normal(2000, 600, n).clip(500)
beds = np.round(sqft / 700 + rng.normal(0, 0.7, n)).clip(1)   # correlated with sqft
ptype = rng.choice(["Single", "Townhouse", "Multiplex"], n, p=[0.7, 0.2, 0.1])
price = 50_000 + 230 * sqft - 15_000 * beds + np.where(ptype == "Townhouse", -40_000, 0) \
        + rng.normal(0, 60_000, n) * (sqft / 2000)              # heteroskedastic errors
df = pd.DataFrame({"price": price, "sqft": sqft, "beds": beds, "ptype": ptype})

m = smf.ols("price ~ sqft + beds + C(ptype, Treatment('Single'))", data=df).fit()
print(m.summary().tables[1])
rmse = np.sqrt(np.mean(m.resid ** 2))
print(f"R2={m.rsquared:.3f} adjR2={m.rsquared_adj:.3f} RMSE={rmse:,.0f} AIC={m.aic:,.0f}")
# Note: 'beds' coefficient is negative because, holding sqft fixed, more bedrooms = smaller rooms

# Confidence interval (for the mean) vs prediction interval (for one house)
new = pd.DataFrame({"sqft": [2500], "beds": [3], "ptype": ["Single"]})
pr = m.get_prediction(new).summary_frame(alpha=0.05)
print(f"\nmean CI: [{pr.mean_ci_lower[0]:,.0f}, {pr.mean_ci_upper[0]:,.0f}]")
print(f"pred PI: [{pr.obs_ci_lower[0]:,.0f}, {pr.obs_ci_upper[0]:,.0f}]  (much wider)")

# Multicollinearity: VIF
X = df[["sqft", "beds"]].assign(const=1.0)
for i, c in enumerate(["sqft", "beds"]):
    print(f"VIF {c} = {variance_inflation_factor(X.values, i):.2f}")

# Diagnostics: standardized residuals, leverage (hat values), Cook's distance
infl = OLSInfluence(m)
print(f"\nmax |std resid| = {np.abs(infl.resid_studentized_internal).max():.2f}")
print(f"max hat value = {infl.hat_matrix_diag.max():.4f} (rule of thumb > {2*(m.df_model+1)/n:.4f})")
print(f"points with Cook's D > 4/n: {(infl.cooks_distance[0] > 4/n).sum()}")
# Heteroskedasticity: Breusch-Pagan test
from statsmodels.stats.diagnostic import het_breuschpagan
print(f"Breusch-Pagan p = {het_breuschpagan(m.resid, m.model.exog)[1]:.4g}")

# Weighted regression (down-weight noisy large homes)
w = smf.wls("price ~ sqft + beds", data=df, weights=1 / (df.sqft / 2000) ** 2).fit()
print(f"WLS sqft coef = {w.params['sqft']:.1f} vs OLS {m.params['sqft']:.1f}")

# Cross-validated RMSE
cv = cross_val_score(LinearRegression(), df[["sqft", "beds"]], df.price, cv=5,
                     scoring="neg_root_mean_squared_error")
print(f"5-fold CV RMSE = {-cv.mean():,.0f}")

# Nonlinearity: polynomial and B-spline terms
y2 = np.sin(sqft / 500) * 1e5 + rng.normal(0, 2e4, n)
d2 = pd.DataFrame({"y": y2, "sqft": sqft})
lin = smf.ols("y ~ sqft", d2).fit(); poly = smf.ols("y ~ sqft + I(sqft**2) + I(sqft**3)", d2).fit()
spl = smf.ols("y ~ bs(sqft, df=6)", d2).fit()
print(f"\nR2 linear={lin.rsquared:.3f} cubic={poly.rsquared:.3f} spline={spl.rsquared:.3f}")
