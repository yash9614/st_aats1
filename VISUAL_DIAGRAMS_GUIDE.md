# Visual Diagrams Guide

Eleven Mermaid diagrams for topics that are easier to understand visually: sampling designs, the bias–variance tradeoff, ROC vs precision-recall curves, hierarchical clustering dendrograms, and experiment diagnostics for interference and peeking. GitHub renders the `mermaid` blocks below directly. Labels that contain parentheses, colons or slashes are quoted so the diagrams stay valid.

## Contents

- [1. Sampling designs comparison](#1-sampling-designs-comparison)
- [2. Bias–variance tradeoff and underfitting/overfitting diagnostic](#2-biasvariance-tradeoff-and-underfittingoverfitting-diagnostic)
- [3. ROC vs precision-recall curves and threshold movement](#3-roc-vs-precision-recall-curves-and-threshold-movement)
- [4. Hierarchical clustering dendrogram and linkage choice](#4-hierarchical-clustering-dendrogram-and-linkage-choice)
- [5. Experiment design, interference and peeking diagnostic](#5-experiment-design-interference-and-peeking-diagnostic)
- [6. A metric moved unexpectedly: debug flow](#6-a-metric-moved-unexpectedly-debug-flow)
- [7. The A/B test is not significant: what next](#7-the-ab-test-is-not-significant-what-next)
- [8. Choosing a causal method for observational data](#8-choosing-a-causal-method-for-observational-data)
- [9. Time-series model choice](#9-time-series-model-choice)
- [10. Peeking and multiple testing](#10-peeking-and-multiple-testing)
- [11. Choosing a confidence interval method](#11-choosing-a-confidence-interval-method)

## 1. Sampling designs comparison

Probability samples let you estimate sampling error; non-probability samples are cheap but can be biased in ways that do not shrink with sample size. Background: [sampling techniques](data_types_sampling_missing_data.md#4-sampling-techniques), [sampling and bias](sampling_bootstrap_clt.md#sampling-and-bias).

```mermaid
flowchart TD
    S["Sampling designs"] --> P["Probability sampling: every unit has a known, non-zero chance"]
    S --> NP["Non-probability sampling: selection chances unknown"]
    P --> SRS["Simple random: every unit equally likely"]
    P --> STR["Stratified: sample within each subgroup"]
    P --> CLU["Cluster: sample whole groups, then units inside"]
    P --> SYS["Systematic: every k-th unit after a random start"]
    NP --> CON["Convenience: whoever is easy to reach"]
    NP --> SNO["Snowball: respondents recruit others"]
    SRS --> SRSW["Use when: a full list exists and the population is fairly uniform"]
    STR --> STRW["Use when: subgroups differ and all must be represented; lowers SE"]
    CLU --> CLUW["Use when: travel or listing cost is high; SE is larger if clusters are alike"]
    SYS --> SYSW["Use when: a list is ordered; avoid if the list has a repeating pattern"]
    CON --> CONW["Risk: selection bias, e.g. mall surveys"]
    SNO --> SNOW["Use for: hard-to-reach groups; not representative"]
```

| Design | Key property | Watch out for |
|--------|--------------|---------------|
| Simple random | Equal chance for every unit | Needs a complete sampling frame |
| Stratified | Sample each stratum; can oversample small strata with weights | Strata must be known in advance |
| Cluster | Cheap when groups are natural | Larger SE when units within a cluster are similar (design effect) |
| Systematic | Easy to implement | Periodicity in the list |
| Convenience / snowball | Fast and cheap | Bias that does not shrink with $n$ |

## 2. Bias–variance tradeoff and underfitting/overfitting diagnostic

Background: [bias-variance: underfitting vs overfitting](model_evaluation_metrics.md#bias-variance-underfitting-vs-overfitting), [reading train and test accuracy together](model_evaluation_metrics.md#reading-train-and-test-accuracy-together).

```mermaid
flowchart TD
    A["Compare training error and validation error"] --> B{"Is training error high?"}
    B -- "Yes" --> C{"Is validation error also high?"}
    C -- "Yes" --> D["Underfitting: high bias"]
    D --> D1["Add features or interactions, use a more flexible model, reduce regularization"]
    C -- "No" --> E["Check the split and metric: validation may be easier than training"]
    B -- "No" --> F{"Is validation error much higher than training error?"}
    F -- "Yes" --> G["Overfitting: high variance"]
    G --> G1["Get more data, regularize, simplify the model, use cross-validation, drop noisy features"]
    F -- "No" --> H{"Are both errors low enough for the business goal?"}
    H -- "Yes" --> I["Good fit: evaluate once on the held-out test set"]
    H -- "No" --> J["Both errors moderate: tune complexity, features and data quality"]
```

The tradeoff in one line: $\mathbb{E}\left[(y-\hat f(x))^2\right] = \text{Bias}^2 + \text{Variance} + \sigma^2$. As model complexity grows, bias falls and variance rises; validation error is typically U-shaped.

## 3. ROC vs precision-recall curves and threshold movement

Background: [classification metrics](model_evaluation_metrics.md#classification-metrics), [cost-based thresholds](practical_concepts_and_numbers_round6.md#16-cost-based-thresholds).

```mermaid
flowchart TD
    T["Choose a score threshold"] --> M{"Move the threshold down?"}
    M -- "Yes, lower threshold" --> L["More predicted positives"]
    L --> L1["Recall goes up"]
    L --> L2["False positives go up: precision often falls, FPR rises"]
    M -- "No, raise threshold" --> H["Fewer predicted positives"]
    H --> H1["Precision often rises"]
    H --> H2["Recall falls: more missed positives"]
    T --> C{"Is the positive class rare?"}
    C -- "Yes" --> PR["Prefer the precision-recall curve: it focuses on the rare positives"]
    C -- "No" --> ROC["ROC curve is fine: TPR vs FPR across thresholds"]
    PR --> COST["Pick the operating point from the cost of FP vs FN"]
    ROC --> COST
```

| Curve | Axes | Baseline for a random model | Best when |
|-------|------|-----------------------------|-----------|
| ROC | True positive rate vs false positive rate | Diagonal, AUC = 0.5 | Classes are roughly balanced, or ranking quality is the goal |
| Precision-recall | Precision vs recall | Horizontal line at the positive prevalence | Positives are rare (fraud, disease, defects) |

## 4. Hierarchical clustering dendrogram and linkage choice

Background: [hierarchical clustering](docs/pdf_notes/practical_statistics_for_data_scientists/ch07_unsupervised_learning.md#3-hierarchical-clustering), [choosing a clustering method](clustering_anomaly_detection.md#choosing-a-method).

The sketch below shows agglomerative clustering of five points. A and B merge first at a small height, D and E merge next, C joins D and E, and finally the two big clusters merge at the largest height. Cutting the tree at a chosen height gives the clusters.

```mermaid
flowchart BT
    A["Point A"] --> AB["Cluster AB: height 1"]
    B["Point B"] --> AB
    D["Point D"] --> DE["Cluster DE: height 2"]
    E["Point E"] --> DE
    C["Point C"] --> CDE["Cluster CDE: height 3"]
    DE --> CDE
    AB --> ALL["All points: height 6"]
    CDE --> ALL
```

```mermaid
flowchart LR
    L["Linkage: distance between two clusters"] --> S["Single: nearest pair of points"]
    L --> CO["Complete: farthest pair of points"]
    L --> AV["Average: mean distance over all pairs"]
    L --> W["Ward: increase in within-cluster variance"]
    S --> S1["Can chain into long, straggly clusters"]
    CO --> CO1["Compact clusters; sensitive to outliers"]
    AV --> AV1["Compromise between single and complete"]
    W --> W1["Tends to give similar-sized, round clusters"]
```

| Linkage | Cluster distance | Typical result |
|---------|------------------|----------------|
| Single | $\min_{i \in C_1, j \in C_2} d(i,j)$ | Chaining; good for non-elliptical shapes |
| Complete | $\max_{i \in C_1, j \in C_2} d(i,j)$ | Compact clusters |
| Average | mean of $d(i,j)$ over pairs | Middle ground |
| Ward | increase in total within-cluster sum of squares | Balanced, spherical clusters |

The height of a merge is the distance at which it happened. Large jumps in merge height suggest natural cut points.

## 5. Experiment design, interference and peeking diagnostic

Background: [production experimentation](production_experimentation.md), [experiment design edge cases](experiment_design_edge_cases.md).

```mermaid
flowchart TD
    A["Plan the experiment: primary metric, guardrails, MDE, sample size"] --> B{"Can one unit's treatment affect another unit?"}
    B -- "Yes: social network or messaging" --> C["Randomize clusters of connected users"]
    B -- "Yes: two-sided marketplace" --> D["Use switchback, geo or cluster randomization"]
    B -- "No" --> E["Randomize individual users"]
    C --> F["Run for full weeks and the planned sample size"]
    D --> F
    E --> F
    F --> G{"Sample ratio mismatch? chi-square p below 0.001"}
    G -- "Yes" --> H["Stop and debug assignment, logging or filtering"]
    G -- "No" --> I{"Did anyone stop early because p dipped below 0.05?"}
    I -- "Yes" --> J["Peeking inflated false positives: use the planned end or sequential methods"]
    I -- "No" --> K{"Does the effect fade or grow across cohorts?"}
    K -- "Yes" --> L["Check novelty or primacy effects with longer runs or holdbacks"]
    K -- "No" --> M["Read lift with confidence interval, guardrails and practical significance"]
    J --> M
    L --> M
```

---

Related: [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md) · [ROADMAP.md](ROADMAP.md) · [README.md](README.md)


## 6. A metric moved unexpectedly: debug flow

Use this when a dashboard metric jumps or drops and someone asks why.

```mermaid
flowchart TD
    A["A metric moved unexpectedly"] --> B{"Did data collection or definitions change?"}
    B -- "Yes" --> C["Fix logging, filters, joins or metric definition, then recompute"]
    B -- "No" --> D{"Is the move within normal variation?"}
    D -- "Yes" --> E["Compare with history and a confidence interval; keep monitoring"]
    D -- "No" --> F{"Is the move concentrated in one segment?"}
    F -- "Yes" --> G["Inspect that segment: mix shift, outage, campaign or bots"]
    F -- "No" --> H{"Did an experiment, release or external event happen?"}
    H -- "Yes" --> I["Estimate its effect with a proper comparison group"]
    H -- "No" --> J["Check seasonality, calendar effects and outliers"]
    G --> K["Write up cause, evidence and uncertainty"]
    I --> K
    J --> K
```

## 7. The A/B test is not significant: what next

```mermaid
flowchart TD
    A["A/B result is not significant"] --> B{"Did the SRM check pass?"}
    B -- "No" --> C["Debug assignment and logging before interpreting anything"]
    B -- "Yes" --> D{"Was the planned sample size reached?"}
    D -- "No" --> E["Keep running to the planned end; do not stop on interim looks"]
    D -- "Yes" --> F{"Does the confidence interval rule out the smallest worthwhile effect?"}
    F -- "Yes" --> G["Conclude no practically meaningful effect; do not ship for this metric"]
    F -- "No" --> H["Inconclusive: the test was underpowered for that effect"]
    H --> I["Options: more traffic, a lower-variance metric such as CUPED, or a larger change"]
    G --> J["Report effect size and interval, not just the p-value"]
    I --> J
```

## 8. Choosing a causal method for observational data

```mermaid
flowchart TD
    A["Estimate a causal effect without a randomized experiment"] --> B{"Is there a sharp eligibility cutoff?"}
    B -- "Yes" --> C["Regression discontinuity around the cutoff"]
    B -- "No" --> D{"Is there an instrument that shifts treatment only?"}
    D -- "Yes" --> E["Instrumental variables"]
    D -- "No" --> F{"Are there pre and post periods for treated and comparison groups?"}
    F -- "Yes" --> G["Difference-in-differences; check parallel pre-trends"]
    F -- "No" --> H{"Are the likely confounders measured?"}
    H -- "Yes" --> I["Regression adjustment, propensity matching or weighting; check balance"]
    H -- "No" --> J["Do not claim causality; collect better data or randomize"]
```

## 9. Time-series model choice

```mermaid
flowchart TD
    A["Forecast a time series"] --> B["Plot the series and compute a naive and seasonal-naive baseline"]
    B --> C{"Trend or seasonality present?"}
    C -- "Yes" --> D["Difference, seasonal difference or transform; confirm with ADF and KPSS"]
    C -- "No" --> E["Read ACF and PACF"]
    D --> E
    E --> F{"Seasonal spikes?"}
    F -- "Yes" --> G["Seasonal model: SARIMA or Holt-Winters with seasonality"]
    F -- "No" --> H["Non-seasonal model: ARIMA or exponential smoothing"]
    G --> I["Check residual Ljung-Box and compare AIC candidates"]
    H --> I
    I --> J{"Beats the baseline in rolling-origin evaluation?"}
    J -- "Yes" --> K["Use the model and report intervals"]
    J -- "No" --> L["Keep the baseline"]
```

## 10. Peeking and multiple testing

```mermaid
flowchart TD
    A["Planning to test significance"] --> B{"Will results be checked repeatedly over time?"}
    B -- "Yes" --> C{"Can interim looks be planned in advance?"}
    C -- "Yes" --> D["Use a sequential design: alpha spending or always-valid intervals"]
    C -- "No" --> E["Fix the sample size and end date, then analyse once"]
    B -- "No" --> F{"More than one metric, variant or segment?"}
    F -- "Yes" --> G["Correct for multiple comparisons: Bonferroni, Holm or FDR"]
    F -- "No" --> H["Single test at the pre-set alpha"]
    D --> I["Report the design and the correction used"]
    E --> I
    G --> I
    H --> I
```

## 11. Choosing a confidence interval method

```mermaid
flowchart TD
    A["Need an interval for a quantity"] --> B{"Which quantity?"}
    B -- "Mean" --> C{"Small sample and strongly skewed data?"}
    C -- "No" --> D["t interval"]
    C -- "Yes" --> E["Bootstrap interval, BCa if skewed"]
    B -- "Proportion" --> F{"Small n or proportion near 0 or 1?"}
    F -- "Yes" --> G["Wilson or exact interval"]
    F -- "No" --> H["Wald interval"]
    B -- "Median, ratio or other statistic" --> E
    B -- "Time series forecast" --> I["Interval from forecast errors at each horizon"]
    D --> J["State the confidence level and the repeated-sampling interpretation"]
    E --> J
    G --> J
    H --> J
    I --> J
```
