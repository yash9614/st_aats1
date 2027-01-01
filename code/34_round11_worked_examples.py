"""Round 11 worked examples: DiD, propensity matching and IPW, CUPED, SRM, and time-series diagnostics.

Verifies every number in the worked examples added to:
  causal_inference_practical.md   (DiD small case, propensity matching / IPW small case)
  production_experimentation.md   (CUPED small case, SRM small case)
  time_series_fundamentals.md     (stationarity diagnostics, ACF/PACF, Ljung-Box, ARIMA vs naive)

The small cases use tiny hand-checkable numbers. The time-series example uses a
SIMULATED series with a fixed seed. Run from the repo root:
  python code/34_round11_worked_examples.py
"""
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import acf, adfuller, kpss, pacf


def did_example():
    print("=== 1. Difference-in-differences: small case (6 stores, 2 periods) ===")
    df = pd.DataFrame({
        "store": ["C1", "C2", "C3", "T1", "T2", "T3"],
        "treated": [0, 0, 0, 1, 1, 1],
        "before": [20, 24, 22, 26, 30, 28],
        "after": [23, 25, 24, 34, 36, 35],
    })
    print(df.to_string(index=False))
    g = df.groupby("treated")[["before", "after"]].mean()
    change = g["after"] - g["before"]
    print("group means:")
    print(g.round(4).assign(change=change.round(4)).to_string())
    did = change[1] - change[0]
    print(f"DiD = (treated change {change[1]:.4f}) - (comparison change {change[0]:.4f}) = {did:.4f}")
    naive_after = g.loc[1, "after"] - g.loc[0, "after"]
    print(f"naive after-only difference = {naive_after:.4f}")
    # Regression form on long data: y ~ treated + after + treated:after
    long = pd.concat([
        df[["store", "treated"]].assign(after=0, y=df["before"]),
        df[["store", "treated"]].assign(after=1, y=df["after"]),
    ])
    long["did"] = long["treated"] * long["after"]
    fit = sm.OLS(long["y"], sm.add_constant(long[["treated", "after", "did"]])).fit()
    print("regression y ~ treated + after + treated:after coefficients:")
    print(fit.params.round(4).to_string())
    # Change-score regression with a t interval (small sample)
    df["delta"] = df["after"] - df["before"]
    fit2 = sm.OLS(df["delta"], sm.add_constant(df[["treated"]])).fit()
    ci = fit2.conf_int().loc["treated"]
    print(f"change-score regression: DiD = {fit2.params['treated']:.4f}, SE = {fit2.bse['treated']:.4f}, "
          f"95% CI [{ci.iloc[0]:.4f}, {ci.iloc[1]:.4f}], p = {fit2.pvalues['treated']:.4f}, df = {int(fit2.df_resid)}")
    print("store changes:", df.set_index("store")["delta"].to_dict())


def matching_example():
    print("\n=== 2. Propensity score matching and IPW: small case (10 customers) ===")
    df = pd.DataFrame({
        "id": list("ABCDEFGHIJ"),
        "x": [1, 2, 3, 4, 5, 2, 3, 4, 5, 6],
        "treated": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
        "y": [10, 12, 13, 15, 18, 15, 17, 18, 21, 22],
    })
    print(df.to_string(index=False))
    t, c = df[df.treated == 1], df[df.treated == 0]
    print(f"naive difference in means = {t.y.mean():.4f} - {c.y.mean():.4f} = {t.y.mean() - c.y.mean():.4f}")
    print(f"mean x: treated = {t.x.mean():.4f}, control = {c.x.mean():.4f}")
    # Nearest-neighbour matching on x, with replacement
    pairs = []
    for _, r in t.iterrows():
        d = (c.x - r.x).abs()
        m = c[d == d.min()].iloc[0]
        pairs.append((r.id, m.id, r.x, m.x, r.y, m.y, r.y - m.y))
    pm = pd.DataFrame(pairs, columns=["treated", "match", "x_t", "x_c", "y_t", "y_c", "diff"])
    print(pm.to_string(index=False))
    print(f"matching estimate (ATT) = {pm['diff'].mean():.4f}")
    # Propensity scores from logistic regression of treatment on x
    logit = sm.Logit(df["treated"], sm.add_constant(df[["x"]])).fit(disp=0)
    df["ps"] = logit.predict(sm.add_constant(df[["x"]]))
    print("propensity scores:", df.set_index("id")["ps"].round(4).to_dict())
    # IPW for the ATT: treated weight 1, control weight ps/(1-ps), normalized within group
    wt = np.where(df.treated == 1, 1.0, df.ps / (1 - df.ps))
    df["w_att"] = wt
    mt = np.average(df.loc[df.treated == 1, "y"], weights=df.loc[df.treated == 1, "w_att"])
    mc = np.average(df.loc[df.treated == 0, "y"], weights=df.loc[df.treated == 0, "w_att"])
    print("ATT control weights ps/(1-ps):", df.loc[df.treated == 0].set_index("id")["w_att"].round(4).to_dict())
    print(f"IPW ATT = {mt:.4f} - {mc:.4f} = {mt - mc:.4f}")
    # IPW for the ATE
    wa = np.where(df.treated == 1, 1 / df.ps, 1 / (1 - df.ps))
    df["w_ate"] = wa
    mt = np.average(df.loc[df.treated == 1, "y"], weights=df.loc[df.treated == 1, "w_ate"])
    mc = np.average(df.loc[df.treated == 0, "y"], weights=df.loc[df.treated == 0, "w_ate"])
    print(f"IPW ATE (Hajek form) = {mt:.4f} - {mc:.4f} = {mt - mc:.4f}")
    # Balance after weighting: weighted mean x by group (ATT weights)
    bt = np.average(df.loc[df.treated == 1, "x"], weights=df.loc[df.treated == 1, "w_att"])
    bc = np.average(df.loc[df.treated == 0, "x"], weights=df.loc[df.treated == 0, "w_att"])
    print(f"ATT-weighted mean x: treated = {bt:.4f}, control = {bc:.4f}")


