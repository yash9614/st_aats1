# Chapter 4 — Regression and Prediction

> Summary notes in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020). Code: [07_regression_diagnostics.py](../../../code/07_regression_diagnostics.py). Topic guide: [regression_correlation.md](../../../regression_correlation.md).

## 1. Simple linear regression

$$
Y = b_0 + b_1 X + e, \qquad \hat{Y}_i = \hat{b}_0 + \hat{b}_1 X_i, \qquad e_i = Y_i - \hat{Y}_i
$$

- **Least squares** picks the coefficients that minimize the residual sum of squares, $RSS=\sum (Y_i-\hat{Y}_i)^2$. It is sensitive to outliers.
- $\hat{b}_1 = \dfrac{\sum (X_i-\bar X)(Y_i-\bar Y)}{\sum (X_i-\bar X)^2}$ and $\hat{b}_0 = \bar Y - \hat b_1 \bar X$.
- Correlation measures the *strength* of a linear association. Regression *quantifies* it, as $\hat{b}_1$ units of $Y$ per unit of $X$.
- Regression serves two purposes. **Prediction** cares about accuracy on new data. **Explanation (profiling)** cares about the coefficients, and claiming causation needs an experiment or careful design.

## 2. Multiple linear regression

$$
Y = b_0 + b_1X_1 + \dots + b_pX_p + e
$$

**Assessing the model**:

| Metric | Formula / meaning |
|--------|-------------------|
| RMSE | $\sqrt{\frac{1}{n}\sum (y_i-\hat y_i)^2}$, the typical prediction error |
| RSE | Like RMSE but with $n-p-1$ d.f. |
| $R^2$ | $1-\dfrac{\sum (y_i-\hat y_i)^2}{\sum (y_i-\bar y)^2}$, the share of variance explained |
| Adjusted $R^2$ | Penalizes extra predictors |
| t-statistic | $\hat b_j / SE(\hat b_j)$, used to judge whether a predictor contributes |
| AIC | $2P + n\log(RSS/n)$. Lower is better. (BIC and Mallows $C_p$ are similar.) |

- **Cross-validation (k-fold)**: hold out 1/k of the data, fit on the rest, score the held-out fold, and rotate through all k folds. This is the honest estimate of out-of-sample error.
- **Model selection**: all-subsets, or forward, backward and stepwise selection driven by AIC. **Occam's razor**: prefer the simpler model. **Penalized regression** (ridge, lasso) shrinks coefficients instead of dropping them.
- **Weighted regression** (WLS): use weights such as $1/\text{variance}$ when records have different precision, or when a record stands for several observations.

## 3. Prediction using regression

- **Extrapolation is dangerous.** Don't predict outside the range of the training data.
- **Confidence interval**: uncertainty about a *mean* or a coefficient. **Prediction interval**: uncertainty about a *single new value*, which also includes the individual error, so it is much wider.
- To bootstrap a prediction interval, resample rows and refit, then add a randomly drawn residual to each prediction.

## 4. Factor (categorical) variables

- **Dummy (one-hot) encoding with $P-1$ columns** (reference coding). Using all $P$ columns plus an intercept gives perfect multicollinearity. (Note that for KNN and trees, all $P$ columns are fine.)
- Alternatives are *deviation coding* and *polynomial coding*.
- **Many levels**, such as zip codes: group them, for example by the median residual or by quantiles of a related variable.
- **Ordered factors** can be encoded as a single numeric variable.

## 5. Interpreting the regression equation

- **Correlated predictors** make individual coefficients hard to interpret, and their signs can flip. In the book's housing example, bedrooms has a *negative* coefficient because, with square footage held fixed, more bedrooms means smaller rooms.
- **Multicollinearity**: in the extreme case, one predictor is an exact linear combination of others, which makes the fit unstable. Detect it with the **VIF**: $VIF_j = 1/(1-R_j^2)$.
- **Confounding variable**: an important predictor left out of the model creates spurious coefficients. In the book's example, location is omitted.
- **Interactions** ($X_1X_2$): the effect of one predictor depends on another, for example the size premium being larger in expensive zip codes.

## 6. Regression diagnostics

| Issue | Diagnostic | Notes |
|-------|-----------|-------|
| Outliers | Standardized residual (residual / SE), with $\lvert z \rvert > 2.5$ or 3 suspicious | Use outliers to find data errors or anomalies |
| Influential points | **Hat value** (leverage) $> 2(P+1)/n$, **Cook's distance** $> 4/(n-P-1)$ | Matters for small data, washes out in big data |
| Heteroskedasticity | Residuals vs fitted (funnel shape), Breusch–Pagan test | The SEs are wrong. Consider WLS or robust SEs |
| Non-normal residuals | QQ-plot of residuals | Matters only for formal inference |
| Correlated errors | Durbin–Watson (for time series) | Breaks the independence assumption |
| Nonlinearity | **Partial residual plots** | Suggests polynomials, splines or a GAM |

For pure prediction, residual assumptions matter less than cross-validated accuracy.

## 7. Polynomial, spline and GAM regression

- **Polynomial**: add $X^2, X^3$. It can behave wildly at the edges.
- **Splines**: piecewise polynomials joined smoothly at **knots**. B-splines are the common basis.
- **GAM** (generalized additive model): fits a smooth function of each predictor and chooses the knots automatically.

```mermaid
flowchart LR
    D[Data] --> F[Fit OLS]
    F --> CV[Cross-validate RMSE / R2]
    F --> DG[Diagnostics: residual plots, leverage, Cook's D, VIF]
    DG -->|nonlinear| NL[Polynomial / spline / GAM]
    DG -->|unequal variance| W[WLS / robust SE]
    DG -->|collinear| P[Drop / combine / ridge / lasso]
    NL --> F
    W --> F
    P --> F
```

---

[⬅ Ch 3 Experiments](ch03_experiments_and_significance_testing.md) · [Index](README.md) · [Ch 5 Classification ➡](ch05_classification.md)
