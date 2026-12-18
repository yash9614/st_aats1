# Sampling, the Bootstrap, the CLT and Confidence Intervals

> Topic guide added from *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck), written in my own words. Chapter notes are in [docs/pdf_notes/practical_statistics_for_data_scientists/](docs/pdf_notes/practical_statistics_for_data_scientists/README.md). Code: [code/03_bootstrap_ci_clt.py](code/03_bootstrap_ci_clt.py). See also [inferential_statistics.md](inferential_statistics.md).

## Sampling and bias

| Concept | Meaning |
|---------|---------|
| Simple random sample | Each member of the population has an equal chance of selection |
| Stratified sample | A random sample within each stratum, such as region or segment |
| Sample bias | The sample differs systematically from the population |
| Selection bias | Bias from *how* the data or results were chosen: data snooping, early stopping, cherry-picking |
| Regression to the mean | Extreme values tend to be followed by more typical ones |

Data quality usually matters more than data quantity. A well-designed random sample beats a huge convenience sample.

## Sampling distribution and the CLT

The statistic computed from a sample, such as $\bar x$, varies from sample to sample. Its distribution is the **sampling distribution**.

**Central Limit Theorem.** For i.i.d. data with mean $\mu$ and finite variance $\sigma^2$:

$$
\bar X_n \;\approx\; N\!\left(\mu,\ \frac{\sigma^2}{n}\right) \quad\text{for large } n
$$

**Standard error:** $SE=\dfrac{s}{\sqrt n}$. Quadrupling $n$ halves the SE.

In [code/03](code/03_bootstrap_ci_clt.py), sample means from a very skewed exponential population lose their skew as $n$ grows from 5 to 20 to 100, and their SD matches $\sigma/\sqrt n$.

## The bootstrap

```python
boot = [rng.choice(sample, size=len(sample), replace=True).mean() for _ in range(5000)]
se = np.std(boot, ddof=1)
ci_90 = np.percentile(boot, [5, 95])
```

- It works for **any statistic**: the median, percentiles, correlation, regression coefficients, AUC.
- **Bias estimate** = mean of the bootstrap statistics minus the original statistic.
- Refinements include the BCa interval (`scipy.stats.bootstrap`) and the *m-out-of-n* bootstrap.
- **Bagging** = bootstrap + aggregate predictions (random forests).
- **Limits**: it can't fix a tiny or biased sample, and it is unreliable for extreme quantiles such as the maximum.

## Confidence intervals

$$
\bar x \pm t_{\alpha/2,\,n-1}\,\frac{s}{\sqrt n}\qquad\text{(t-interval for a mean)}
$$

$$
\hat p \pm z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}\qquad\text{(Wald interval for a proportion)}
$$

- **Interpretation:** if you repeated the sampling many times, about $x\%$ of the intervals would contain the true value. The script checks this: the 90% t-interval had about 89.5% empirical coverage.
- Higher confidence gives a wider interval, and larger $n$ gives a narrower one.

```mermaid
flowchart LR
    P[Population] -->|random sample| S[Sample]
    S --> ST[Statistic]
    S -->|resample with replacement x B| BS[Bootstrap statistics]
    BS --> SE[Standard error]
    BS --> CI[Percentile CI]
    ST -->|CLT formula| SE2[s / sqrt n]
    SE2 --> CI2[t / z interval]
```

## Pitfalls

- Mixing up the SD (of the data) with the SE (of a statistic).
- Saying "there is a 95% probability that $\mu$ is in *this* interval". Under the frequentist view the parameter is fixed. The 95% is a property of the procedure.
- Ignoring selection bias. No interval can fix a non-random sample.


## Round 8: CLT simulation and a confidence-interval walk-through

> **Round 8 addition.** From a closer reading of the Stats notes `12-Central Limit Theorem` and `13-Estimates` in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats), rewritten in my own words. Numbers are checked by [code/26_round8_distributions_inference.py](code/26_round8_distributions_inference.py).

### CLT simulation: how fast do sample means become normal?

The notes show that repeated samples $S_1,\dots,S_m$ of size $n$ give means $\bar x_1,\dots,\bar x_m$ whose distribution becomes bell-shaped, even when the population is skewed, and that $n\ge30$ is the usual rule of thumb. The simulation below draws 20,000 samples for each $n$ from three populations (seed 8) and reports the SD and skewness of the sample means.

