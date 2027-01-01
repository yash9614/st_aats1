# Time Series Fundamentals for Data Scientists

Practical notes for the time series knowledge expected in product analytics and forecasting roles.

## Stationarity

A series is (weakly) stationary if its mean, variance, and autocorrelation structure do not change over time.

Most classical methods (ARIMA, many hypothesis tests on time series) assume stationarity. Non-stationary series often show trends or changing variance.

**Checks:**
- Visual inspection of the plot
- Augmented Dickey-Fuller (ADF) test (null = unit root / non-stationary)
- KPSS test (null = stationarity)

**Common fixes:** Differencing, log or Box-Cox transform, seasonal differencing.

## Seasonality and trend

- **Trend:** Long-term increase or decrease.
- **Seasonality:** Repeating pattern at fixed intervals (daily, weekly, yearly).

A common decomposition is: Trend + Seasonal + Residual (STL or classical decomposition).

## Autocorrelation

Observations close in time are usually correlated.

- **ACF:** autocorrelation at different lags
- **PACF:** partial autocorrelation (helps choose the AR order in ARIMA)

**Worked numbers:** [stationarity diagnostics, ACF/PACF, Ljung–Box and ARIMA vs a baseline](#worked-example-stationarity-diagnostics-acfpacf-ljungbox-and-arima-vs-a-baseline), checked by [code/34](code/34_round11_worked_examples.py). Model choice: [time-series model choice flow](VISUAL_DIAGRAMS_GUIDE.md#9-time-series-model-choice).

## Basic models

| Model | Good for | Notes |
|-------|----------|-------|
| Naive / Seasonal Naive | Strong seasonality, simple baseline | Often hard to beat |
| ETS (Exponential Smoothing) | Trend + seasonality | State-space models; good default |
| ARIMA / SARIMA | Stationary series with autocorrelation | Order selection matters |
| Prophet | Trend + seasonality + holidays | Easy to use; less flexible than pure statistical models |

## Cross-validation for time series

Never randomly shuffle time series data.

Use **rolling origin** or **expanding window** validation:
- Train on data up to time *t*
- Validate on *t+1* to *t+h*
- Move the origin forward and repeat

## Backtesting

Simulate how the model would have performed historically by repeatedly training on past data and forecasting the next period (or horizon).

## Interview relevance

- “How do you validate a forecasting model?”
- “What is stationarity and why does it matter?”
- “How would you handle a time-series A/B test?” (requires care for autocorrelation and potential interference)
- “When would you difference a series?”

---

*This is intentionally high-level. For implementation, use statsmodels, sktime, or Prophet.*

*Related: [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md) (for bootstrap ideas), [production_experimentation.md](production_experimentation.md)*


## Worked example: stationarity diagnostics, ACF/PACF, Ljung–Box and ARIMA vs a baseline

A **simulated** monthly series of 120 months (seed 2027) with a linear trend, yearly seasonality and autocorrelated noise. All numbers below are printed by [code/34_round11_worked_examples.py](code/34_round11_worked_examples.py), section 5. The first 12 values are 50.00, 52.91, 54.91, 55.09, 52.89, 53.63, 51.09, 48.98, 46.82, 46.36, 46.82, 49.62.

### Step 1: ADF and KPSS together

The two tests have opposite null hypotheses, so read them as a pair:

- **ADF:** $H_0$ = unit root (non-stationary). Small p supports stationarity.
- **KPSS:** $H_0$ = stationary. Small p supports non-stationarity.

| Series | ADF statistic | ADF p | KPSS statistic | KPSS p | Reading |
|---|---|---|---|---|---|
| Levels | −0.224 | 0.936 | 1.722 | ≤ 0.01 | Both say non-stationary |
| First difference $y_t - y_{t-1}$ | −10.141 | < 0.001 | 0.018 | ≥ 0.10 | Both say stationary, but seasonality may remain |
| Seasonal difference $y_t - y_{t-12}$ | −3.021 | 0.033 | 0.091 | ≥ 0.10 | Both say stationary at 5% |
| Seasonal + first difference | −3.989 | 0.0015 | 0.027 | ≥ 0.10 | Both say stationary |

KPSS p-values are capped by the lookup table, so they are reported as ≤ 0.01 or ≥ 0.10. The seasonal difference is $y_t - y_{t-12}$, not a 12th-order difference.

### Step 2: ACF by hand on the fully differenced series

The series after seasonal and first differencing starts −0.129, 0.974, −0.722, 3.252, −3.320, 0.286, −0.603, 0.698, ... and has mean −0.0072 and 107 values.

$$
r_k = \frac{\sum_{t=k+1}^{n} (z_t - \bar z)(z_{t-k} - \bar z)}{\sum_{t=1}^{n} (z_t - \bar z)^2}
$$

| Lag | Numerator | Denominator | $r_k$ |
|---|---|---|---|
| 1 | −41.679 | 242.555 | −0.172 |
| 2 | 22.825 | 242.555 | 0.094 |
| 11 | 19.466 | 242.555 | 0.080 |
| 12 | −90.229 | 242.555 | −0.372 |

### Step 3: reading ACF and PACF

| Lag | 1 | 2 | 3 | 4 | 5 | 6 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| ACF | −0.172 | 0.094 | −0.244 | 0.009 | −0.061 | 0.081 | 0.080 | −0.372 | −0.002 |
| PACF | −0.173 | 0.068 | −0.232 | −0.077 | −0.049 | 0.016 | 0.053 | −0.420 | −0.185 |

The approximate 95% band for white noise is $\pm 1.96/\sqrt{107} = \pm 0.190$.

- Lag 1 is negative and close to the band: differencing introduced some negative short-lag correlation.
- Lag 12 is clearly outside the band in both ACF (−0.372) and PACF (−0.420): a seasonal MA-type term, $(0, 1, 1)_{12}$, is a natural candidate.
- No slow decay remains, so no further differencing is needed.

### Step 4: residual Ljung–Box

The Ljung–Box test checks whether residual autocorrelations up to a lag are jointly zero. On the differenced training series **before** modelling, p = 0.0029, so structure remains. After fitting, a good model leaves residuals with a large p.

### Step 5: choose an order and compare with the baseline

Train on the first 108 months and forecast the last 12.

| Model | AIC | Residual Ljung–Box p (lag 12) | Test MAE | Test RMSE |
|---|---|---|---|---|
| Seasonal naive | — | — | 4.934 | 5.155 |
| SARIMA(0,1,1)(0,1,1)₁₂ | 316.896 | 0.739 | 0.944 | 1.087 |
| SARIMA(0,1,1)(1,1,0)₁₂ | 333.138 | 0.745 | 0.812 | 1.141 |
| SARIMA(1,1,0)(0,1,1)₁₂ | 317.269 | 0.734 | 0.982 | 1.125 |
| SARIMA(1,1,0)(1,1,0)₁₂ | 333.324 | 0.744 | 0.827 | 1.153 |
| SARIMA(1,1,1)(0,1,1)₁₂ | 319.486 | 0.713 | 1.038 | 1.191 |
| SARIMA(1,1,1)(1,1,0)₁₂ | 335.132 | 0.801 | 0.843 | 1.169 |
| SARIMA(2,1,1)(0,1,1)₁₂ | 315.161 | 0.940 | 1.348 | 1.502 |
| SARIMA(2,1,1)(1,1,0)₁₂ | 330.386 | 0.934 | 1.052 | 1.352 |

**Reading.**

- Every SARIMA model beats the seasonal-naive baseline by a wide margin (test MAE about 0.8–1.3 vs 4.9).
- All fitted models pass Ljung–Box (p from 0.71 to 0.94), so residuals look like white noise.
- The lowest AIC, SARIMA(2,1,1)(0,1,1)₁₂ at 315.161, has the **worst** test MAE of the SARIMA models (1.348). AIC and out-of-sample error can disagree, so confirm an AIC choice with rolling-origin evaluation.
- The ACF/PACF reading suggested $(0,1,1)_{12}$ seasonal terms, and models with that seasonal part have lower AIC than their $(1,1,0)_{12}$ counterparts.

Related: [time-series basics](time_series_basics.md), [Project 3: time-series forecast](projects/03_time_series_forecast/README.md).
