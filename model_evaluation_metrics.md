# Model Evaluation: Metrics, Cross-Validation, Bias-Variance and Regularization

> **Sources:** Krish Naik notes in [Nrish_Karik_SataDience/ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML) (`MSE,RMSE,MAE`, `7-Performance Metrics`, `5.3-Performance Metrics`, `Types Of Cross Validation`, `8-Overfitting And Underfitting`, `Ridge,Lasso And Elasticnet`, `12.2-Out of bag evaluation`, and the `Ridge Lassso Elastic Regression Practicals` notebooks) and [/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) (`7-Performance Metrics`, `8-Overfitting And Underfitting`). Explained in my own words, cross-linked with PSDS Ch 4–6. Code: [code/14_model_evaluation_cv_regularization.py](code/14_model_evaluation_cv_regularization.py). Part of the [ROADMAP](ROADMAP.md).

## Regression metrics

| Metric | Formula | Pros | Cons |
|--------|---------|------|------|
| MSE | $\frac1n\sum (y_i-\hat y_i)^2$ | Differentiable, so it works as a loss with a single global minimum for linear models | Squared units, and it heavily punishes outliers |
| MAE | $\frac1n\sum \lvert y_i-\hat y_i \rvert$ | Robust to outliers, same units as $y$ | Not differentiable at 0, so optimization needs subgradients |
| RMSE | $\sqrt{\text{MSE}}$ | Same units as $y$, and still penalizes large errors | Not robust to outliers |
| $R^2$ | $1-\frac{SS_{res}}{SS_{tot}}$ | Share of variance explained | Never decreases when you add features, even useless ones |
| Adjusted $R^2$ | $1-\frac{(1-R^2)(N-1)}{N-p-1}$ | Penalizes extra predictors | Still only a guide, so prefer cross-validated error |

**One big miss:** in the script, changing a single prediction from 4 to 14 moves MAE from 0.40 to 2.40, but MSE from 0.30 to 20.3.
**Adjusted $R^2$ worked example (round 7, from the Stats notes 7-Performance Metrics).** A model has $R^2=0.85$ with $N=50$ observations and $p=5$ predictors:

$$
\text{adjusted }R^2=1-\frac{(1-0.85)(50-1)}{50-5-1}=1-\frac{0.15\times49}{44}=1-0.1670\approx0.833 .
$$

The adjustment lowers $R^2$ to account for the five predictors. If the same $R^2$ came from 20 predictors, the adjusted value would be lower still.


## Classification metrics

| Metric | Formula | Ask yourself | Example where it matters |
|--------|---------|--------------|--------------------------|
| Accuracy | $\frac{TP+TN}{N}$ | Overall, how often is the model right? | Balanced classes only |
| Precision | $\frac{TP}{TP+FP}$ | Of the predicted positives, how many are real? | **Spam filter**: a false positive hides a real email |
| Recall | $\frac{TP}{TP+FN}$ | Of the real positives, how many did we catch? | **Disease screening**: a false negative misses a patient |
| F1 | $\frac{2PR}{P+R}$ | A balance of P and R (harmonic mean) | When FP and FN are equally costly |
| F-beta | $(1+\beta^2)\frac{PR}{\beta^2P+R}$ | $\beta<1$ weights precision, $\beta>1$ weights recall | F0.5 for spam, F2 for disease |

More metrics, including specificity, ROC/AUC, lift and imbalanced-data strategies, are in [PSDS Ch 5 notes](docs/pdf_notes/practical_statistics_for_data_scientists/ch05_classification.md).

## Cross-validation types

| Scheme | How it works | Use when | Caveat |
|--------|--------------|----------|--------|
| Hold-out (train/validation/test) | One random split | Lots of data | The score depends on the `random_state` |
| Leave-one-out (LOOCV) | $n$ fits, each holding out 1 row | Very small data | Expensive, and the estimate has high variance |
| Leave-p-out | All subsets of size p held out | Tiny data | Combinatorial cost |
| K-fold | Split into k folds and rotate | The default (k = 5 or 10) | Can leave a fold without any rare class |
| Stratified k-fold | K-fold keeping class proportions | Imbalanced classification | — |
| Time-series split | Train on the past, validate on the next block | Time-ordered data (sales, sentiment over time) | Never shuffle |

```mermaid
flowchart TD
    D[Dataset] --> T[Hold out a final TEST set]
    D --> CV{Cross-validate on the rest}
    CV -->|small n| L[LOOCV / leave-p-out]
    CV -->|general| K[K-fold]
    CV -->|imbalanced classes| S[Stratified K-fold]
    CV -->|time ordered| TS[Time-series split]
    K --> H[Tune hyperparameters: GridSearchCV / RandomizedSearchCV]
    S --> H
    TS --> H
    H --> F[Refit on all training data, score once on TEST]
```

