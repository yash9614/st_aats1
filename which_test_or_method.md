# Which Test or Method Do I Use? A Decision Guide

> **Round 4 addition.** A navigation aid built from the methods in *Practical Statistics for Data Scientists*, 2nd ed. and the rest of this repo. Start from your **question**, check the **data type**, then pick the method and its assumption-light alternative. Links point to notes with details and code.

## 1. Start from the question

```mermaid
flowchart TD
    Q{What is the question?} --> D[Describe one variable or relationships]
    Q --> E[Estimate a quantity with uncertainty]
    Q --> T[Compare groups or test a claim]
    Q --> P[Predict an outcome]
    Q --> U[Find structure without labels]
    D --> D1[Centre, spread, histogram, boxplot, correlation, contingency table]
    E --> E1[CI by formula or bootstrap]
    T --> T1{Outcome type?}
    T1 -->|numeric| T2[t-tests, ANOVA, permutation, rank tests]
    T1 -->|categorical / counts| T3[proportion z, chi-square, Fisher]
    T1 -->|time to event / rate| T4[Poisson / exponential models]
    P --> P1{Outcome type?}
    P1 -->|numeric| P2[Linear, spline, tree ensembles]
    P1 -->|class| P3[Logistic, LDA, naive Bayes, KNN, trees, boosting]
    U --> U1[PCA, K-means, hierarchical, model-based clustering]
```

## 2. Describing data (PSDS Ch. 1)

| Data | Summary | Plot | Robust alternative |
|---|---|---|---|
| One numeric variable | mean, SD | histogram, density, boxplot | median, trimmed mean, MAD, IQR |
| One categorical variable | counts, proportions, mode | bar chart | — |
| Numeric vs numeric | Pearson $r$ | scatter; hexbin/contour for many points | Spearman $\rho$ |
| Categorical vs categorical | contingency table, Cramér's V | mosaic / grouped bars | — |
| Numeric vs categorical | group means | side-by-side boxplots, violin plots | group medians |
| Rows represent different sizes | weighted mean | — | weighted median |

## 3. Estimating with uncertainty (PSDS Ch. 2)

| Quantity | Formula-based | Resampling alternative |
|---|---|---|
| Mean, large $n$ or normal data | $\bar x\pm z\,s/\sqrt n$ | bootstrap percentile / BCa CI |
| Mean, small $n$ | $\bar x\pm t_{n-1}\,s/\sqrt n$ | bootstrap |
| Proportion | $\hat p\pm z\sqrt{\hat p(1-\hat p)/n}$ (Wilson better for small $n$) | bootstrap |
| Median, ratio, correlation, any statistic | often no simple formula | **bootstrap** |
| Poisson rate (rare events) | exact chi-square interval; rule of three for 0 events | bootstrap |

See [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md) and [code/03](code/03_bootstrap_ci_clt.py).

## 4. Comparing groups and testing claims (PSDS Ch. 3)

| Question | Data | Standard test | If assumptions fail |
|---|---|---|---|
| Is the mean equal to a value? | 1 numeric sample | one-sample t (or z if $\sigma$ known) | Wilcoxon signed-rank; bootstrap CI |
| Is a proportion equal to a value? | binary | one-proportion z; exact binomial | exact binomial |
| Do two independent groups differ in mean? | numeric | Welch t | Mann–Whitney U; permutation test |
| Same subjects measured twice? | numeric pairs | paired t | Wilcoxon signed-rank on differences; paired permutation |
| Do 3+ groups differ? | numeric | one-way ANOVA → Tukey | Kruskal–Wallis; permutation ANOVA |
| Same subjects under 3+ conditions? | numeric repeated | repeated-measures ANOVA | Friedman test |
| Two factors, with interaction? | numeric | two-way ANOVA | permutation / regression with interactions |
| Do observed counts match expected proportions? | counts, 1 variable | chi-square goodness of fit | exact multinomial |
| Are two categorical variables associated? | counts, 2 variables | chi-square independence | Fisher exact (small counts); resampling chi-square |
| Does a numeric predictor relate to a numeric outcome? | numeric | correlation test; regression slope t | Spearman; permutation of residuals |
| Many groups or metrics tested | any | ANOVA / correction | Bonferroni, Holm, FDR |
| Ongoing experiment with many variants | binary reward | A/B/n test | multi-arm bandit (less regret) |

Decision flow for numeric outcomes:

```mermaid
flowchart TD
    A[Numeric outcome] --> B{How many groups?}
    B -->|1| C[One-sample t / Wilcoxon]
    B -->|2| D{Paired?}
    D -->|yes| E[Paired t]
    D -->|no| F[Welch t]
    B -->|3+| G{Same subjects across conditions?}
    G -->|yes| H[Repeated-measures ANOVA / Friedman]
    G -->|no| I{More than one factor?}
    I -->|yes| J[Two-way ANOVA]
    I -->|no| K[One-way ANOVA then Tukey]
    E --> L{Normal-ish or n large?}
    F --> L
    K --> L
    L -->|no| M[Rank or permutation version]
    L -->|yes| N[Report effect size + CI]
    M --> N
```

