# Chapter 2 — Data and Sampling Distributions

> Summary notes in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020). Code: [02_distributions.py](../../../code/02_distributions.py), [03_bootstrap_ci_clt.py](../../../code/03_bootstrap_ci_clt.py). Topic guides: [distributions.md](../../../distributions.md), [sampling_bootstrap_clt.md](../../../sampling_bootstrap_clt.md).

## 1. Random sampling and bias

- **Population** means the whole set of interest. A **sample** is a subset of it. In a **simple random sample**, every member has an equal chance of selection. In a **stratified sample**, you sample randomly within strata such as regions.
- **Sample bias**: the sample systematically misrepresents the population. The classic case is the 1936 *Literary Digest* poll, which surveyed its own subscribers and car and phone owners, and so wrongly predicted Landon would beat Roosevelt.
- **Statistical bias** is systematic error, as opposed to random error.
- **Quality beats quantity.** A small, well-drawn random sample can beat a huge but biased dataset. Big data does help when you are looking for rare items in sparse data (the "long tail" of search queries).

## 2. Selection bias and regression to the mean

- **Selection bias** comes from how the data was chosen. Examples are data snooping, the "vast search effect" (try enough models and something looks significant), cherry-picked time intervals, and stopping an experiment when the results look good.
- Guard against it with a pre-specified hypothesis, random assignment, and a **holdout or target shuffling** check.
- **Regression to the mean**: extreme first measurements tend to be followed by less extreme ones. The "rookie of the year, then sophomore slump" pattern is luck partly reverting.

## 3. Sampling distribution, CLT and standard error

- The **sampling distribution** is the distribution of a statistic, such as $\bar{x}$, across many samples. It is narrower and more bell-shaped than the data's own distribution.
- **Central Limit Theorem**: the means of sufficiently large samples are approximately normal, even if the data is not.
- **Standard error** is the standard deviation of the sampling distribution:

$$
SE(\bar{x}) = \frac{s}{\sqrt{n}}
$$

  To halve the SE you need **4×** the sample size (the square-root-of-$n$ rule).
- Don't confuse the **SD** (spread of individual values) with the **SE** (spread of a statistic).

## 4. The bootstrap

Treat the sample as a stand-in for the population: resample **with replacement** and recompute the statistic.

```mermaid
flowchart TD
    S[Observed sample of size n] --> R[Draw n values WITH replacement]
    R --> C[Compute statistic: mean, median, coef...]
    C --> K{Repeat B times?}
    K -->|no| R
    K -->|yes| D[Bootstrap distribution]
    D --> E[SE = SD of the B statistics]
    D --> F[Percentile CI: e.g. 5th and 95th percentiles]
    D --> G[Bias = mean of boot stats - original stat]
```

- It works for any statistic, including the median, ratios, regression coefficients and model predictions. Bootstrap aggregation (**bagging**) is the basis of random forests (Chapter 6).
- It **does not** fix a small sample and does not create new information. It only tells you how a statistic would vary from sample to sample.
- *Resampling* is the broader family, which also includes permutation tests (Chapter 3).

## 5. Confidence intervals

An $x\%$ CI is the interval that would capture the true parameter in about $x\%$ of repeated samples. Bootstrap recipe for a 90% CI: take B bootstrap statistics, then trim 5% from each end.

- Higher confidence gives a wider interval. More data gives a narrower one.
- For data scientists, a CI is mainly a tool to show **how uncertain an estimate is**.

## 6. Distributions covered

| Distribution | Models | Key fact |
|--------------|--------|----------|
| Normal | Errors, means and totals of large samples | 68–95–99.7 rule. **Raw data is usually not normal** |
| Standard normal / z | Data rescaled as $z=(x-\bar{x})/s$ | Mean 0, SD 1. A **QQ-plot** compares the data's quantiles with normal ones |
| Long-tailed | Returns, incomes, counts | Assuming normality underestimates "black swans" |
| Student's t | Sampling distribution of means and of differences between means and regression coefficients with small $n$ | Thicker tails, family indexed by d.f. |
| Binomial | Number of successes in $n$ yes/no trials | Mean $np$, variance $np(1-p)$, roughly normal for large $n$ |
| Chi-square | Departures of observed counts from expected ones | Used for goodness of fit and independence |
| F | Ratio of variances (ANOVA, regression) | Between-group vs within-group variation |
| Poisson | Events per unit of time or space at rate $\lambda$ | Mean = variance = $\lambda$ |
| Exponential | Time between Poisson events | Mean $1/\lambda$, memoryless |
| Weibull | Time to failure when the rate changes over time | Shape $\beta>1$ means the failure rate increases |

See [distributions.md](../../../distributions.md) for formulas and Python.

## Key takeaways

1. Use random sampling and pre-specified hypotheses to protect against bias.
2. Estimate a statistic's variability with the bootstrap or the CLT, and report its SE or CI.
3. Most real data is not normal, so be careful with normal-based tail estimates.

---

[⬅ Ch 1 EDA](ch01_exploratory_data_analysis.md) · [Index](README.md) · [Ch 3 Experiments ➡](ch03_experiments_and_significance_testing.md)