For random forests, the **out-of-bag (OOB) score** gives a built-in validation estimate. Each tree is scored on the roughly 37% of rows its bootstrap sample left out.

## Bias-variance: underfitting vs overfitting

| | Train error | Test error | Diagnosis | Fixes |
|-|-------------|------------|-----------|-------|
| Underfit | High | High | **High bias** | Add features or complexity, reduce regularization |
| Good fit | Low | Low (close to train) | Low bias, low variance | — |
| Overfit | Very low | High | **High variance** | More data, regularization, pruning, simpler model, CV, ensembles |

$$
E[(y-\hat f(x))^2] = \text{Bias}^2 + \text{Variance} + \sigma^2_{\text{noise}}
$$

In the script, polynomial degree 1 gives test RMSE 0.59 (underfit), degree 3 gives 0.27 (good), and degree 15 gives 8.5 (overfit).

## Regularization: ridge, lasso and elastic net

$$
\text{Ridge: } \min \sum(y_i-\hat y_i)^2+\lambda\sum_j\beta_j^2\qquad
\text{Lasso: } \min \sum(y_i-\hat y_i)^2+\lambda\sum_j\lvert\beta_j\rvert
$$

$$
\text{Elastic net: } \min \sum(y_i-\hat y_i)^2+\lambda\left[\alpha\sum_j\lvert\beta_j\rvert+(1-\alpha)\sum_j\beta_j^2\right]
$$

- **Ridge (L2)** shrinks every coefficient toward 0 and helps with multicollinearity. It reduces overfitting.
- **Lasso (L1)** can set coefficients exactly to 0, so it does **feature selection**. In the script, a strong lasso kept exactly the 3 truly informative features out of 8.
- **Elastic net** combines both. It's good when there are groups of correlated features.
- **Always standardize** before penalizing, and choose $\lambda$ (sklearn's `alpha`) by CV with `RidgeCV`, `LassoCV` or `ElasticNetCV`.

---

[ROADMAP](ROADMAP.md) · [Must-know](MUST_KNOW_CONCEPTS.md) · [regression_correlation.md](regression_correlation.md) · [PSDS Ch 4](docs/pdf_notes/practical_statistics_for_data_scientists/ch04_regression_and_prediction.md)


## Round 8: train, validation and test split, and diagnosing fit from train vs test scores

> **Round 8 addition.** From a closer reading of `8-Overfitting And Underfitting` in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats), rewritten in my own words. Numbers are checked by [code/27_round8_bayes_tests_pca.py](code/27_round8_bayes_tests_pca.py).

The notes split 1000 data points 70/30 into 700 training rows and 300 test rows, then split the training part again into a training set and a **validation** set. The validation set is used to tune hyperparameters; the test set is touched once, at the end.

```mermaid
flowchart TD
    D[1000 data points] --> S[Split 70 / 30]
    S --> TR[Training part: 700 rows]
    S --> TE[Test set: 300 rows, held back]
    TR --> T2[Train split: fit model parameters]
    TR --> V[Validation split: tune hyperparameters]
    T2 --> M[Choose the best model]
    V --> M
    M --> F[Final evaluation on the test set]
```

### Reading train and test accuracy together

The notes give these patterns (accuracy figures as written in the notes):

| Pattern | Train accuracy | Test accuracy | Diagnosis | Bias / variance |
|---|---|---|---|---|
| Generalized model | about 90% | about 85% | Good fit | Low bias, low variance |
| Overfitting | about 90% | about 50% | Memorizes training data | Low bias, high variance |
| Underfitting | low | low | Too simple | High bias |

The gap between train and test scores is the practical signal: a small gap with good scores means the model generalizes; a large gap means overfitting; poor scores on both means underfitting.

### Common mistakes

- Tuning hyperparameters on the test set, which makes the test score optimistic.
- Judging a model only by training accuracy.
- Fixing overfitting by making the model more complex, or underfitting by adding regularization.
- Using a random split for time-ordered data.

### Interview-style Q&A

1. **Why a validation set?** To choose hyperparameters without using the test set, which should stay unseen until the final evaluation.
2. **How do you detect overfitting?** Training performance is much better than validation or test performance.
3. **How do you detect underfitting?** Both training and test performance are poor.
4. **Name fixes for overfitting.** More data, regularization, a simpler model, cross-validation, early stopping, ensembles.

