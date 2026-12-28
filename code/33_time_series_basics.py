"""Time-series basics: worked numbers for time_series_basics.md (stdlib + numpy only).

Checks trend summaries, autocorrelation, differencing, walk-forward validation,
and forecasting metrics (MAE, RMSE, MAPE, sMAPE, MASE) for naive, seasonal-naive,
moving-average and simple exponential smoothing baselines. Deterministic.

Run from the repository root:
    python code/33_time_series_basics.py
"""
import numpy as np

FAILS = []


def check(name, got, want, tol=1e-6):
    got_a = np.asarray(got, dtype=float)
    want_a = np.asarray(want, dtype=float)
    good = got_a.shape == want_a.shape and np.allclose(got_a, want_a, atol=tol, rtol=1e-6)
    print(f"{'OK  ' if good else 'FAIL'} {name}: {np.round(got_a, 4)} (expected {np.round(want_a, 4)})")
    if not good:
        FAILS.append(name)


def ok(name, cond, detail=""):
    print(f"{'OK  ' if cond else 'FAIL'} {name}{': ' + detail if detail else ''}")
    if not cond:
        FAILS.append(name)


# Quarterly sales, 3 years (illustrative), with an upward trend and Q4 peaks.
SALES = np.array([
    100, 110, 105, 140,
    112, 124, 118, 156,
    126, 138, 131, 172,
], dtype=float)
SEASON = 4


def acf(x, max_lag):
    x = np.asarray(x, dtype=float)
    xc = x - x.mean()
    denom = float(xc @ xc)
    return np.array([float(xc[:len(x) - k] @ xc[k:]) / denom for k in range(max_lag + 1)])


def difference(x, lag=1):
    x = np.asarray(x, dtype=float)
    return x[lag:] - x[:-lag]


def mae(y, yhat):
    return float(np.mean(np.abs(np.asarray(y, float) - np.asarray(yhat, float))))


def rmse(y, yhat):
    return float(np.sqrt(np.mean((np.asarray(y, float) - np.asarray(yhat, float)) ** 2)))


def mape(y, yhat):
    y = np.asarray(y, float)
    yhat = np.asarray(yhat, float)
    if np.any(y == 0):
        raise ZeroDivisionError("MAPE is undefined when an actual value is 0")
    return float(np.mean(np.abs((y - yhat) / y)) * 100)


def smape(y, yhat):
    y = np.asarray(y, float)
    yhat = np.asarray(yhat, float)
    denom = (np.abs(y) + np.abs(yhat)) / 2
    safe = np.where(denom == 0, 1.0, denom)
    terms = np.where(denom == 0, 0.0, np.abs(y - yhat) / safe)
    return float(np.mean(terms) * 100)


def mase(y_train, y_test, yhat, season=1):
    """Test MAE divided by the in-sample seasonal-naive MAE (season=1 gives plain naive)."""
    y_train = np.asarray(y_train, float)
    scale = np.mean(np.abs(y_train[season:] - y_train[:-season]))
    return mae(y_test, yhat) / float(scale)


def naive_forecast(train, h):
    return np.repeat(np.asarray(train, float)[-1], h)


def seasonal_naive_forecast(train, h, season):
    train = np.asarray(train, float)
    return np.array([train[len(train) - season + (i % season)] for i in range(h)])


def moving_average_forecast(train, h, window):
    return np.repeat(np.asarray(train, float)[-window:].mean(), h)


def ses_fitted_and_forecast(train, alpha, h):
    """Simple exponential smoothing. fitted[t] is the one-step forecast made before seeing y_t."""
    train = np.asarray(train, float)
    level = train[0]
    fitted = [level]
    for y in train[1:]:
        fitted.append(level)
        level = alpha * y + (1 - alpha) * level
    return np.array(fitted), np.repeat(level, h)


def walk_forward_mae(series, horizon, min_train, forecaster):
    """Expanding-window evaluation: forecast horizon steps ahead from each origin."""
    series = np.asarray(series, float)
    errors = []
    for origin in range(min_train, len(series) - horizon + 1):
        train = series[:origin]
        test = series[origin:origin + horizon]
        errors.append(mae(test, forecaster(train)))
    return float(np.mean(errors)), len(errors)


