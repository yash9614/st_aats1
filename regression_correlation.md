# Correlation and Regression

> Topic guide added from *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck), written in my own words. Chapter notes are in [docs/pdf_notes/practical_statistics_for_data_scientists/](docs/pdf_notes/practical_statistics_for_data_scientists/README.md). Code: [code/07_regression_diagnostics.py](code/07_regression_diagnostics.py). Related: [inferential_statistics.md](inferential_statistics.md) (multicollinearity, VIF) and [practical_interview_solutions.md](practical_interview_solutions.md) (OLS/WLS/ridge from scratch).

## Correlation

| Coefficient | Measures | Robust? |
|-------------|----------|---------|
| Pearson $r$ | Linear association | No (outliers) |
| Spearman $\rho$ | Monotonic association (Pearson on ranks) | Yes |
| Kendall $\tau$ | Concordant vs discordant pairs | Yes |

$$
r=\frac{\operatorname{cov}(X,Y)}{s_X s_Y},\qquad \operatorname{cov}(X,Y)=\frac{1}{n-1}\sum (x_i-\bar x)(y_i-\bar y)
$$

- $r^2$ in simple linear regression equals $R^2$.
- Correlation doesn't imply causation. Look for confounders and reverse causality.

## Simple and multiple linear regression

$$
\hat{\boldsymbol\beta} = (X^\top X)^{-1}X^\top y,\qquad
\hat b_1 = r\,\frac{s_Y}{s_X},\qquad \hat b_0=\bar y-\hat b_1\bar x
$$

**Metrics:** RMSE, $R^2 = 1 - SS_{res}/SS_{tot}$, adjusted $R^2 = 1-(1-R^2)\frac{n-1}{n-p-1}$, AIC, BIC, and **cross-validated RMSE**, which is the best guide for prediction.

**Coefficient inference:** $t_j = \hat b_j / SE(\hat b_j)$, with CI $\hat b_j \pm t_{\alpha/2,\,n-p-1}SE(\hat b_j)$.

## Assumptions (LINE) and how to check them

| Assumption | Check | Remedy |
|------------|-------|--------|
| **L**inearity | Residuals vs fitted, partial residual plots | Transformations, polynomials, splines, GAM |
| **I**ndependence | Study design, Durbin–Watson | Time-series models, clustered SEs |
| **N**ormal errors | QQ-plot of residuals | Only matters for small-sample inference. Bootstrap |
| **E**qual variance | Funnel shape, Breusch–Pagan test | WLS, log-transform $y$, robust (HC) SEs |

## Interpreting coefficients

- Each coefficient is the change in $y$ per unit of $x_j$ **with the other predictors held constant**.
- **Correlated predictors** can flip signs (the bedrooms example). **Confounders** that are left out bias the others.
- **Dummy variables**: $P$ levels become $P-1$ columns relative to a reference level.
- **Interactions** $x_1x_2$: the slope of $x_1$ depends on $x_2$.
- **Log transforms**: in $\log y = b_0 + b_1 x$, a one-unit increase in $x$ changes $y$ by about $100 b_1\%$.

## Influence diagnostics

$$
h_{ii} = [X(X^\top X)^{-1}X^\top]_{ii},\qquad
D_i = \frac{e_i^2}{p\,s^2}\cdot\frac{h_{ii}}{(1-h_{ii})^2}
$$

Flag records with leverage $h_{ii} > 2(p+1)/n$, Cook's $D_i > 4/(n-p-1)$, or a standardized residual with $\lvert r_i \rvert > 3$.

## Confidence vs prediction intervals

$$
\hat y_0 \pm t\,s\sqrt{x_0^\top(X^\top X)^{-1}x_0}\quad\text{(CI for the mean)}\qquad
\hat y_0 \pm t\,s\sqrt{1 + x_0^\top(X^\top X)^{-1}x_0}\quad\text{(PI for one value)}
$$

The extra "1" inside the prediction interval is the individual noise, which is why it is always wider.

## Beyond OLS

