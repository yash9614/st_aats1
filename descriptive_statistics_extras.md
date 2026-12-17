# Descriptive Statistics — Extras

> **Sources:** the Krish Naik lecture notes in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) (`1-6-Stats`, `1-Measure Of Central Tendency`, `2-Measure Of Dispersion`, `5-Percentiles And Quartiles`, `6-5 number summary`, `7-Histogram And skewness`, `8-Correlation And Coefficient`), re-explained in my own words with my own numbers, plus cross-links to *Practical Statistics for Data Scientists* (2nd ed.). Part of the [ROADMAP](ROADMAP.md). Builds on [descriptive_statistics_outliers.md](descriptive_statistics_outliers.md). Code: [code/11_descriptive_five_number_skew.py](code/11_descriptive_five_number_skew.py).

## Descriptive vs inferential statistics

| | Descriptive | Inferential |
|-|-------------|-------------|
| Goal | Summarize and organize the data you have | Draw conclusions about a population from a sample |
| Tools | Center, spread, shape, five-number summary, histograms, boxplots | Estimates, CIs, hypothesis tests (z, t, chi-square, ANOVA), regression |
| Example | "The average height of these 30 students is 165 cm" | "Is the average height of all students in the college 165 cm?" |

**Population vs sample notation:** $\mu, \sigma^2, N$ for a population, and $\bar x, s^2, n$ for a sample.

## Choosing a measure of central tendency

| Measure | Use when | Affected by outliers? | Data types |
|---------|----------|-----------------------|------------|
| Mean | Symmetric data, no extreme values | Yes | Interval, ratio |
| Median | Skewed data or outliers (income, house prices) | No | Ordinal, interval, ratio |
| Mode | Categorical data, most common value. Can be bimodal | No | Nominal and all others |

**Feature engineering tip (from the notes):** impute missing **categorical** values with the mode, missing **skewed numeric** values with the median, and roughly symmetric numeric values with the mean.

## Measures of dispersion

| Measure | Formula | Notes |
|---------|---------|-------|
| Range | $\max - \min$ | Simple, but very sensitive to outliers |
| Population variance | $\sigma^2 = \frac{1}{N}\sum (x_i-\mu)^2$ | In squared units |
| Sample variance | $s^2 = \frac{1}{n-1}\sum (x_i-\bar x)^2$ | $n-1$ makes it unbiased |
| Standard deviation | $\sqrt{\text{variance}}$ | In the same units as the data |
| IQR | $Q_3 - Q_1$ | Robust |

**Worked example:** for $x = [5, 8, 12, 15, 20]$, $\mu = 12$, the squared deviations are $49, 16, 0, 9, 64$ (sum 138). So $\sigma^2 = 138/5 = 27.6$ and $s^2 = 138/4 = 34.5$.

## Percentiles, quartiles and the five-number summary

- **Percentile position (the $n+1$ convention):** $\text{position} = \frac{p}{100}(n+1)$ in the sorted data. Interpolate between neighbours when the position isn't a whole number. Software defaults differ: numpy uses linear interpolation by default, and `method="weibull"` gives the $n+1$ rule.
- **Percentile rank** of $x$: $\frac{\#\{\text{values below } x\}}{n}\times 100$.
- **Five-number summary:** min, $Q_1$, median, $Q_3$, max, which is what a boxplot draws.
- **Fences:** lower $= Q_1 - 1.5\,IQR$, upper $= Q_3 + 1.5\,IQR$. Points beyond them are drawn as outliers.

**Worked example:** take the sorted data 1, 2, 2, 2, 3, 3, 4, 5, 5, 5, 6, 6, 6, 6, 7, 8, 8, 9, 27, with $n = 19$.
- $Q_1$ is the $0.25 \times 20 = 5$th value, which is 3. The median is the 10th value, 5. $Q_3$ is the 15th value, 7.
- $IQR = 4$, so the fences are $[3-6,\ 7+6] = [-3, 13]$. **27 is an outlier.**
- The boxplot whisker stops at 9, the largest value inside the fence.

## Histograms, KDE and skewness

- A **histogram** bins numeric data. The bin width (or the number of bins) changes the picture, so try several. A **KDE** is a smoothed histogram that estimates the PDF.

| Shape | Mean / median / mode | Boxplot quartile gaps | Example |
|-------|----------------------|-----------------------|---------|
| Symmetric (normal) | mean = median = mode | $Q_3-Q_2 \approx Q_2-Q_1$ | Heights |
| Right (positive) skew | mean > median > mode | $Q_3-Q_2 > Q_2-Q_1$ | Income, wealth, website time |
| Left (negative) skew | mean < median < mode | $Q_2-Q_1 > Q_3-Q_2$ | Age at retirement, easy exam scores |

```mermaid
flowchart LR
    D[Numeric column] --> H[Histogram / KDE]
    H --> S{Shape?}
    S -->|symmetric| M1[Report mean +/- SD]
    S -->|skewed| M2[Report median + IQR; consider log / Box-Cox]
    S -->|multimodal| M3[Look for subgroups / segments]
    D --> B[Boxplot / five-number summary] --> O[Flag points outside 1.5 IQR fences]
```

## Covariance and correlation

$$
\operatorname{Cov}(X,Y)=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y),\qquad \operatorname{Cov}(X,X)=\operatorname{Var}(X),\qquad
\rho=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}
$$

