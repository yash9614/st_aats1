# Book Sections Covered in More Depth (Round 4)

> **Round 4 addition.** I compared the section list of *Practical Statistics for Data Scientists*, 2nd ed. (PSDS) with the chapter notes ch01–ch07 and the topic guides. The sections below were missing or only named in passing. Each is explained in my own words, with book page references (2nd ed.). Worked numbers are in [worked_examples_book_round4.md](../../../worked_examples_book_round4.md).

## Contents

1. [Exploratory graphics: hexbin, violins, conditioning, misleading charts](#1-exploratory-graphics) (Ch. 1, pp. 36–46)
2. [Prediction versus explanation](#2-prediction-versus-explanation) (Ch. 4, p. 149)
3. [Model selection and stepwise regression](#3-model-selection-and-stepwise-regression) (Ch. 4, p. 156)
4. [Weighted regression](#4-weighted-regression) (Ch. 4, p. 159)
5. [Factor variables with many levels, and ordered factors](#5-factors-with-many-levels-and-ordered-factors) (Ch. 4, pp. 167–169)
6. [Logistic regression as a GLM; assessing it](#6-logistic-regression-as-a-glm) (Ch. 5, pp. 210–219)
7. [Lift, gains charts and uplift](#7-lift-gains-and-uplift) (Ch. 5, p. 228)
8. [Distance metrics and Mahalanobis distance](#8-distance-metrics) (Ch. 6, p. 241)
9. [Variable importance in random forests](#9-variable-importance) (Ch. 6, p. 265)
10. [Correspondence analysis](#10-correspondence-analysis) (Ch. 7, p. 292)
11. [Exhaustive permutation tests](#11-exhaustive-permutation-tests) (Ch. 3, p. 102)

---

## 1. Exploratory graphics

**Many points, two numeric variables.** A scatterplot of a million points turns into a black blob. Two fixes:
- **Hexagonal binning** divides the plane into hexagons and colours each one by how many points fall in it.
- **Contour plots** draw lines of equal density, like elevation lines on a map, on top of a 2D density estimate.

Both show *where the mass is* instead of hiding it under overplotting.

**Numeric vs categorical.** Side-by-side **boxplots** compare medians and spread across groups. **Violin plots** add the density shape, so you can see bimodality that a boxplot hides.

**Many variables at once.** **Conditioning** (faceting, small multiples) repeats the same plot for each level of a third variable, for example house value vs square footage separately for each zip code. Patterns that are blurred in the combined plot often become clear within groups. This is the plotting cousin of confounding and Simpson's paradox.

**Misleading charts.** Bar charts should start at zero, and pie charts make it hard to compare similar-sized slices. The book points readers to the classic lessons on misleading graphs.

## 2. Prediction versus explanation

The same regression equation serves two different goals (PSDS credits Galit Shmueli's article on the distinction):

| | Explanation (profiling) | Prediction |
|---|---|---|
| Question | How is $Y$ related to the $X$s? | What $Y$ will a new case have? |
| Focus | coefficients $b_j$, their SEs, signs | fitted values $\hat Y$, out-of-sample error |
| Good model | interpretable, includes the right variables, checked assumptions | accurate on held-out data; may include proxies |
| Typical user | economists, public health, policy | marketing, credit scoring, forecasting |
| Causation | needs design or domain knowledge; the equation alone never proves direction | not required |

Consequences:
- A predictor that improves prediction can have an odd coefficient because it is a proxy for something else.
- Variable selection for explanation keeps interpretable variables. For prediction it keeps whatever reduces CV error.
- Judging a predictive model by p-values, or an explanatory model only by RMSE, answers the wrong question.

## 3. Model selection and stepwise regression

**Goal:** choose which predictors to keep, trading fit against complexity.

| Method | How it works | Risk |
|---|---|---|
| All subsets | fit every combination; compare with adjusted $R^2$, AIC, BIC or Mallows' $C_p$ | $2^p$ models; only feasible for small $p$ |
| Forward selection | start empty; add the variable that improves the criterion most | can miss combinations |
| Backward elimination | start full; remove the least useful variable | needs $n>p$ |
| Stepwise | forward, but allowed to drop variables added earlier | greedy; unstable |

Criteria:
- $\text{AIC}=2P+n\log(RSS/n)$
- BIC, which penalizes more heavily for large $n$
- adjusted $R^2$

**Book's caution.** These are *in-sample* methods. The chosen model's p-values and $R^2$ are optimistic because the same data was used to select and to evaluate. Judge the final model with cross-validation or holdout data. For prediction, penalized regression (ridge, lasso) or tree ensembles often beat stepwise selection. scikit-learn has no stepwise routine; the book's companion code supplies one, and sklearn offers sequential feature selection.

## 4. Weighted regression

Weighted least squares minimizes $\sum_i w_i(y_i-\hat y_i)^2$. The book gives two uses for data scientists:

1. **Inverse-variance weighting.** Observations measured with less precision, such as older or noisier records, get lower weights ($w_i\propto1/\sigma_i^2$). This is also a remedy for heteroskedasticity.
2. **Rows that stand for several cases.** In aggregated or survey data, $w_i$ is the number of original observations, or the survey weight, behind the row.

In the book's housing example, the weight grows with the year of sale. The weighted coefficients shift modestly, for example the square-footage coefficient from about 229 to about 245.

Python: \`LinearRegression().fit(X, y, sample_weight=w)\` or \`statsmodels.WLS\`. See [worked example 23](../../../worked_examples_book_round4.md#23-weighted-regression).

## 5. Factors with many levels, and ordered factors

**Many levels.** Zip codes can have tens of thousands of levels, and many appear only once. One dummy per level then adds noise and sparse columns, and can overfit. Options:
- Group levels by a prefix (the first digits of a zip code).
- Group by a related variable, such as median sale price.
- **Best:** group by the **median residual** from an initial model without the factor. Zip codes whose prices are higher or lower than the other variables explain are put together. The book's housing data groups 80 zip codes into five \`ZipGroup\` levels, and the top group raises the predicted price by almost a factor of three.
- Target or impact encoding (mean outcome per level, with smoothing) is the ML relative. Compute it inside cross-validation folds to avoid leakage.

**Ordered factors.** If levels have an order (small < medium < large), encoding them as one number (1, 2, 3) keeps the order and uses one degree of freedom. This assumes roughly equal steps. Polynomial contrasts are an alternative.

**Coding reminder.** A factor with $P$ levels gets $P-1$ dummies in regression with an intercept (reference coding). Other contrast schemes exist, such as deviation (sum) coding, where each level is compared with the overall mean.

## 6. Logistic regression as a GLM

A **generalized linear model** has three parts:
1. a linear predictor $\eta=b_0+b_1x_1+\dots$
2. a link function $g$ connecting the mean response to $\eta$
3. a response distribution

| Model | Response | Link | Distribution |
|---|---|---|---|
| Linear regression | numeric | identity | normal |
| Logistic regression | 0/1 | logit $\log\frac{p}{1-p}$ | binomial |
| Poisson regression | counts | log | Poisson |

Logistic regression is fitted by **maximum likelihood**, not least squares. The predicted probability is

$$p=\frac{1}{1+e^{-(b_0+b_1x_1+\dots)}}$$

**Assessing the model:**
- Coefficients and their z-values (Wald tests).
- **Deviance** and AIC as fit measures; there is no $R^2$ in the usual sense. Pseudo-$R^2$ measures exist.
- Classification metrics on held-out data: confusion matrix, ROC/AUC, lift.
- Linearity *in the log-odds*, not in the probability.

## 7. Lift, gains and uplift

With rare positives, the 0.5 cutoff may flag almost nothing. Instead of fixing a cutoff, **rank** the records by predicted probability and ask how much better the top slice is than random selection.

1. Sort by score, descending.
2. **Cumulative gains curve:** x = share of records contacted, y = share of all positives captured.
3. **Lift curve:** gains curve divided by the diagonal (random) line. Lift can also be reported per decile.

Example from [worked example 28](../../../worked_examples_book_round4.md#28-auc-and-lift): contacting the top 10% reaches 66.7% of the positives, a lift of 6.67.

**Uses.** Direct-mail targeting; choosing whom to audit when resources are limited (the book's tax-authority example); deciding how deep into the ranked list to go.

**Uplift** is different. After an A/B test, a model predicts each person's response under treatment *minus* their response under control. It targets people who are *persuaded* by the treatment, not just people who are likely to respond anyway.

## 8. Distance metrics

| Metric | Formula | Notes |
|---|---|---|
| Euclidean ($L_2$) | $\sqrt{\sum_j(x_j-z_j)^2}$ | default; sensitive to scale |
| Manhattan ($L_1$) | $\sum_j\lvert x_j-z_j\rvert$ | less sensitive to single large differences |
| Mahalanobis | $\sqrt{(\mathbf x-\mathbf z)^\top S^{-1}(\mathbf x-\mathbf z)}$ | accounts for scale **and correlation**; equivalent to Euclidean distance on the principal components |
| Gower | average of per-variable distances scaled to [0, 1] | mixed numeric and categorical data |

If two features are highly correlated, Euclidean distance effectively counts the same information twice. Mahalanobis treats them more like one feature. Its costs are computing and inverting the covariance matrix, which is unstable when there are many features or few records.

## 9. Variable importance

Random forests estimate how much each predictor contributes:

- **Mean decrease in impurity.** Add up the impurity reductions from splits on that variable, over all trees. It is fast, but biased towards variables with many distinct values or categories (continuous variables, high-cardinality factors). In sklearn it is \`feature_importances_\`.
- **Permutation importance** (mean decrease in accuracy). Shuffle one variable's values in out-of-bag or held-out data and measure how much performance drops. It is slower but more reliable, and it can be computed for any model with \`sklearn.inspection.permutation_importance\`.

Caveats:
- Correlated predictors share importance, so each can look weaker than it is.
- Importance is not causation.
- Importance says nothing about the direction of the effect.

See [worked example 31](../../../worked_examples_book_round4.md#31-trees-and-forests), where the two measures disagree on the third-ranked feature.

## 10. Correspondence analysis

PCA needs numeric variables. **Correspondence analysis (CA)** is its analogue for categorical data, used mainly to *visualize* associations in low-dimensional tables.

- **Input:** a contingency table. Rows are the categories of one variable, columns those of another, and cells are counts.
- **Computation:** scale the table by its margins and apply a singular value decomposition to the standardized residuals. This is the same family of matrix algebra as PCA.
- **Output:** a **biplot**. Row and column categories are plotted together, and categories that co-occur more than expected lie near each other. The axis labels show the share of "inertia" (association) each dimension explains. The units have no direct meaning.

In the household-tasks table in [worked example 35](../../../worked_examples_book_round4.md#35-correspondence-analysis), the residuals already show the associations that the biplot would display: laundry with "wife", dinner with "jointly", breakfast with "alternating" or "husband".

Tools: the R package \`ca\`, or \`prince.CA\` in Python. Unlike PCA, CA is not normally used as a preprocessing step for big data.

## 11. Exhaustive permutation tests

A permutation test compares the observed difference with the differences from reshuffled group labels.

- **Exhaustive:** evaluate *every* way of splitting the pooled data, $\binom{n_1+n_2}{n_1}$ of them. This gives an exact p-value, and is practical only for small samples.
- **Random (Monte Carlo):** draw a large number of random shuffles. The result approximates the exhaustive test, and gets closer as the number of shuffles grows. Use $(k+1)/(B+1)$ so the p-value is never exactly 0.
- **Bootstrap permutation:** shuffle *with* replacement. The book mentions it as a variant.

Example: 4 vs 4 observations give 70 splits and an exact $p=0.057$ ([worked example 15](../../../worked_examples_book_round4.md#15-exhaustive-permutation-test)).

---

[Index](README.md) · [Deep dives](book_deep_dives.md) · [Glossary](glossary.md)
