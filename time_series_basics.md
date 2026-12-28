# Time-Series Basics for Interviews

A deeper, interview-oriented companion to [time_series_fundamentals.md](time_series_fundamentals.md). It covers trend, seasonality and cycles, stationarity, reading ACF and PACF, why random splits leak, forecasting metrics, and simple baselines. Every worked number is reproduced by [code/33_time_series_basics.py](code/33_time_series_basics.py) (standard library + NumPy only):

```bash
python code/33_time_series_basics.py
```

**Running example (illustrative quarterly sales).**

| Year | Q1 | Q2 | Q3 | Q4 | Yearly mean |
|------|----|----|----|----|-------------|
| 1 | 100 | 110 | 105 | 140 | 113.75 |
| 2 | 112 | 124 | 118 | 156 | 127.50 |
| 3 | 126 | 138 | 131 | 172 | 141.75 |

## Contents

- [1. Trend, seasonality and cycles](#1-trend-seasonality-and-cycles)
- [2. Stationarity](#2-stationarity)
- [3. ACF and PACF reading intuition](#3-acf-and-pacf-reading-intuition)
- [4. Why random train/test splits leak](#4-why-random-traintest-splits-leak)
- [5. Forecasting metrics](#5-forecasting-metrics)
- [6. Simple production baselines](#6-simple-production-baselines)
- [Interview questions with worked numbers](#interview-questions-with-worked-numbers)

## 1. Trend, seasonality and cycles

- **Trend:** a long-term increase or decrease. In the example, yearly means rise by about 14 each year.
- **Seasonality:** a pattern that repeats at a *fixed, known* period (hour of day, day of week, quarter). Q4 is always the peak here.
- **Cycle:** rises and falls that are *not* of fixed period, such as business cycles lasting several years.

A common decomposition is $y_t = T_t + S_t + R_t$ (additive) or $y_t = T_t \cdot S_t \cdot R_t$ (multiplicative, when seasonal swings grow with the level).

## 2. Stationarity

- **Strict stationarity:** the joint distribution of $(y_{t_1}, \dots, y_{t_k})$ is unchanged by shifting time.
- **Weak (second-order) stationarity:** constant mean, constant variance, and autocovariance that depends only on the lag.

**Checks.** Plot the series; the Augmented Dickey–Fuller (ADF) test has null "unit root / non-stationary", so a small p-value supports stationarity; the KPSS test has null "stationary".

**Fixes.**
- Trend: first differencing $y_t - y_{t-1}$.
- Seasonality: seasonal differencing $y_t - y_{t-m}$.
- Growing variance: log transform, then difference (log-differencing approximates percentage change).

**Worked seasonal differences** ($m = 4$) for the example: $[12, 14, 13, 16, 14, 14, 13, 16]$. Their SD is 1.41, compared with 21.29 for the raw series: the seasonal difference removes both the repeating quarterly pattern and most of the trend.

## 3. ACF and PACF reading intuition

- **ACF at lag $k$:** correlation between $y_t$ and $y_{t-k}$.
- **PACF at lag $k$:** correlation between $y_t$ and $y_{t-k}$ after removing the linear effect of the lags in between.

Example ACF, lags 0–4: $[1.000, 0.071, 0.307, -0.124, 0.457]$. The lag-4 value is the largest, a seasonal echo of the yearly pattern. With only 12 points these estimates are noisy, so treat them as a hint, not proof.

Rules of thumb for ARIMA orders on a stationary series:
- PACF cuts off after lag $p$, ACF decays gradually: AR($p$).
- ACF cuts off after lag $q$, PACF decays gradually: MA($q$).
- Slow ACF decay suggests the series still needs differencing.
- Spikes at seasonal lags suggest seasonal terms.

## 4. Why random train/test splits leak

A random split puts future points in the training set and past points in the test set. Because neighbouring times are correlated, the model can effectively "see" the future around each test point, so the test error is optimistic and does not reflect real forecasting, where only the past is known.

**Use walk-forward validation** (rolling origin):
1. Train on data up to time $t$.
2. Forecast the next $h$ periods and record the error.
3. Move $t$ forward (expanding window keeps all history; sliding window keeps a fixed length) and repeat.
4. Average the errors across origins.

In the script, one-step walk-forward evaluation from origin 8 onward uses 4 origins. Seasonal naive has walk-forward MAE 14.25 and naive has 22.50, the same ordering as the hold-out comparison.

## 5. Forecasting metrics

| Metric | Formula | Notes |
|--------|---------|-------|
| MAE | $\frac{1}{n}\sum |y_t - \hat y_t|$ | Same units as the data; robust to large errors |
| RMSE | $\sqrt{\frac{1}{n}\sum (y_t - \hat y_t)^2}$ | Penalizes large errors more |
| MAPE | $\frac{100}{n}\sum \left|\frac{y_t - \hat y_t}{y_t}\right|$ | Undefined or explodes when $y_t = 0$; biased toward under-forecasts |
| sMAPE | $\frac{100}{n}\sum \frac{|y_t - \hat y_t|}{(|y_t| + |\hat y_t|)/2}$ | Symmetric; still unstable when both are near 0 |
| MASE | $\dfrac{\text{MAE}_{\text{test}}}{\frac{1}{T-m}\sum_{t=m+1}^{T} |y_t - y_{t-m}|}$ | Scaled by in-sample (seasonal) naive error; < 1 beats that baseline; comparable across series |

**Zero trap.** For actual $[0, 10]$ and forecast $[1, 9]$, MAPE divides by zero. sMAPE is defined and equals about 105.26%.

## 6. Simple production baselines

Always compare a model with simple baselines. If it cannot beat them, it is not ready.

| Baseline | Forecast | Good when |
|----------|----------|-----------|
| Naive | $\hat y_{T+h} = y_T$ | Random-walk-like series |
| Seasonal naive | $\hat y_{T+h} = y_{T+h-m}$ | Strong, stable seasonality |
| Moving average | mean of the last $w$ values | No trend, noisy level |
| Simple exponential smoothing | $\ell_t = \alpha y_t + (1-\alpha)\ell_{t-1}$, forecast $= \ell_T$ | Level changes slowly, no trend or seasonality |

**Hold-out comparison.** Train on the first 8 quarters, test on the last 4: $[126, 138, 131, 172]$.

| Baseline | Forecast | MAE | RMSE | MAPE | sMAPE | MASE |
|----------|----------|-----|------|------|-------|------|
| Naive | 156, 156, 156, 156 | 22.25 | 22.94 | 16.31% | 15.17% | 1.618 |
| Seasonal naive | 112, 124, 118, 156 | 14.25 | 14.29 | 10.12% | 10.66% | 1.036 |
| Moving average (4) | 127.5, 127.5, 127.5, 127.5 | 15.00 | 22.94 | 9.34% | 10.38% | 1.091 |
| SES ($\alpha = 0.5$) | 137.66, 137.66, 137.66, 137.66 | 13.25 | 18.44 | 8.64% | 9.06% | 0.964 |

The MASE scale is the in-sample seasonal-naive MAE on the training data, $(12+14+13+16)/4 = 13.75$. Notice that SES has the lowest MAE but a worse RMSE than seasonal naive, because its flat forecast misses the Q4 peak of 172. Metrics can disagree, so choose the one that matches the business cost.

**SES by hand.** Series $[10, 12, 11, 15]$, $\alpha = 0.5$, starting level 10: after 12 the level is $0.5 \cdot 12 + 0.5 \cdot 10 = 11$; after 11 it is $0.5 \cdot 11 + 0.5 \cdot 11 = 11$; after 15 it is $0.5 \cdot 15 + 0.5 \cdot 11 = 13$. The forecast is 13.

## Interview questions with worked numbers

1. **[Conceptual] What is the difference between seasonality and a cycle?** Seasonality repeats at a fixed, known period, such as every December. A cycle rises and falls without a fixed period, such as multi-year economic cycles.

2. **[Conceptual] Define weak stationarity and explain why it matters.** Weak stationarity means constant mean, constant variance and autocovariance depending only on lag. Many classical models and tests assume it, and a non-stationary series can produce spurious relationships.

3. **[Conceptual] What does the ADF test's null hypothesis say?** The null is that the series has a unit root (is non-stationary). A small p-value is evidence for stationarity. KPSS flips the null, so using both is a useful cross-check.

4. **[Numerical] Compute the seasonal differences with $m=4$ for the running example.** $112-100=12$, $124-110=14$, $118-105=13$, $156-140=16$, then $126-112=14$, $138-124=14$, $131-118=13$, $172-156=16$. Result: $[12, 14, 13, 16, 14, 14, 13, 16]$.

5. **[Conceptual] How do you read ACF and PACF to choose ARIMA orders?** After making the series stationary: PACF cutoff at $p$ with gradual ACF decay suggests AR($p$); ACF cutoff at $q$ with gradual PACF decay suggests MA($q$); slow ACF decay suggests more differencing.

6. **[Conceptual] Why is a random train/test split wrong for time series?** It lets future observations influence training, and correlated neighbours leak information about test points. Evaluate with walk-forward or expanding-window validation that respects time order.

7. **[Numerical] Compute MAE for the naive and seasonal-naive forecasts on the hold-out.** Naive errors: $|126-156|=30$, $18$, $25$, $16$, MAE $= 89/4 = 22.25$. Seasonal-naive errors: $14, 14, 13, 16$, MAE $= 57/4 = 14.25$.

8. **[Numerical] Compute MASE for the seasonal-naive forecast.** Scale $= 13.75$, so MASE $= 14.25/13.75 \approx 1.036$. A value slightly above 1 means it did not beat the in-sample seasonal-naive error on this hold-out, largely because the trend makes each new year higher than the last.

9. **[Conceptual] Why can MAPE be a bad metric?** It is undefined when actuals are zero, explodes for small actuals, and penalizes over-forecasts more than under-forecasts. Use MAE, sMAPE or MASE when zeros or tiny values occur.

10. **[Numerical] Apply simple exponential smoothing with $\alpha = 0.5$ to $[10, 12, 11, 15]$.** Levels: 10, 11, 11, 13. The forecast for the next periods is 13. A larger $\alpha$ reacts faster to recent observations.

---

Related: [time_series_fundamentals.md](time_series_fundamentals.md) · [forecast accuracy](practical_concepts_and_numbers_round6.md#17-forecast-accuracy-mae-rmse-and-mape) · [smoothing and moving averages](practical_concepts_and_numbers_round6.md#18-smoothing-and-moving-averages) · [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md#time-series)