| Population | $n$ | SD of sample means | Skewness of sample means |
|---|---|---|---|
| Exponential (skewed) | 1 | 0.980 | 1.901 |
| Exponential | 2 | 0.698 | 1.393 |
| Exponential | 5 | 0.449 | 0.889 |
| Exponential | 30 | 0.184 | 0.374 |
| Exponential | 100 | 0.100 | 0.213 |
| Uniform (symmetric) | 1 | 0.287 | 0.016 |
| Uniform | 30 | 0.053 | $-0.010$ |
| Bernoulli(0.1) (very skewed) | 1 | 0.299 | 2.687 |
| Bernoulli(0.1) | 5 | 0.135 | 1.197 |
| Bernoulli(0.1) | 30 | 0.055 | 0.481 |
| Bernoulli(0.1) | 100 | 0.030 | 0.279 |

What to notice:

- The SD of the means shrinks like $\sigma/\sqrt n$: for the exponential, $1/\sqrt{100}=0.1$, matching 0.100.
- Skewness falls as $n$ grows, but the speed depends on the population. The symmetric uniform is already symmetric at $n=1$. The exponential is close to symmetric by $n=30$. The Bernoulli(0.1) is still visibly skewed at $n=30$, so "30" is a guideline, not a law. Rare events and heavy tails need larger samples.
- If the population is already normal, the mean is exactly normal for every $n$.

### Point and interval estimates

- A **point estimate** is one number, such as $\bar x=60$, used for an unknown parameter $\mu$.
- An **interval estimate** is a range, such as 55 to 65, that is meant to contain the parameter with a stated confidence.

### Confidence-interval walk-through

A sample of $n=25$ test scores has $\bar x=60$ and $s=10$. Build a 95% confidence interval for the mean.

1. **Standard error:** $SE=s/\sqrt n=10/5=2$.
2. **Critical value:** $\sigma$ is unknown, so use $t$ with $df=24$: $t_{0.025,24}=2.064$.
3. **Margin of error:** $2.064\times2=4.128$.
4. **Interval:** $60\pm4.128=(55.87,\ 64.13)$.

If $\sigma=10$ were known, the critical value would be $z=1.96$ and the interval $(56.08,\ 63.92)$, slightly narrower.

| Change | Effect on the interval |
|---|---|
| Larger confidence level (95% to 99%) | Wider |
| Larger $n$ | Narrower, by $1/\sqrt n$ |
| Larger $s$ | Wider |

```mermaid
flowchart TD
    A[Want an interval for a mean] --> B{Population sigma known?}
    B -->|yes, and data normal or n large| C[Use z: xbar +/- z SE with SE = sigma / sqrt n]
    B -->|no| D[Use t with df = n - 1: xbar +/- t SE with SE = s / sqrt n]
    C --> E[Report estimate, interval and confidence level]
    D --> E
    E --> F{Small n and strongly skewed data?}
    F -->|yes| G[Also check a bootstrap interval]
    F -->|no| H[Done]
```

**Common mistakes**

- Confusing the SD of the data with the SE of the mean. The SE is $s/\sqrt n$.
- Saying "95% probability that $\mu$ lies in this interval". The parameter is fixed; 95% describes the long-run success rate of the procedure.
- Using $z=1.96$ with a small sample and unknown $\sigma$; use $t$.
- Assuming the CLT rescues a biased sample. It describes random sampling error, not bias.

### Interview-style Q&A

1. **State the CLT.** The distribution of the sample mean approaches a normal distribution as $n$ grows, whatever the population shape, provided the variance is finite.
2. **What is the mean and SD of the sampling distribution of the mean?** Mean $\mu$ and SD $\sigma/\sqrt n$.
3. **Why is $n\ge30$ only a rule of thumb?** Strongly skewed or heavy-tailed populations need larger samples, as the Bernoulli(0.1) simulation shows.
4. **What happens to a CI if $n$ is quadrupled?** The margin of error is halved.
5. **Point vs interval estimate?** A point estimate gives one value; an interval estimate gives a range with a confidence level.

