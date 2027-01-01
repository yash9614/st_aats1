# Project 2: Regression-Driver Analysis

**Question.** Which baseline measurements are associated with diabetes disease progression one year later, and how well does a linear model predict it? The goal is explanation (drivers), with a prediction check on the side.

**Data.** scikit-learn's bundled diabetes dataset: 442 patients, 10 baseline variables (age, sex, BMI, blood pressure, six serum measurements s1–s6) and a quantitative progression score one year after baseline. Loaded with `scaled=False` so variables are in original units. No missing values. The source codes sex as 1 or 2 without saying which is which, so the analysis keeps the codes (`code1`: 235 patients, `code2`: 207). Script: [analysis.py](analysis.py). Recorded output: [output.txt](output.txt).

## 1. EDA

- Target: mean 152.13, SD 77.09, skewness 0.439.
- Strongest marginal correlations with the target: BMI 0.586, s5 0.566, blood pressure 0.441, s4 0.430, s3 −0.395.
- Several serum measurements describe related quantities (total cholesterol, LDL, HDL and their ratio), so overlap between predictors is expected.

## 2. Method choice and justification

- **OLS with all baseline variables** because the question asks how each measure relates to progression while holding the others constant, and OLS gives coefficients with confidence intervals.
- **Standardized coefficients** to rank drivers measured in different units.
- **HC3 robust standard errors** because the constant-variance assumption may fail.
- **Cross-validated RMSE** against a mean baseline to check predictive value, plus ridge to see whether shrinkage helps.

## 3. Assumption checks

| Check | Result | Reading |
|---|---|---|
| Linearity / independence | Durbin–Watson 2.029 | No sign of serial correlation (rows are patients) |
| Normal residuals | Jarque–Bera p = 0.496 | Fine; with n = 442 normality matters little anyway |
| Equal variance | Breusch–Pagan LM = 26.145, p = 0.0035 | Heteroskedasticity: use robust SEs |
| Multicollinearity | VIF: s1 59.20, s2 39.19, s3 15.40, s5 10.08, s4 8.89; others ≤ 1.51 | Serum measures are strongly collinear |
| Influence | 22 points with Cook's D > 4/n; max Cook's D 0.0245 | Flags are numerous but none is large |

HC3 SEs are close to the ordinary ones (for example BMI 0.739 vs 0.717), and no conclusion changes.

## 4. Analysis

Model fit: $R^2 = 0.518$, adjusted $R^2 = 0.507$.

| Predictor | Coefficient | 95% CI | p |
|---|---|---|---|
| BMI (per unit) | 5.603 | [4.194, 7.012] | < 0.0001 |
| s5 (per unit) | 68.483 | [37.685, 99.282] | < 0.0001 |
| Blood pressure (per unit) | 1.117 | [0.674, 1.560] | < 0.0001 |
| Sex code 2 vs code 1 | −22.860 | [−34.330, −11.389] | 0.0001 |
| s1 | −1.090 | [−2.217, 0.037] | 0.058 |
| Age | −0.036 | [−0.463, 0.390] | 0.867 |

- **Collinearity changes the story.** s1 correlates positively with the target (0.212) but gets a negative coefficient, and its standardized coefficient (−0.489) is large only because it shares information with the other serum measures. Dropping s1 leaves adjusted $R^2$ almost unchanged (0.504 vs 0.507), brings the s5 coefficient down from 68.5 to 42.1, and makes s3 negative and significant (−0.923, p = 0.017). Individual serum coefficients are not stable enough to interpret one at a time.
- **Interaction:** adding sex × BMI gives an interaction coefficient of 2.774 (p = 0.021; likelihood-ratio p = 0.019). The BMI slope is 4.420 for sex code 1 and 7.194 for sex code 2.
- **Prediction:** 5-fold CV RMSE is 54.85 for OLS and 54.91 for ridge, against 77.19 for predicting the mean.

## 5. Interpretation

BMI, s5, blood pressure and sex are the clearest adjusted associations with progression. One BMI unit higher corresponds to about 5.6 points higher progression on average, holding the other variables constant, and the association is steeper in one sex group. The serum measurements matter as a group, but collinearity makes their separate coefficients unreliable. These are associations, not causal effects: the data are observational. The model explains about half the variance and cuts prediction error well below the mean baseline, but a typical error of about 55 points is still large relative to the target SD of 77.

## 6. Stakeholder write-up template

> **Question:** [what decision does this analysis support?]
> **Data:** [rows, period, outcome, predictors].
> **Main drivers:** [variable]: [coefficient] per [unit], 95% CI [low, high]. Repeat for 2–4 drivers.
> **What to be careful about:** [collinear variables, interactions, observational data].
> **How well does it predict?** Cross-validated error [x] vs baseline [y].
> **Recommendation:** [action], with [caveat].

## 7. Extensions

- Replace the serum block with principal components or a single summary score and compare.
- Fit the model with the interaction and report BMI slopes with CIs for each sex code.
- Check residuals vs fitted values for curvature in BMI and try a spline.
- Use bootstrap CIs for coefficients and compare with HC3.

Related notes: [correlation and regression](../../regression_correlation.md), [multicollinearity](../../inferential_statistics.md#multicollinearity).