**Checks before trusting a test:**
- independence of observations
- rough normality or large $n$ for t-based tests
- expected counts of at least 5 for chi-square
- equal variances only for classic ANOVA (Welch and Games–Howell relax this)
- a pre-specified hypothesis and tails

## 5. Prediction (PSDS Ch. 4–6)

| Outcome | Interpretable baseline | Flexible models | Key metrics |
|---|---|---|---|
| Numeric | linear regression (OLS) | splines / GAM, KNN regression, random forest, boosting | RMSE, MAE, $R^2$ on CV |
| Binary | logistic regression | LDA, naive Bayes, KNN, trees, random forest, boosting | AUC, PR-AUC, recall/precision, lift, log loss |
| Multiclass | multinomial logistic | trees, forests, boosting, KNN | accuracy, macro-F1, confusion matrix |
| Counts | Poisson regression (GLM) | boosting with Poisson loss | deviance, MAE |

Choice rules of thumb:
- **Need explanations or coefficients?** Use regression or logistic regression, and check diagnostics.
- **Need accuracy with tabular data?** Try gradient boosting or random forests, tuned by cross-validation.
- **Small data, roughly normal predictors?** LDA or logistic regression.
- **Many irrelevant features or nonlinear interactions?** Tree ensembles.
- **Distance-based methods (KNN, K-means, PCA)?** Scale first.

## 6. Finding structure (PSDS Ch. 7)

| Goal | Data | Method |
|---|---|---|
| Reduce dimensions, visualize | numeric | PCA (scaled) |
| Visualize association | categorical contingency table | correspondence analysis |
| Partition into K groups | numeric, large | K-means |
| See nested grouping | numeric or mixed, moderate size | hierarchical (choose linkage) |
| Overlapping, elliptical clusters with probabilities | numeric | model-based (Gaussian mixtures), choose by BIC |
| Mixed numeric + categorical | mixed | Gower distance + hierarchical or PAM |
| Arbitrary shapes, noise | numeric | DBSCAN ([clustering guide](clustering_anomaly_detection.md)) |
| Flag anomalies | numeric | Isolation Forest, robust z-scores |

## 7. Quick reference: assumptions checklist

| Method | Main assumptions |
|---|---|
| t-test | independent observations; roughly normal data or large $n$; Welch relaxes equal variance |
| ANOVA | independent observations; normal residuals; equal variances (classic version) |
| Chi-square | independent observations; expected counts ≥ 5 |
| Pearson correlation | linear relationship; no extreme outliers |
| OLS regression | linearity; independent errors; constant variance and normality for inference |
| Logistic regression | independent observations; linear in the log-odds; not too few events per predictor |
| KNN / K-means / PCA | features on comparable scales |
| Naive Bayes | conditional independence of predictors given the class |

Back to: [ROADMAP](ROADMAP.md) · [Pitfalls](statistics_pitfalls.md) · [Index](statistics_materials_index.md)

## 8. Applied methods: worked examples and decision flows

| Situation | Worked example | Decision flow |
|---|---|---|
| A policy or rollout changed one group over time | [DiD, small case](causal_inference_practical.md#worked-example-difference-in-differences-small-case) | [Choosing a causal method](VISUAL_DIAGRAMS_GUIDE.md#8-choosing-a-causal-method-for-observational-data) |
| Users chose a treatment themselves | [Propensity matching and IPW, small case](causal_inference_practical.md#worked-example-propensity-score-matching-and-ipw-small-case) | [Choosing a causal method](VISUAL_DIAGRAMS_GUIDE.md#8-choosing-a-causal-method-for-observational-data) |
| An experiment needs more power without more users | [CUPED, small case](production_experimentation.md#worked-example-cuped-small-case) | [Peeking and multiple testing](VISUAL_DIAGRAMS_GUIDE.md#10-peeking-and-multiple-testing) |
| The observed split differs from the planned split | [SRM, small cases](production_experimentation.md#worked-example-srm-small-cases) | [A/B result not significant](VISUAL_DIAGRAMS_GUIDE.md#7-the-ab-test-is-not-significant-what-next) |
| A forecast model must be chosen | [Stationarity, ACF/PACF, Ljung–Box, ARIMA vs baseline](time_series_fundamentals.md#worked-example-stationarity-diagnostics-acfpacf-ljungbox-and-arima-vs-a-baseline) | [Time-series model choice](VISUAL_DIAGRAMS_GUIDE.md#9-time-series-model-choice) |
| A metric moved unexpectedly | — | [Metric debug flow](VISUAL_DIAGRAMS_GUIDE.md#6-a-metric-moved-unexpectedly-debug-flow) |
| An interval is needed | — | [Choosing a CI method](VISUAL_DIAGRAMS_GUIDE.md#11-choosing-a-confidence-interval-method) |