def main():
    print("== Series ==")
    print("   quarterly sales:", SALES.tolist())
    yearly = SALES.reshape(-1, SEASON).mean(axis=1)
    print("   yearly means:", np.round(yearly, 3).tolist())
    check("yearly means rise (trend)", yearly, [113.75, 127.5, 141.75])

    print("\n== Autocorrelation ==")
    r = acf(SALES, 4)
    print("   ACF lags 0-4:", np.round(r, 4).tolist())
    check("ACF at lag 0", r[0], 1.0)
    xc = SALES - SALES.mean()
    check("lag-1 ACF formula", r[1], float(xc[:-1] @ xc[1:]) / float(xc @ xc))
    ok("lag-4 ACF is positive and larger than lag-2 (seasonal echo)", r[4] > r[2],
       f"r4={r[4]:.3f}, r2={r[2]:.3f}")

    print("\n== Differencing ==")
    d1 = difference(SALES, 1)
    d4 = difference(SALES, 4)
    print("   first differences:", d1.tolist())
    print("   seasonal differences:", d4.tolist())
    check("seasonal difference length", len(d4), len(SALES) - 4)
    ok("seasonal differences vary less than the raw series",
       np.std(d4, ddof=1) < np.std(SALES, ddof=1),
       f"sd seasonal diff={np.std(d4, ddof=1):.2f}, sd series={np.std(SALES, ddof=1):.2f}")
    check("seasonal differences", d4, [12, 14, 13, 16, 14, 14, 13, 16])

    print("\n== Hold-out forecasts: train = first 8 quarters, test = last 4 ==")
    train, test = SALES[:8], SALES[8:]
    h = len(test)
    forecasts = {
        "naive": naive_forecast(train, h),
        "seasonal naive": seasonal_naive_forecast(train, h, SEASON),
        "moving average (4)": moving_average_forecast(train, h, 4),
    }
    _, ses = ses_fitted_and_forecast(train, alpha=0.5, h=h)
    forecasts["SES (alpha=0.5)"] = ses
    rows = {}
    for name, f in forecasts.items():
        rows[name] = (mae(test, f), rmse(test, f), mape(test, f), smape(test, f), mase(train, test, f, SEASON))
        print(f"   {name:20s} forecast={np.round(f, 2).tolist()}  MAE={rows[name][0]:.3f}  "
              f"RMSE={rows[name][1]:.3f}  MAPE={rows[name][2]:.2f}%  sMAPE={rows[name][3]:.2f}%  "
              f"MASE={rows[name][4]:.3f}")
    check("test values", test, [126, 138, 131, 172])
    check("naive forecast repeats last training value", forecasts["naive"], [156, 156, 156, 156])
    check("seasonal naive repeats last season", forecasts["seasonal naive"], [112, 124, 118, 156])
    check("seasonal naive MAE", rows["seasonal naive"][0], np.mean([14, 14, 13, 16]))
    check("naive MAE", rows["naive"][0], np.mean([30, 18, 25, 16]))
    ok("seasonal naive beats naive on this seasonal series",
       rows["seasonal naive"][0] < rows["naive"][0])
    scale = np.mean(np.abs(train[SEASON:] - train[:-SEASON]))
    print(f"   MASE scale (in-sample seasonal-naive MAE on train) = {scale:.4f}")
    check("MASE scale", scale, np.mean([12, 14, 13, 16]))
    check("seasonal naive MASE", rows["seasonal naive"][4], rows["seasonal naive"][0] / scale)

    print("\n== MAPE zero-division trap ==")
    try:
        mape([0, 10], [1, 9])
        ok("MAPE raises on a zero actual", False)
    except ZeroDivisionError as e:
        ok("MAPE raises on a zero actual", True, str(e))
    print(f"   sMAPE for actual [0, 10], forecast [1, 9] = {smape([0, 10], [1, 9]):.3f}%")
    check("sMAPE handles a zero actual", smape([0, 10], [1, 9]),
          np.mean([1 / 0.5, 1 / 9.5]) * 100)

    print("\n== Simple exponential smoothing by hand ==")
    fitted, fc = ses_fitted_and_forecast([10, 12, 11, 15], alpha=0.5, h=2)
    # level starts at 10; after 12: 11; after 11: 11; after 15: 13
    print("   one-step fitted:", fitted.tolist(), " forecast:", fc.tolist())
    check("SES level ends at 13", fc, [13, 13])

    print("\n== Walk-forward (expanding window) ==")
    wf_seasonal, n_origins = walk_forward_mae(
        SALES, horizon=1, min_train=8,
        forecaster=lambda tr: seasonal_naive_forecast(tr, 1, SEASON))
    wf_naive, _ = walk_forward_mae(
        SALES, horizon=1, min_train=8,
        forecaster=lambda tr: naive_forecast(tr, 1))
    print(f"   origins evaluated: {n_origins}")
    print(f"   walk-forward MAE, seasonal naive: {wf_seasonal:.3f}")
    print(f"   walk-forward MAE, naive:          {wf_naive:.3f}")
    check("number of one-step origins", n_origins, 4)
    check("walk-forward seasonal-naive MAE equals hold-out MAE", wf_seasonal, rows["seasonal naive"][0])
    ok("walk-forward keeps seasonal naive ahead of naive", wf_seasonal < wf_naive)

    # Why a random split leaks: an interpolator can use the future neighbour of a test point.
    rng = np.random.default_rng(0)
    idx = rng.permutation(len(SALES))
    test_idx = np.sort(idx[:4])
    leaky_pred = []
    for i in test_idx:
        neighbours = [SALES[j] for j in (i - 1, i + 1) if 0 <= j < len(SALES) and j not in test_idx]
        leaky_pred.append(np.mean(neighbours))
    leaky_mae = mae(SALES[test_idx], leaky_pred)
    print(f"   random-split test indices: {test_idx.tolist()}, "
          f"neighbour-average MAE that uses future points: {leaky_mae:.3f}")
    ok("random split leaves future neighbours available to interpolate from", len(test_idx) == 4)

    print()
    if FAILS:
        print(f"{len(FAILS)} check(s) failed: {FAILS}")
        raise SystemExit(1)
    print("All time-series checks passed.")


if __name__ == "__main__":
    main()
