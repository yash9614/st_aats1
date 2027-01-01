"""Project 3: time-series forecast with simple baselines.

Question: how many airline passengers should we expect each month next year,
and does a seasonal model beat the simple baselines?

Data: seaborn's "flights" dataset (monthly international airline passengers,
Jan 1949 - Dec 1960, 144 months). Downloaded by seaborn on first use and cached.

Run from the repo root:  python projects/03_time_series_forecast/analysis.py
"""
import warnings

import numpy as np
import pandas as pd
import seaborn as sns
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.seasonal import STL
from statsmodels.tsa.stattools import acf, adfuller

H = 12  # forecast horizon: one year
M = 12  # seasonal period


def metrics(actual, forecast, train):
    actual, forecast = np.asarray(actual, float), np.asarray(forecast, float)
    err = actual - forecast
    scale = np.mean(np.abs(train[M:] - train[:-M]))  # in-sample seasonal-naive MAE
    return {
        "MAE": np.mean(np.abs(err)),
        "RMSE": np.sqrt(np.mean(err ** 2)),
        "MAPE_%": 100 * np.mean(np.abs(err / actual)),
        "MASE": np.mean(np.abs(err)) / scale,
    }


def naive(train, h):
    return np.repeat(train[-1], h)


def seasonal_naive(train, h):
    return np.array([train[len(train) - M + (i % M)] for i in range(h)])


def drift(train, h):
    slope = (train[-1] - train[0]) / (len(train) - 1)
    return train[-1] + slope * np.arange(1, h + 1)


def holt_winters(train, h):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fit = ExponentialSmoothing(train, trend="add", seasonal="mul", seasonal_periods=M,
                                   initialization_method="estimated").fit(optimized=True)
    return np.asarray(fit.forecast(h)), fit


def main():
    flights = sns.load_dataset("flights")
    idx = pd.period_range("1949-01", periods=len(flights), freq="M")
    y = pd.Series(flights["passengers"].to_numpy(float), index=idx, name="passengers")
    print("=== Project 3: time-series forecast (seaborn flights) ===")
    print(f"months = {len(y)}, from {y.index[0]} to {y.index[-1]}")

    # 1. EDA
    print("\n--- EDA ---")
    yearly = y.groupby(y.index.year).agg(["mean", "min", "max"])
    print(yearly.round(1).to_string())
    month_means = y.groupby(y.index.month).mean()
    print("mean passengers by calendar month:")
    print(month_means.round(1).to_string())
    a = acf(y.to_numpy(), nlags=24)
    print("ACF lags 1, 6, 12, 24:", np.round(a[[1, 6, 12, 24]], 3).tolist())
    stl = STL(y, period=M, robust=True).fit()
    strength_trend = max(0, 1 - np.var(stl.resid) / np.var(stl.trend + stl.resid))
    strength_seas = max(0, 1 - np.var(stl.resid) / np.var(stl.seasonal + stl.resid))
    print(f"STL trend strength = {strength_trend:.3f}, seasonal strength = {strength_seas:.3f}")
    seas_amp = pd.Series(stl.seasonal).groupby(y.index.year).apply(lambda s: s.max() - s.min())
    print("seasonal amplitude by year (STL, additive decomposition of levels):")
    print(seas_amp.round(1).to_string())
    adf_level = adfuller(y, result_object=True)
    adf_diff = adfuller(np.diff(np.log(y.to_numpy())), result_object=True)
    print(f"ADF on levels: stat = {adf_level[0]:.3f}, p = {adf_level[1]:.4f}")
    print(f"ADF on differenced log series: stat = {adf_diff[0]:.3f}, p = {adf_diff[1]:.4f}")

    # 2. Hold-out: train on 1949-1959, test on 1960
    train, test = y.to_numpy()[:-H], y.to_numpy()[-H:]
    print(f"\n--- Hold-out evaluation: train {len(train)} months, test {len(test)} months (1960) ---")
    hw, fit = holt_winters(train, H)
    preds = {
        "naive": naive(train, H),
        "seasonal naive": seasonal_naive(train, H),
        "drift": drift(train, H),
        "Holt-Winters (add trend, mul season)": hw,
    }
    rows = {k: metrics(test, v, train) for k, v in preds.items()}
    print(pd.DataFrame(rows).T.round(3).to_string())
    print(f"Holt-Winters smoothing params: alpha = {fit.params['smoothing_level']:.3f}, "
          f"beta = {fit.params['smoothing_trend']:.3f}, gamma = {fit.params['smoothing_seasonal']:.3f}")
    print("1960 actual:  ", test.astype(int).tolist())
    print("Holt-Winters: ", np.round(hw, 1).tolist())
    print("seasonal naive:", np.round(preds["seasonal naive"], 1).tolist())

    # 3. Rolling-origin (walk-forward) evaluation, 12-month horizon, yearly origins
    print("\n--- Rolling-origin evaluation (horizon 12, origins at end of 1954..1959) ---")
    roll = {k: [] for k in preds}
    for end_year in range(1954, 1960):
        cut = (end_year - 1949 + 1) * 12
        tr, te = y.to_numpy()[:cut], y.to_numpy()[cut:cut + H]
        cand = {
            "naive": naive(tr, H),
            "seasonal naive": seasonal_naive(tr, H),
            "drift": drift(tr, H),
            "Holt-Winters (add trend, mul season)": holt_winters(tr, H)[0],
        }
        for k, v in cand.items():
            roll[k].append(metrics(te, v, tr))
    roll_tab = pd.DataFrame({k: pd.DataFrame(v).mean() for k, v in roll.items()}).T
    print(roll_tab.round(3).to_string())

    # 4. Final forecast for 1961 from all data, with residual-based interval
    print("\n--- Forecast for the next 12 months (1961), fitted on all 144 months ---")
    fc, full_fit = holt_winters(y.to_numpy(), H)
    # Empirical 95% interval: quantiles of 12-step-ahead rolling errors of Holt-Winters
    errs = []
    for cut in range(72, len(y) - H + 1):
        tr, te = y.to_numpy()[:cut], y.to_numpy()[cut:cut + H]
        errs.append(te - holt_winters(tr, H)[0])
    errs = np.array(errs)
    lo_q, hi_q = np.quantile(errs, [0.025, 0.975], axis=0)
    out = pd.DataFrame({
        "forecast": fc,
        "low_95": fc + lo_q,
        "high_95": fc + hi_q,
    }, index=pd.period_range("1961-01", periods=H, freq="M"))
    print(out.round(1).to_string())
    print(f"rolling origins used for the interval: {len(errs)}")
    print(f"1961 total forecast = {fc.sum():.0f} passengers, 1960 actual total = {test.sum():.0f}")

    # 5. Interval coverage check on the rolling origins (leave-one-origin-out)
    covered = 0
    total = 0
    for i in range(len(errs)):
        others = np.delete(errs, i, axis=0)
        lq, hq = np.quantile(others, [0.025, 0.975], axis=0)
        covered += int(((errs[i] >= lq) & (errs[i] <= hq)).sum())
        total += H
    print(f"leave-one-origin-out coverage of the 95% interval: {covered}/{total} = {100 * covered / total:.1f}%")


if __name__ == "__main__":
    main()
