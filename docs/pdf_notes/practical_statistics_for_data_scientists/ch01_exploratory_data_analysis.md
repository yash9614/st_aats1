# Chapter 1 — Exploratory Data Analysis (EDA)

> Summary notes in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020). Runnable code: [code/01_eda_location_variability.py](../../../code/01_eda_location_variability.py).

EDA comes first in any project. Tukey's idea was simple: summarize and plot the data before you model it.

## 1. Types of structured data

| Type | Subtype | Example | Typical summary |
|------|---------|---------|-----------------|
| Numeric | Continuous | wind speed, duration | mean, median, SD, histogram |
| Numeric | Discrete (counts) | number of clicks | mean, frequency table |
| Categorical | Nominal | state, product type | counts, proportions, bar chart, mode |
| Categorical | Binary | click / no-click | proportion |
| Categorical | Ordinal | rating 1–5 | median, frequency table |

Telling the software a column's type (for example a pandas `category` dtype) changes how plots, models and storage treat it.

**Rectangular data.** The basic object is a table: rows are *records* (cases, observations) and columns are *features* (variables, predictors). The *outcome* is also called the target, response or dependent variable. Non-rectangular data includes time series, spatial data and graph/network data.

## 2. Estimates of location (the "typical value")

| Estimate | Definition | Robust to outliers? |
|----------|------------|---------------------|
| Mean | $\bar{x} = \frac{1}{n}\sum x_i$ | No |
| Weighted mean | $\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$ | No |
| Trimmed mean | drop the $p$ smallest and $p$ largest values, then average | Yes (partly) |
| Median | 50th percentile | Yes |
| Weighted median | value where the cumulative weight reaches half the total | Yes |

- Use a **weighted mean** when records stand for groups of different sizes, for example a murder rate per state weighted by population, or when some sources are noisier.
- A **trimmed mean** sits between the mean and the median. Sports judging, which drops the highest and lowest scores, is a familiar example.
- An **outlier** is just an extreme value. It is not necessarily an error, but check it before you rely on it.

## 3. Estimates of variability (dispersion)

$$
\text{MeanAbsDev} = \frac{1}{n}\sum_{i=1}^{n}|x_i-\bar{x}|,\qquad
s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2,\qquad
\text{MAD} = \operatorname{median}\left(|x_i - m|\right)
$$

where $m$ is the median.

- The **$n-1$ (degrees of freedom)** divisor makes $s^2$ an unbiased estimator of the population variance. With large $n$ it barely matters.
- The SD and variance are **not robust**: squaring the deviations amplifies outliers.
- The median absolute deviation (MAD) and the **IQR** $=Q_3-Q_1$ are robust. For normal data, $\sigma \approx 1.4826\cdot \text{MAD}$.
- Percentiles (quantiles) describe the tails. For example, the 95th percentile of latency is a common SLA metric.

## 4. Exploring a distribution

| Tool | What it shows |
|------|---------------|
| Boxplot | Median, quartiles (the box), whiskers (by default up to 1.5×IQR) and outliers beyond them |
| Frequency table | Counts in equal-width bins |
| Histogram | The frequency table as a plot. Bin width changes the picture |
| Density plot (KDE) | A smoothed histogram. The y-axis is a density, so the area integrates to 1 |

## 5. Binary and categorical data

- Summarize with proportions, and plot with a **bar chart** (not a pie chart).
- **Mode** is the most frequent category.
- **Expected value** is the sum of each value times its probability. Example: offers worth \$300 (5%), \$50 (15%) and \$0 (80%) give $EV = 300(0.05) + 50(0.15) = \$22.50$ per signup.

## 6. Correlation

$$
r = \frac{\sum_{i}(x_i-\bar{x})(y_i-\bar{y})}{(n-1)\,s_x s_y}, \qquad -1 \le r \le 1
$$

- Pearson's $r$ measures **linear** association only. A strong curved relationship can still give $r\approx 0$.
- It is sensitive to outliers. Rank-based **Spearman's $\rho$** and **Kendall's $\tau$** are more robust.
- A **correlation matrix** (often shown as a heatmap) helps you spot redundant predictors, which matters for multicollinearity in Chapter 4.

## 7. Two or more variables

| Variable types | Tools |
|----------------|-------|
| Numeric vs numeric | Scatterplot. With very many points, use hexagonal binning or contour/density plots |
| Categorical vs categorical | Contingency table (counts and row/column percentages) |
| Numeric vs categorical | Side-by-side boxplots, violin plots |
| Many variables | Conditioning (faceting / small multiples) |

```mermaid
flowchart LR
    A[Raw data] --> B{Variable type?}
    B -->|numeric| C[Location: mean, median, trimmed mean]
    B -->|numeric| D[Spread: SD, IQR, MAD]
    B -->|numeric| E[Shape: boxplot, histogram, KDE]
    B -->|categorical| F[Counts, proportions, mode, bar chart]
    C --> G[Two variables: correlation, scatter, hexbin, contingency table, violin]
    D --> G
    E --> G
    F --> G
```

## Key takeaways

1. Robust statistics such as the median, trimmed mean, MAD and IQR protect you from extreme values.
2. Always plot the distribution. Summary numbers can hide multimodality and skew.
3. Correlation is not causation, and it captures only linear association.

---

[⬅ Index](README.md) · [Index](README.md) · [Ch 2 Sampling ➡](ch02_data_and_sampling_distributions.md)
