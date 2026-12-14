# Probability Distributions

> Topic guide added from *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck), written in my own words. Chapter notes are in [docs/pdf_notes/practical_statistics_for_data_scientists/](docs/pdf_notes/practical_statistics_for_data_scientists/README.md). Code: [code/02_distributions.py](code/02_distributions.py).

## Quick reference

| Distribution | Type | PMF / PDF | Mean | Variance | Typical use |
|--------------|------|-----------|------|----------|-------------|
| Bernoulli($p$) | Discrete | $p^x(1-p)^{1-x}$ | $p$ | $p(1-p)$ | One yes/no trial |
| Binomial($n,p$) | Discrete | $\binom{n}{x}p^x(1-p)^{n-x}$ | $np$ | $np(1-p)$ | Successes in $n$ trials (clicks, conversions) |
| Poisson($\lambda$) | Discrete | $\dfrac{\lambda^x e^{-\lambda}}{x!}$ | $\lambda$ | $\lambda$ | Events per unit of time or space |
| Normal($\mu,\sigma^2$) | Continuous | $\dfrac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$ | $\mu$ | $\sigma^2$ | Errors, means of large samples |
| Student's $t_\nu$ | Continuous | heavier tails than the normal | $0$ ($\nu>1$) | $\frac{\nu}{\nu-2}$ ($\nu>2$) | Means and coefficients with estimated $\sigma$ |
| Chi-square $\chi^2_k$ | Continuous | sum of $k$ squared $N(0,1)$ variables | $k$ | $2k$ | Count tables, variance tests |
| $F_{d_1,d_2}$ | Continuous | ratio of two scaled $\chi^2$ variables | $\frac{d_2}{d_2-2}$ | — | ANOVA, comparing regression models |
| Exponential($\lambda$) | Continuous | $\lambda e^{-\lambda x}$ | $1/\lambda$ | $1/\lambda^2$ | Waiting time between Poisson events |
| Weibull($\beta,\eta$) | Continuous | $\frac{\beta}{\eta}\left(\frac{x}{\eta}\right)^{\beta-1}e^{-(x/\eta)^\beta}$ | — | — | Time to failure with a changing hazard |

## Choosing a distribution

```mermaid
flowchart TD
    A[What are you modelling?] --> B{Discrete or continuous?}
    B -->|discrete| C{Fixed number of trials?}
    C -->|yes| D[Binomial / Bernoulli]
    C -->|no, events per interval| E[Poisson]
    B -->|continuous| F{Quantity}
    F -->|time between events, constant rate| G[Exponential]
    F -->|time to failure, rate changes| H[Weibull]
    F -->|mean / error, large n| I[Normal]
    F -->|mean with small n, sigma unknown| J[Student's t]
    F -->|sum of squared deviations / counts| K[Chi-square]
    F -->|ratio of variances| L[F]
```

## Key ideas

- **Normal vs real data.** Raw data is rarely normal, but errors, averages and totals often are (by the CLT). Check with a **QQ-plot**: points on the diagonal mean approximately normal.
- **Long tails.** Financial returns and incomes have more extreme values than a normal predicts. Excess kurtosis greater than 0 is a warning sign.
- **t vs normal.** The t distribution has fatter tails. Its 97.5% quantile is 2.23 at 10 d.f. versus 1.96 for the normal, and it converges to the normal as d.f. grow.
- **Binomial → normal.** With $np$ and $n(1-p)$ both reasonably large, use $N(np,\,np(1-p))$, with a continuity correction of $\pm 0.5$.
- **Poisson ↔ exponential.** If the counts per hour are Poisson($\lambda$), the gaps between events are Exponential with mean $1/\lambda$.
- **Weibull shape $\beta$.** $\beta<1$ means the failure rate decreases (infant mortality), $\beta=1$ gives the exponential, and $\beta>1$ means wear-out.

## Worked examples

1. **Binomial.** The probability of a sale on a call is 0.1. Then $P(\text{exactly 2 sales in 5 calls}) = \binom{5}{2}(0.1)^2(0.9)^3 = 10 \times 0.01 \times 0.729 = 0.0729$.
2. **Poisson.** A help desk averages 2 calls per minute. Then $P(\text{no calls in a minute}) = e^{-2} \approx 0.135$.
3. **Exponential.** With 0.2 events per minute, the mean wait is $1/0.2 = 5$ minutes.
4. **z-score.** A score of 85 when $\mu=70, \sigma=10$ gives $z=1.5$, so it beats about 93.3% of scores.

## Python (scipy.stats)

```python
from scipy import stats
stats.binom.pmf(2, 5, 0.1)          # 0.0729
stats.poisson.pmf(0, 2)             # 0.1353
stats.norm.cdf(1.5)                 # 0.9332
stats.t.ppf(0.975, df=10)           # 2.228
stats.chi2.ppf(0.95, df=3)          # 7.815  (critical value)
stats.expon(scale=5).mean()         # 5.0
```