**Worked example:** hours studied are $[2,3,4,5,6]$ and exam scores are $[50,60,70,80,90]$. The products of deviations are $40, 10, 0, 10, 40$, so $\text{Cov} = 100/4 = 25$ (positive) and $r = 1$.

| | Covariance | Pearson correlation | Spearman rank correlation |
|-|------------|---------------------|---------------------------|
| Range | Unbounded | $[-1, 1]$ | $[-1, 1]$ |
| Units | Product of the two variables' units | Unitless | Unitless |
| Captures | Direction of a linear relation | Direction and strength of a linear relation | Monotonic (possibly nonlinear) relation |
| Outliers | Sensitive | Sensitive | Robust |

**Uses in data science:** feature selection (drop one of two highly correlated features), spotting multicollinearity, and EDA heatmaps.

---

[ROADMAP](ROADMAP.md) · [Must-know](MUST_KNOW_CONCEPTS.md) · [PSDS Ch 1](docs/pdf_notes/practical_statistics_for_data_scientists/ch01_exploratory_data_analysis.md)


## Round 8: range, Spearman rank correlation worked, and common mistakes

> **Round 8 addition.** From a closer reading of `2-Measure Of Dispersion` and `8-Correlation And Coefficient` in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats), rewritten in my own words. Numbers are checked by [code/27_round8_bayes_tests_pca.py](code/27_round8_bayes_tests_pca.py).

### Range is fragile: a small example

For the ages 12, 13, 14, 15 and 16, the range is $16-12=4$. Add one person aged 60: the range becomes $60-12=48$, even though the other four values did not change. The IQR barely moves, which is why robust summaries are preferred when outliers exist.

### Spearman rank correlation, worked

Spearman correlation is the Pearson correlation computed on **ranks**:

$$
r_s=\frac{\operatorname{Cov}(R(x),R(y))}{\sigma_{R(x)}\,\sigma_{R(y)}}=1-\frac{6\sum d_i^2}{n(n^2-1)}\quad(\text{no ties}).
$$

The notes give this table:

| $x$ | $y$ | rank $R(x)$ | rank $R(y)$ | $d=R(x)-R(y)$ | $d^2$ |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 1 | 1 |
| 3 | 4 | 3 | 2 | 1 | 1 |
| 5 | 6 | 4 | 3 | 1 | 1 |
| 7 | 8 | 5 | 5 | 0 | 0 |
| 0 | 7 | 1 | 4 | $-3$ | 9 |

$$
\sum d_i^2=12,\qquad r_s=1-\frac{6\times12}{5\times24}=1-0.6=0.4 .
$$

The Pearson correlation on the raw values is about 0.493. The ranks differ because the pair $(0,7)$ breaks the otherwise perfect ordering: as $x$ rises from 0 to 7, $y$ rises, except that $x=0$ has $y=7$. Spearman is designed for monotonic relationships, including curved ones, and is less affected by outliers.

### Feature selection with correlation

The notes use a house-price dataset: size and number of rooms rise together with price (positive correlation). A feature whose correlation with the target is near 0, such as a count of people staying in the house in their sketch, is a candidate to drop. Two input features that are highly correlated with each other carry overlapping information, so one may be dropped. Correlation only detects linear or monotonic association, so check scatter plots before dropping a feature.

### Common mistakes

- Using the mean for skewed data with outliers; use the median.
- Reporting the range as a measure of spread when outliers exist.
- Dividing the population variance by $n-1$ or the sample variance by $n$ without thinking about which one is meant. `numpy.var` uses $n$ by default and `pandas` uses $n-1$.
- Interpreting a Pearson correlation near 0 as "no relationship"; a curved relationship can have $r\approx0$.
- Treating correlation as causation.
- Comparing covariance values across variables with different units; use correlation.

### Interview-style Q&A

1. **Mean vs median?** The mean uses every value and is pulled by outliers; the median is the middle value and is robust.
2. **Why divide by $n-1$ for sample variance?** The deviations are taken from the sample mean, which uses up one degree of freedom; $n-1$ makes the estimator unbiased.
3. **What is the IQR?** $Q_3-Q_1$, the spread of the middle 50%.
4. **Pearson vs Spearman?** Pearson measures linear association on values; Spearman measures monotonic association on ranks.
5. **Can covariance be larger than 1?** Yes. It has no fixed bounds; correlation is scaled to $[-1,1]$.