- **Weighted least squares** for unequal precision.
- **Ridge** (L2) and **lasso** (L1) shrink coefficients. The lasso also selects variables.
- **Polynomial and spline regression** and **GAMs** handle nonlinearity.
- **Logistic regression** for binary outcomes. See [Ch 5 notes](docs/pdf_notes/practical_statistics_for_data_scientists/ch05_classification.md).

```mermaid
flowchart TD
    A[Explore: scatter, correlation matrix] --> B[Fit OLS]
    B --> C{Diagnostics OK?}
    C -->|nonlinearity| D[Add polynomial / spline / GAM]
    C -->|heteroskedastic| E[WLS / robust SE / log y]
    C -->|high VIF| F[Drop or combine predictors / ridge]
    C -->|influential points| G[Investigate data errors]
    C -->|yes| H[Cross-validate and report RMSE + CIs]
    D --> B
    E --> B
    F --> B
    G --> B
```

---

**See also (round 2):** [model_evaluation_metrics.md](model_evaluation_metrics.md) for MAE/MSE/RMSE, adjusted R², cross-validation and ridge/lasso/elastic net, and [math_foundations.md](math_foundations.md) for the OLS derivation and gradient descent. Both draw on the Krish Naik ML notes in [Nrish_Karik_SataDience](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML).


## Round 8: multiple linear regression, worked

> **Round 8 addition.** From a closer reading of `6-Multiple Linear Regression` in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats), rewritten in my own words. The notes write the house-price model $h_\theta(x)=\theta_0+\theta_1x_1+\theta_2x_2+\theta_3x_3$ with rooms, size and location as inputs, and show the bowl-shaped cost $J(\theta_0,\theta_1)$. This section fits a small numeric example. Numbers are checked by [code/27_round8_bayes_tests_pca.py](code/27_round8_bayes_tests_pca.py).

Simple regression has one input: $h_\theta(x)=\theta_0+\theta_1x$, where $\theta_0$ is the intercept and $\theta_1$ the slope. Multiple regression adds inputs:

$$
\hat y=\theta_0+\theta_1x_1+\theta_2x_2+\dots+\theta_px_p .
$$

**Worked example.** Eight houses, with size in thousands of square units and the number of rooms:

| Size ($x_1$, thousands) | Rooms ($x_2$) | Price ($y$) |
|---|---|---|
| 0.8 | 2 | 95 |
| 1.0 | 3 | 120 |
| 1.2 | 3 | 135 |
| 1.5 | 3 | 160 |
| 1.8 | 4 | 190 |
| 2.0 | 4 | 205 |
| 2.4 | 5 | 240 |
| 3.0 | 5 | 290 |

Least squares, $\hat{\boldsymbol\theta}=(X^\top X)^{-1}X^\top y$, gives

$$
\hat y\approx 21.55+79.26\,x_1+6.09\,x_2,\qquad R^2\approx0.9995 .
$$

- $\theta_1\approx79.26$: one extra thousand units of size is associated with about 79 more price units, **holding rooms fixed**.
- $\theta_2\approx6.09$: one extra room is associated with about 6 more price units, holding size fixed.
- Size alone gives a slope of about 87.51. It is larger than 79.26 because size and rooms are correlated ($r\approx0.949$), so the size-only slope also absorbs part of the room effect.

This is the key intuition of "holding other variables constant": coefficients in a multiple regression are partial effects, and correlated predictors share credit.

### Common mistakes

- Reading a multiple-regression coefficient as the simple relationship between that input and the output.
- Comparing coefficient sizes across inputs measured on different scales.
- Adding predictors only to raise $R^2$; use adjusted $R^2$ or cross-validation.
- Ignoring multicollinearity, which makes individual coefficients unstable.

### Interview-style Q&A

1. **What changes from simple to multiple regression?** More than one input, so each coefficient is interpreted with the other inputs held constant.
2. **Why can a coefficient change sign when another predictor is added?** Correlated predictors and confounders change what is being held constant.
3. **How are the coefficients found?** By minimizing the sum of squared residuals, with the closed form $(X^\top X)^{-1}X^\top y$ or with gradient descent.

