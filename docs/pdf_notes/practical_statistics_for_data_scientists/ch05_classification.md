# Chapter 5 — Classification

> Summary notes in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020). Code: [08_classification_metrics.py](../../../code/08_classification_metrics.py).

Goal: predict a class, or better, a **propensity** (a probability) that you then threshold with a **cutoff**. With more than two classes, you can break the problem into a series of binary ones.

## 1. Naive Bayes

- Exact Bayes would need records that match the new record on *every* predictor, and these are almost never available.
- The naive assumption is that predictors are **conditionally independent given the class**:

$$
P(Y=i\mid X_1,\dots,X_p) \propto P(Y=i)\prod_{j=1}^{p}P(X_j\mid Y=i)
$$

- It works with categorical predictors. Numeric ones are either binned or modelled with a density, such as a Gaussian.
- The probabilities it produces are biased, but the **ranking** of classes is often good.

## 2. Discriminant analysis (LDA)

- Uses the **covariance matrix** of the predictors. Fisher's LDA finds the linear combination $w^\top x$ that maximizes between-class separation relative to within-class variation:

$$
\max_w \frac{w^\top S_B\, w}{w^\top S_W\, w}
$$

- It assumes normal predictors with a common covariance matrix, but is fairly robust in practice. It is also used for dimension reduction. QDA allows a separate covariance matrix per class.

## 3. Logistic regression

$$
p = \frac{1}{1+e^{-(b_0+b_1x_1+\dots+b_qx_q)}},\qquad
\text{Odds}=\frac{p}{1-p},\qquad
\log(\text{Odds}) = b_0+b_1x_1+\dots+b_qx_q
$$

- The **logit** (log-odds) is linear in the predictors. It is fit by **maximum likelihood** (iteratively), not least squares.
- $e^{b_j}$ is the **odds ratio**: the odds multiply by $e^{b_j}$ for each one-unit increase in $x_j$.
- It is a **GLM**: a random component (here binomial, or Poisson for counts) plus a link function (here the logit).
- Assess it with **deviance** (in place of RSS), AIC, and partial residuals. Splines and GAMs can be added just as in linear regression.

| | Linear regression | Logistic regression |
|-|-------------------|---------------------|
| Outcome | Numeric | Binary (as a probability) |
| Fitting | Least squares (closed form) | Maximum likelihood (iterative) |
| Residual analysis | Standard | Less useful. Partial residuals still help |

## 4. Evaluating classifiers

|  | Predicted 1 | Predicted 0 |
|--|-------------|-------------|
| **Actual 1** | TP | FN |
| **Actual 0** | FP | TN |

$$
\text{Accuracy}=\frac{TP+TN}{N},\;
\text{Precision}=\frac{TP}{TP+FP},\;
\text{Recall (sensitivity)}=\frac{TP}{TP+FN},\;
\text{Specificity}=\frac{TN}{TN+FP}
$$

- **The rare class problem**: when 1s are rare, predicting all 0s gives high accuracy but is useless.
- **ROC curve**: recall plotted against $1-$specificity across all cutoffs. **AUC** = 1 is perfect and 0.5 is random guessing.
- **Lift (gains)**: how much better the model finds 1s in its top-ranked decile than random selection would. Cumulative gains charts are related.

## 5. Strategies for imbalanced data

1. **Undersample** the majority class (or down-weight it).
2. **Oversample** or bootstrap the rare class (or up-weight it).
3. Generate synthetic data with **SMOTE**, which interpolates between rare records and their nearest neighbours.
4. **Cost-based classification**: put the real costs of false positives and false negatives into the cutoff and the evaluation metric, for example expected profit.
5. Lower the probability cutoff from 0.5 when catching 1s matters more.
6. Explore predictions visually, for example by plotting decision boundaries.

```mermaid
flowchart TD
    M[Model outputs propensity p] --> C{Cutoff}
    C --> CM[Confusion matrix]
    CM --> A[Accuracy]
    CM --> PR[Precision / Recall]
    CM --> SP[Specificity]
    M --> ROC[ROC curve and AUC: all cutoffs]
    M --> L[Lift / gains by decile]
    I[Imbalanced classes?] -->|yes| S[Under/oversample, SMOTE, weights, cost-based cutoff]
```

---

[⬅ Ch 4 Regression](ch04_regression_and_prediction.md) · [Index](README.md) · [Ch 6 Statistical ML ➡](ch06_statistical_machine_learning.md)
