# Time Series Fundamentals for Data Scientists

Practical notes for the time series knowledge expected in product analytics and forecasting roles.

## Stationarity

A series is (weakly) stationary if its mean, variance, and autocorrelation do not change over time.

Most classical methods (ARIMA, many hypothesis tests) assume stationarity. Non-stationary series often have trends or changing variance.

**Checks:**
- Visual inspection of the plot
- Augmented Dickey-Fuller (ADF) test
- KPSS test (null is stationarity)

**Fixes:** Differencing, log transform, seasonal differencing.

## Seasonality and trend

- **Trend:** Long-term increase or decrease.
- **Seasonality:** Repeating pattern at fixed intervals (daily, weekly, yearly).

Common decomposition: Trend + Seasonal + Residual (STL or classical decomposition).

## Autocorrelation

Observations close in time are usually correlated.

- ACF: autocorrelation at different lags
- PACF: partial autocorrelation (useful for choosing AR order)

## Basic models

| Model | Good for | Notes |
|-------|----------|-------|
| Naive / Seasonal Naive | Strong seasonality, simple baseline | Hard to beat in many cases |
| ETS (Exponential Smoothing) | Trend + seasonality | State space models, good default |
| ARIMA / SARIMA | Stationary series with autocorrelation | Need to choose orders carefully |
| Prophet | Trend + seasonality + holidays | Easy to use, less flexible than pure statistical models |

## Cross-validation for time series

Never randomly shuffle.

Use **rolling origin** or **expanding window** validation:
- Train on data up to time t
- Validate on t+1 to t+h
- Move the origin forward

## Backtesting

Simulate how the model would have performed in the past by repeatedly training on historical data and forecasting the next period.

## Interview relevance

- “How do you validate a forecasting model?”
- “What is stationarity and why does it matter?”
- “How would you handle a time series A/B test?” (often needs special care for interference and autocorrelation)

---

*This is intentionally high-level. For deeper work, use statsmodels, sktime, or Prophet.*
