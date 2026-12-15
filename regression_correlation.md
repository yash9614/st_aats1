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
