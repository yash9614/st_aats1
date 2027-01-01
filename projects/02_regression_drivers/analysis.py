"""Project 2: regression-driver analysis on the diabetes dataset.

Question: which baseline measurements are associated with disease progression
one year later, and how well does a linear model predict it?

Data: scikit-learn's bundled diabetes dataset (442 patients, 10 baseline
variables, target = disease progression one year after baseline). Loaded with
scaled=False so the variables are in their original units. Bundled with
scikit-learn, so no download is needed.

Run from the repo root:  python projects/02_regression_drivers/analysis.py
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression, RidgeCV
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import OLSInfluence, variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson, jarque_bera

SEED = 42


def main():
    df = load_diabetes(as_frame=True, scaled=False).frame
    # The source files code sex as 1 or 2 without saying which is which,
    # so keep the codes instead of guessing labels.
    df["sex"] = df["sex"].astype(int).map({1: "code1", 2: "code2"}).astype("category")
    print("=== Project 2: regression drivers (sklearn diabetes dataset) ===")
    print(f"rows = {len(df)}, columns = {list(df.columns)}")
    print(f"missing values: {int(df.isna().sum().sum())}")

    # 1. EDA
    print("\n--- EDA ---")
    print(df.describe().round(2).to_string())
    num = df.select_dtypes("number")
    corr = num.corr()["target"].drop("target").sort_values(key=abs, ascending=False)
    print("Pearson correlation with target:")
    print(corr.round(3).to_string())
    print("target skewness:", round(float(stats.skew(df["target"])), 3))
    print("sex counts:", df["sex"].value_counts().to_dict())

    # 2. Model: OLS with all baseline variables
    formula = "target ~ age + C(sex) + bmi + bp + s1 + s2 + s3 + s4 + s5 + s6"
    ols = smf.ols(formula, data=df).fit()
    print("\n--- OLS fit ---")
    print(ols.summary().tables[0].as_text())
    tab = pd.DataFrame({
        "coef": ols.params, "se": ols.bse, "t": ols.tvalues, "p": ols.pvalues,
        "ci_low": ols.conf_int()[0], "ci_high": ols.conf_int()[1],
    })
    print(tab.round(4).to_string())
    print(f"R^2 = {ols.rsquared:.4f}, adj R^2 = {ols.rsquared_adj:.4f}, F p = {ols.f_pvalue:.3g}")

    # Standardized coefficients (numeric predictors scaled to SD 1) for ranking drivers
    z = df.copy()
    preds = ["age", "bmi", "bp", "s1", "s2", "s3", "s4", "s5", "s6"]
    for c in preds + ["target"]:
        z[c] = (z[c] - z[c].mean()) / z[c].std(ddof=1)
    std_fit = smf.ols(formula, data=z).fit()
    print("standardized coefficients (SD of target per SD of predictor):")
    print(std_fit.params.drop("Intercept").sort_values(key=abs, ascending=False).round(3).to_string())

    # 3. Assumption checks
    print("\n--- Assumption checks ---")
    resid = ols.resid
    fitted = ols.fittedvalues
    bp = het_breuschpagan(resid, ols.model.exog)
    print(f"Breusch-Pagan: LM = {bp[0]:.3f}, p = {bp[1]:.4f}")
    jb = jarque_bera(resid)
    print(f"Jarque-Bera: JB = {jb[0]:.3f}, p = {jb[1]:.4f}, resid skew = {jb[2]:.3f}, kurtosis = {jb[3]:.3f}")
    print(f"Durbin-Watson = {durbin_watson(resid):.3f}")
    X = pd.DataFrame(ols.model.exog, columns=ols.model.exog_names)
    vif = pd.Series({c: variance_inflation_factor(X.to_numpy(), i) for i, c in enumerate(X.columns) if c != "Intercept"})
    print("VIF:")
    print(vif.round(2).sort_values(ascending=False).to_string())
    infl = OLSInfluence(ols)
    n, k = ols.model.exog.shape  # k includes intercept
    cooks = infl.cooks_distance[0]
    lev = infl.hat_matrix_diag
    print(f"Cook's D > 4/n ({4 / n:.4f}): {int((cooks > 4 / n).sum())} points; max Cook's D = {cooks.max():.4f}")
    print(f"leverage > 2k/n ({2 * k / n:.4f}): {int((lev > 2 * k / n).sum())} points")

    # 4. Robust standard errors (HC3) as a sensitivity check
    rob = ols.get_robustcov_results(cov_type="HC3")
    rob_tab = pd.DataFrame({"coef": rob.params, "HC3 se": rob.bse, "HC3 p": rob.pvalues}, index=ols.params.index)
    ci = rob.conf_int()
    rob_tab["HC3 ci_low"], rob_tab["HC3 ci_high"] = ci[:, 0], ci[:, 1]
    print("\n--- HC3 robust standard errors ---")
    print(rob_tab.round(4).to_string())

    # 5. Prediction check: cross-validated RMSE vs a mean baseline, plus ridge
    print("\n--- Cross-validated prediction (5-fold) ---")
    Xn = pd.get_dummies(df.drop(columns="target"), columns=["sex"], drop_first=True, dtype=float)
    y = df["target"].to_numpy()
    cv = KFold(n_splits=5, shuffle=True, random_state=SEED)
    rmse_ols = -cross_val_score(LinearRegression(), Xn, y, cv=cv, scoring="neg_root_mean_squared_error")
    ridge = make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-3, 3, 50)))
    rmse_ridge = -cross_val_score(ridge, Xn, y, cv=cv, scoring="neg_root_mean_squared_error")
    base = []
    for tr, te in cv.split(Xn):
        base.append(np.sqrt(np.mean((y[te] - y[tr].mean()) ** 2)))
    base = np.array(base)
    print(f"baseline (predict training mean) RMSE = {base.mean():.2f} (SD across folds {base.std(ddof=1):.2f})")
    print(f"OLS RMSE = {rmse_ols.mean():.2f} (SD {rmse_ols.std(ddof=1):.2f})")
    print(f"ridge RMSE = {rmse_ridge.mean():.2f} (SD {rmse_ridge.std(ddof=1):.2f})")

    # 6. Interaction check: does the BMI slope differ by sex?
    inter = smf.ols("target ~ age + C(sex) * bmi + bp + s1 + s2 + s3 + s4 + s5 + s6", data=df).fit()
    name = [c for c in inter.params.index if ":" in c][0]
    print("\n--- Interaction check: sex x bmi ---")
    print(f"{name}: coef = {inter.params[name]:.3f}, p = {inter.pvalues[name]:.4f}")
    lr = inter.compare_lr_test(ols)
    print(f"likelihood-ratio test vs additive model: LR = {lr[0]:.3f}, p = {lr[1]:.4f}")
    slope1 = inter.params["bmi"]
    slope2 = slope1 + inter.params[name]
    print(f"BMI slope, sex code 1 (reference) = {slope1:.3f}; sex code 2 = {slope2:.3f}")

    # 7. Collinearity sensitivity: drop s1 (highest VIF) and refit
    drop = smf.ols("target ~ age + C(sex) + bmi + bp + s2 + s3 + s4 + s5 + s6", data=df).fit()
    print("\n--- Sensitivity: OLS without s1 ---")
    dt = pd.DataFrame({"coef": drop.params, "se": drop.bse, "p": drop.pvalues,
                       "ci_low": drop.conf_int()[0], "ci_high": drop.conf_int()[1]})
    print(dt.round(4).to_string())
    Xd = pd.DataFrame(drop.model.exog, columns=drop.model.exog_names)
    vifd = pd.Series({c: variance_inflation_factor(Xd.to_numpy(), i) for i, c in enumerate(Xd.columns) if c != "Intercept"})
    print("VIF without s1:")
    print(vifd.round(2).sort_values(ascending=False).to_string())
    print(f"adj R^2 without s1 = {drop.rsquared_adj:.4f}")


if __name__ == "__main__":
    main()