def cuped_example():
    print("\n=== 3. CUPED: small case (6 users per arm) ===")
    df = pd.DataFrame({
        "user": list("abcdefghijkl"),
        "variant": ["control"] * 6 + ["treatment"] * 6,
        "x": [2, 4, 5, 6, 8, 5, 3, 4, 6, 7, 9, 1],
        "y": [3, 5, 4, 7, 9, 6, 5, 4, 8, 8, 10, 9],
    })
    print(df.to_string(index=False))
    x, y = df.x.to_numpy(float), df.y.to_numpy(float)
    cov = np.cov(x, y, ddof=1)[0, 1]
    varx = np.var(x, ddof=1)
    theta = cov / varx
    xbar = x.mean()
    df["y_cuped"] = y - theta * (x - xbar)
    print(f"xbar = {xbar:.4f}, Cov(Y, X) = {cov:.4f}, Var(X) = {varx:.4f}, theta = {theta:.4f}")
    print(df.round(4).to_string(index=False))
    rho = np.corrcoef(x, y)[0, 1]
    print(f"corr(Y, X) = {rho:.4f}, rho^2 = {rho ** 2:.4f}")
    print(f"Var(Y) = {np.var(y, ddof=1):.4f}, Var(Y_cuped) = {np.var(df.y_cuped, ddof=1):.4f}, "
          f"ratio = {np.var(df.y_cuped, ddof=1) / np.var(y, ddof=1):.4f}")
    for col in ("y", "y_cuped"):
        c = df.loc[df.variant == "control", col].to_numpy()
        t = df.loc[df.variant == "treatment", col].to_numpy()
        res = stats.ttest_ind(t, c, equal_var=False)
        ci = res.confidence_interval()
        print(f"{col}: control mean = {c.mean():.4f}, treatment mean = {t.mean():.4f}, diff = {t.mean() - c.mean():.4f}, "
              f"Welch 95% CI [{ci.low:.4f}, {ci.high:.4f}], p = {res.pvalue:.4f}")
    print(f"means: x control = {df.loc[df.variant == 'control', 'x'].mean():.4f}, "
          f"x treatment = {df.loc[df.variant == 'treatment', 'x'].mean():.4f}")


def srm_example():
    print("\n=== 4. SRM: small case ===")
    for obs, planned in [((4850, 5150), (0.5, 0.5)), ((3400, 3300, 3300), (1 / 3, 1 / 3, 1 / 3)), ((6300, 2700), (0.7, 0.3))]:
        obs = np.array(obs, float)
        exp = np.array(planned) * obs.sum()
        chi2 = float(((obs - exp) ** 2 / exp).sum())
        dof = len(obs) - 1
        p = float(stats.chi2.sf(chi2, dof))
        print(f"observed {obs.astype(int).tolist()}, planned {np.round(planned, 3).tolist()}: expected {np.round(exp, 2).tolist()}, "
              f"chi2 = {chi2:.4f}, df = {dof}, p = {p:.5f}")


