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
