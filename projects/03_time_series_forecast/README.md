# Project 3: Time-Series Forecast with Baselines

**Question.** How many airline passengers should we expect each month next year, and does a seasonal forecasting model beat simple baselines?

**Data.** seaborn's `flights` dataset: monthly international airline passengers, January 1949 to December 1960 (144 months). Script: [analysis.py](analysis.py). Recorded output: [output.txt](output.txt).

## 1. EDA

- Strong upward trend: the yearly mean rises from 126.7 (1949) to 476.2 (1960).
- Clear yearly seasonality: average passengers peak in July (351.3) and August (351.1) and are lowest in November (232.8).
- The seasonal swing grows with the level: the STL seasonal amplitude rises from 48.5 (1949) to 250.9 (1960). That points to multiplicative seasonality.
- STL strength: trend 0.996, seasonal 0.975.
- ACF: lag 1 = 0.948, lag 12 = 0.760.
- ADF test on levels: p = 0.992 (consistent with non-stationarity). On the differenced log series: p = 0.071.

## 2. Method choice and justification

- **Baselines first:** naive, seasonal naive and drift. A model is only useful if it beats them.
- **Holt–Winters with additive trend and multiplicative seasonality**, because the trend is steady and the seasonal swings grow with the level.
- **Evaluation in time order:** a hold-out year (1960) plus rolling-origin evaluation with a 12-month horizon from six yearly origins (end of 1954 to end of 1959). Random splits would leak future information.

## 3. Assumption checks

- Trend and seasonality are present and strong (STL strengths above).
- Seasonality is multiplicative rather than additive (growing amplitude), which matches the chosen model.
- Forecast errors from overlapping rolling windows are dependent, so the interval check below is approximate.

## 4. Analysis

Hold-out, train on 1949–1959 and test on 1960:

| Method | MAE | RMSE | MAPE | MASE |
|---|---|---|---|---|
| Naive | 76.000 | 102.977 | 14.251% | 2.496 |
| Seasonal naive | 47.833 | 50.708 | 9.988% | 1.571 |
| Drift | 66.308 | 92.666 | 12.418% | 2.178 |
| Holt–Winters | 10.303 | 15.810 | 2.207% | 0.338 |

Rolling-origin averages (six origins, 12-month horizon):

| Method | MAE | RMSE | MAPE | MASE |
|---|---|---|---|---|
| Naive | 64.944 | 85.382 | 15.564% | 2.316 |
| Seasonal naive | 39.542 | 41.592 | 10.711% | 1.438 |
| Drift | 56.016 | 75.862 | 13.350% | 1.994 |
| Holt–Winters | 14.740 | 18.273 | 3.942% | 0.537 |

Forecast for 1961, fitted on all 144 months, with an empirical 95% interval built from the 12-step errors of 61 rolling origins:

| Month | Forecast | Low 95% | High 95% |
|---|---|---|---|
| Jan | 445.2 | 431.2 | 467.5 |
| Feb | 418.2 | 397.0 | 452.3 |
| Mar | 465.3 | 438.1 | 508.3 |
| Apr | 495.0 | 464.1 | 538.6 |
| May | 505.5 | 471.9 | 546.0 |
| Jun | 573.3 | 535.0 | 615.4 |
| Jul | 663.6 | 625.6 | 697.2 |
| Aug | 654.9 | 617.2 | 688.1 |
| Sep | 546.8 | 505.4 | 580.6 |
| Oct | 488.4 | 459.0 | 523.4 |
| Nov | 415.7 | 387.6 | 449.3 |
| Dec | 460.4 | 436.5 | 497.9 |

- 1961 total forecast: 6,132, compared with 5,714 in 1960.
- Leave-one-origin-out coverage of the nominal 95% interval: 676/732 = 92.3%, a little below nominal.

## 5. Interpretation

Holt–Winters beats every baseline clearly: on the rolling evaluation its MAE is 14.7, against 39.5 for the best baseline (seasonal naive). Its MASE below 1 means it beats the in-sample seasonal-naive benchmark. The forecast continues the upward trend with the summer peak. The intervals are useful but slightly too narrow (92.3% coverage), so treat them as approximate.

## 6. Stakeholder write-up template

> **Question:** [what will be planned with this forecast?]
> **Data:** [series, frequency, period].
> **Pattern:** [trend, seasonality, changing variance].
> **Accuracy:** [model] MAE [x] vs best baseline [name] MAE [y], evaluated on [hold-out / rolling origins].
> **Forecast:** [horizon] total [x]; peak [month, value] with interval [low, high].
> **Uncertainty:** [interval method and observed coverage].
> **Caveats:** [structural changes, short history, external events].

## 7. Extensions

- Compare with SARIMA and with ETS variants chosen by AIC.
- Forecast the log series and back-transform.
- Try prediction intervals from simulation in statsmodels and compare coverage.
- Evaluate horizons of 1, 3 and 6 months separately.

Related notes: [time-series basics](../../time_series_basics.md), [time series fundamentals](../../time_series_fundamentals.md). Small worked diagnostics: [stationarity, ACF/PACF, Ljung–Box and ARIMA vs a baseline](../../time_series_fundamentals.md#worked-example-stationarity-diagnostics-acfpacf-ljungbox-and-arima-vs-a-baseline).