def ts_example():
    print("\n=== 5. Time-series diagnostics: SIMULATED monthly series, seed 2027 ===")
    rng = np.random.default_rng(2027)
    n = 120
    t = np.arange(n)
    eps = np.zeros(n)
    for i in range(1, n):
        eps[i] = 0.6 * eps[i - 1] + rng.normal(0, 1.0)
    y = 50 + 0.3 * t + 5 * np.sin(2 * np.pi * t / 12) + eps
    s = pd.Series(y, index=pd.period_range("2017-01", periods=n, freq="M"))
    print("first 12 values:", np.round(y[:12], 2).tolist())

    def diag(name, z):
        a = adfuller(z, result_object=True)
        with warnings.catch_warnings():
            # KPSS p-values come from a lookup table; outside it the p-value is capped at 0.01 or 0.10.
            warnings.simplefilter("ignore")
            k = kpss(z, regression="c", nlags="auto", result_object=True)
        print(f"{name}: ADF stat = {a.statistic:.4f}, p = {a.pvalue:.4f} | KPSS stat = {k.statistic:.4f}, p = {k.pvalue:.4f}")

    diag("levels", y)
    d1 = np.diff(y)
    diag("first difference", d1)
    # Seasonal difference: y_t - y_(t-12). Note np.diff(y, n=12) would be a 12th-order difference, not this.
    sd = y[12:] - y[:-12]
    diag("seasonal difference (lag 12)", sd)
    both = np.diff(sd)
    diag("seasonal + first difference", both)

    # Hand-checkable ACF on the first 8 values of the fully differenced series
    z = both
    print("\nfully differenced series, first 8 values:", np.round(z[:8], 4).tolist())
    m = z.mean()
    print(f"mean of differenced series = {m:.4f}")
    den = np.sum((z - m) ** 2)
    for lag in (1, 2, 11, 12):
        num = np.sum((z[lag:] - m) * (z[:-lag] - m))
        print(f"lag {lag}: numerator = {num:.4f}, denominator = {den:.4f}, r = {num / den:.4f}")
    a_all = acf(z, nlags=13)
    p_all = pacf(z, nlags=13)
    print("ACF lags 1-13: ", np.round(a_all[1:], 3).tolist())
    print("PACF lags 1-13:", np.round(p_all[1:], 3).tolist())
    band = 1.96 / np.sqrt(len(z))
    print(f"approx 95% band for white noise: +/- {band:.4f} (n = {len(z)})")

    # Model choice on the training part, evaluation on the last 12 months
    h = 12
    train, test = y[:-h], y[-h:]
    print(f"\ntrain = {len(train)} months, test = {len(test)} months")
    rows = {}
    snaive = y[-h - 12:-12]
    rows["seasonal naive"] = snaive
    cands = [(0, 1, 1), (1, 1, 0), (1, 1, 1), (2, 1, 1)]
    fits = {}
    for order in cands:
        for seasonal in [(0, 1, 1, 12), (1, 1, 0, 12)]:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                f = ARIMA(train, order=order, seasonal_order=seasonal).fit()
            name = f"SARIMA{order}x{seasonal}"
            fits[name] = f
            rows[name] = np.asarray(f.forecast(h))
    table = []
    for name, fc in rows.items():
        err = test - fc
        aic = fits[name].aic if name in fits else np.nan
        lb = np.nan
        if name in fits:
            lb = acorr_ljungbox(fits[name].resid[13:], lags=[12], return_df=True)["lb_pvalue"].iloc[0]
        table.append({"model": name, "AIC": aic, "Ljung-Box p (lag 12)": lb,
                      "test MAE": np.mean(np.abs(err)), "test RMSE": np.sqrt(np.mean(err ** 2))})
    tab = pd.DataFrame(table).set_index("model")
    print(tab.round(4).to_string())
    best = tab["AIC"].idxmin()
    print(f"lowest AIC: {best}")
    lb_naive = acorr_ljungbox(np.diff(train[12:] - train[:-12]), lags=[12], return_df=True)
    print(f"Ljung-Box on differenced training series (no model): p = {lb_naive['lb_pvalue'].iloc[0]:.4g}")


def main():
    pd.set_option("display.width", 140)
    did_example()
    matching_example()
    cuped_example()
    srm_example()
    ts_example()


if __name__ == "__main__":
    main()
