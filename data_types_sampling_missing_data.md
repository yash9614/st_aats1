# Data Types, Measurement Scales, Sampling Techniques and Missing Data

> **Round 3 addition.** Sources:
> - The live-session notes *stats1.pdf* and *stats2.pdf* and the descriptive section of *Final Stats Intrerview Q&A.pdf*, from the "Complete Statistics" folder of [krishnaik06/The-Grand-Complete-Data-Science-Materials](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics)
> - *Practical Statistics for Data Scientists* (PSDS), 2nd ed., Ch. 1 ("Elements of structured data") and Ch. 2 ("Random sampling and sample bias", "Selection bias")
>
> All rewritten in my own words. Simulation: [code/19_book_gap_simulations.py](code/19_book_gap_simulations.py), section 3. Sampling designs compared.

## 1. Population, sample, parameter, statistic

| Term | Meaning | Symbol | Example (exit poll) |
|---|---|---|---|
| Population | every unit you care about | size $N$ | all voters in the state |
| Sample | the subset you actually observe | size $n$ | 5,000 voters interviewed at booths |
| Parameter | a number describing the population, usually unknown | $\mu,\ \sigma,\ p$ | true vote share of party X |
| Statistic | a number computed from the sample, used to estimate the parameter | $\bar x,\ s,\ \hat p$ | share of the 5,000 who said X |

Two kinds of statistics:
- **Descriptive statistics** summarize the data you have: centre, spread, shape, charts.
- **Inferential statistics** use a sample to reach conclusions about the population: estimates, intervals and tests. These conclusions always come with uncertainty.

## 2. Types of variables

```mermaid
flowchart TD
    V[Variable] --> QN[Quantitative / numeric]
    V --> QL[Qualitative / categorical]
    QN --> D[Discrete: counts — no. of children, bank accounts]
    QN --> C[Continuous: any value in an interval — height, rainfall, temperature]
    QL --> NO[Nominal: no order — gender, blood group, city]
    QL --> OR[Ordinal: ordered — education level, customer rating, T-shirt size]
    NO --> B[Binary: two categories — churned yes/no]
```

**PSDS view (Ch. 1).** Declaring a column as categorical or ordinal *tells the software how to treat it*: which chart to draw, how to encode it in a model (dummy or one-hot vs ordinal encoding), and which summary makes sense. The book's synonyms are collected in the [PSDS glossary](docs/pdf_notes/practical_statistics_for_data_scientists/glossary.md).

## 3. Scales of measurement (NOIR)

| Scale | Order? | Equal intervals? | True zero? | Valid summaries | Example |
|---|---|---|---|---|---|
| **Nominal** | no | no | no | mode, counts, proportions | eye colour, payment method |
| **Ordinal** | yes | no | no | + median, percentiles, rank correlation | satisfaction 1–5, race finishing position |
| **Interval** | yes | yes | no (zero is arbitrary) | + mean, SD, differences | temperature in °C, calendar year, IQ |
| **Ratio** | yes | yes | **yes** | + ratios, CV, geometric mean | height, income, time on page, Kelvin |

Quick checks:
- 20 °C is **not** "twice as hot" as 10 °C (interval scale), but 20 kg is twice 10 kg (ratio scale).
- Averaging ordinal codes (for example "mean rating 3.7") is common in practice, but it assumes equal gaps between categories. Report the median and the distribution too.
- The scale decides the tests:
  - nominal → chi-square
  - ordinal → Mann–Whitney, Kruskal–Wallis, Spearman
  - interval or ratio → t-test, ANOVA, Pearson (when their assumptions hold)

## 4. Sampling techniques

The goal is a sample that **represents** the population, so that statistics are unbiased estimates of parameters.

PSDS stresses that *data quality and the sampling design often matter more than sample size*. Its example is the 1936 *Literary Digest* poll, which drew 10 million responses from lists of car and telephone owners and still called the election wrong. George Gallup, polling only about 2,000 people chosen more scientifically, called it correctly.

| Technique | How | Pros | Cons / risk | Example |
|---|---|---|---|---|
| **Simple random (SRS)** | every unit has an equal chance; draw at random from a full list | unbiased; simple maths | needs a complete sampling frame; can miss small groups by chance | randomly pick 500 customer IDs |
| **Stratified** | split into homogeneous **strata** (gender, age band, region); SRS within each, proportionally or by design | lower SE; guarantees small groups appear | need stratum info for everyone; weight results back | survey men and women in proportion; oversample a small age band |
| **Systematic** | random start, then every $k$-th unit, with $k=N/n$ | easy in the field | biased if the list has a cycle matching $k$ | every 10th shopper at the exit |
| **Cluster** | randomly pick whole groups (schools, villages, stores), then survey everyone (or a sub-sample) inside | cheap when the population is spread out | units in a cluster are alike, so **SE is much larger** than SRS of the same $n$ | an RBI-style household survey picks villages first |
| **Convenience** | whoever is easy to reach | fast, cheap | strong **selection bias**; not representative | an online poll on your own page |
| **Snowball / volunteer** | participants recruit others / self-select | reaches hidden groups | bias towards connected or motivated people | rare-disease patient network |

