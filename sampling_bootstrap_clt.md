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