What the simulation in code/19 shows: estimating a mean with $n=200$ from a population with four very different regions.

| Design | SE of the estimate |
|---|---|
| Simple random | 1.84 |
| Stratified (proportional) | **0.69** |
| Systematic on a list sorted by region | 0.74 (acts like implicit stratification) |
| Cluster (2 homogeneous clusters of 100) | **16.8** |

**Design effect.** Cluster samples need far more units for the same precision. Stratification buys precision for free when the strata differ.

**Bias vocabulary (PSDS Ch. 2):**
- **Sample bias** means the sample differs systematically from the population.
- **Selection bias** means choosing data in a way that is related to the outcome. Examples are survivorship, non-response, and the **vast search effect** (testing many hypotheses until one "works").
- See [PSDS deep dives](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md#1-vast-search-effect-and-target-shuffling).

## 5. Missing data

The Q&A PDF lists handling methods. The missingness **mechanism** decides which method is safe.

| Mechanism | Meaning | Example | Consequence |
|---|---|---|---|
| **MCAR**: missing completely at random | missingness is unrelated to anything | a lab sample dropped by accident | complete-case analysis is unbiased (just less power) |
| **MAR**: missing at random | missingness depends on *observed* variables | older respondents skip the income question, and age is recorded | complete-case analysis can be biased; imputation that uses age works |
| **MNAR**: missing not at random | missingness depends on the *missing value itself* | high earners hide their income | no method fixes it from the data alone; model the mechanism, run a sensitivity analysis, collect more data |

Handling methods, from simplest to most principled:

1. **Listwise deletion** (drop rows) or **pairwise deletion**. Fine under MCAR with little missingness.
2. **Single imputation**:
   - mean or median: shrinks the variance and distorts correlations
   - mode for categories
   - forward-fill for time series
   - regression or KNN imputation
   - Add a **missing-indicator** column so a model can learn from the missingness.
3. **Multiple imputation (MICE)**. Create $m$ imputed datasets, analyse each one, and pool the results with Rubin's rules. The pooled standard errors reflect the uncertainty of imputation.
4. **Model-based approaches**: full-information maximum likelihood (FIML), EM, or models that handle missing values natively (for example gradient-boosted trees).

**Rule.** Always report how much data was missing, where it was missing, and what you did. Check whether the conclusions change across methods.

## 6. Parametric vs non-parametric, and CV vs bootstrap

| | Parametric | Non-parametric |
|---|---|---|
| Assumes | a distribution family (often normal) with parameters | few or no distributional assumptions; often rank-based |
| Examples | t-test, ANOVA, Pearson $r$, linear regression | Mann–Whitney U, Wilcoxon signed-rank, Kruskal–Wallis, Spearman $\rho$, permutation tests |
| When | assumptions are roughly met, or $n$ is large (CLT) | small $n$, heavy skew or outliers, ordinal data |
| Trade-off | more power when the assumptions hold | robust, but slightly less power under normality |

| | Cross-validation | Bootstrap |
|---|---|---|
| Purpose | estimate **out-of-sample prediction error**; tune or choose models | estimate the **sampling variability** of a statistic (SE, CI) |
| How | split into $k$ folds; train on $k-1$, test on 1; rotate | resample $n$ rows *with replacement* many times; recompute the statistic |
| PSDS link | Ch. 4 (cross-validation), Ch. 6 | Ch. 2 (the bootstrap), Ch. 6 (bagging) |

## 7. Spearman rank correlation (stats3 notes)

Spearman's $\rho$ is Pearson's correlation applied to the **ranks**:

$$r_s=\frac{\operatorname{Cov}(R_X,R_Y)}{\sigma_{R_X}\,\sigma_{R_Y}}\qquad\text{(no ties: } r_s=1-\frac{6\sum d_i^2}{n(n^2-1)}\text{)}$$

Here $d_i$ is the rank difference for each pair.

It measures **monotonic**, not only linear, association. It resists outliers and suits ordinal data.

Example: for $x=1..10$ and $y=e^{x}$, Pearson $r<1$ but Spearman $r_s=1$.

## Related files

- [descriptive_statistics_extras.md](descriptive_statistics_extras.md)
- [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md)
- [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md)
- [PSDS Ch. 1 notes](docs/pdf_notes/practical_statistics_for_data_scientists/ch01_exploratory_data_analysis.md)
