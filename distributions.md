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


## Additions from the Krish Naik notes (round 2)

> Source: [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats): `4-Random variable`, `2-finalpdf,pmf,cdf`, `3-Bernoulli`, `4-Binomial`, `5-Poisson`, `8-Uniform`, `9-Log Normal`, `10-Power Law`, `11-Pareto`. Re-explained in my own words. Code: [code/13_distributions_transformations.py](code/13_distributions_transformations.py).

### Random variables, PMF, PDF and CDF

| | Discrete random variable | Continuous random variable |
|-|---------------------------|----------------------------|
| Example | Rolling a die, number of defective items | Height, weight, rainfall |
| Probability function | **PMF** $P(X=x)$, the bars sum to 1 | **PDF** $f(x)$, total area $\int f(x)\,dx=1$. $P(X=a)=0$ |
| CDF | $F(x)=P(X\le x)=\sum_{k\le x}P(X=k)$ (a step function) | $F(x)=\int_{-\infty}^{x}f(t)\,dt$ (smooth) |
| Link | — | $f(x)=F'(x)$: the PDF is the **slope** of the CDF |

Example: for a fair die, $P(X\le2)=P(1)+P(2)=2/6$.

### Bernoulli details

For $X\sim\text{Bernoulli}(p)$ with $q=1-p$: $P(X=k)=p^k q^{1-k}$ for $k\in\{0,1\}$, mean $p$ and variance $pq$.
- **Median:** 0 if $p<0.5$, 1 if $p>0.5$, and any value in $[0,1]$ if $p=0.5$.
- **Mode:** works the same way.

### Binomial worked example (quality control)

Each item is defective with $p=0.1$. In a sample of $n=10$:

$$
P(X=2)=\binom{10}{2}(0.1)^2(0.9)^8\approx0.194
$$

### Uniform distribution

| | Continuous $U(a,b)$ | Discrete $U\{a,\dots,b\}$ |
|-|----------------------|-------------------------------|
| PDF / PMF | $\frac{1}{b-a}$ on $[a,b]$ | $\frac1n$ with $n=b-a+1$ |
| Mean = median | $\frac{a+b}{2}$ | $\frac{a+b}{2}$ |
| Variance | $\frac{(b-a)^2}{12}$ | $\frac{n^2-1}{12}$ |
| Example | Candies sold per day are uniform between 10 and 40, so $P(15\le X\le30)=15/30=0.5$ | A fair die: mean 3.5, variance 2.917 |

### Log-normal, power law and Pareto

- **Log-normal:** $X$ is log-normal if $Y=\ln X$ is normal, or equivalently $X=e^{Y}$. It is right-skewed. Examples: income, time spent on an article, comment lengths.
- **Power law:** $p(x)\propto x^{-\alpha}$. A relative change in one quantity gives a proportional relative change in another. Examples: word frequencies, city sizes, popularity rankings (a "long tail").
- **Pareto (Type I):** a power-law distribution with $P(X>x)=(x_m/x)^{\alpha}$ for $x\ge x_m$. With $\alpha\approx1.16$, the **80/20 rule** appears: the top 20% hold about 80% of the total. In a finite simulation the share is usually somewhat lower, because the tail is so heavy.
- **Check:** a power law is a straight line on a **log-log** plot of the survival function, and its slope is $-\alpha$.

### Transforming non-Gaussian data

| Transform | Formula | Works for |
|-----------|---------|-----------|
| Log | $\ln x$ | Positive, right-skewed data (log-normal becomes normal) |
| Square root | $\sqrt x$ | Counts |
| Box-Cox | $\frac{x^\lambda-1}{\lambda}$ ($\lambda\ne0$), $\ln x$ ($\lambda=0$) | Positive data. $\lambda$ is chosen by maximum likelihood |
| Yeo-Johnson | Box-Cox extended to zero and negative values | Any real data |

Why transform? Many models and tests (linear regression residuals, z and t procedures, LDA) work better with roughly normal, symmetric inputs. Check the result with a **QQ-plot**.

### Worked Poisson and binomial examples (round 7)

> **Round 7 addition.** Completed examples in the style of the Stats notes (4-Binomial, 5-Poisson), in my own words. Numbers are checked by [code/25_stats_math_worked_examples.py](code/25_stats_math_worked_examples.py).

**Binomial coin tosses.** A fair coin is tossed $n=5$ times. The probability of exactly 3 heads:

$$
P(X=3)=\binom{5}{3}(0.5)^3(0.5)^2=10\times0.03125=0.3125 .
$$

**Poisson counts.** A bank averages $\lambda=3$ customers arriving per hour.

| Quantity | Calculation | Result |
|---|---|---|
| $P(X=5)$ | $e^{-3}3^5/5!$ | 0.1008 |
| $P(X\le3)$ | sum of $P(X=k)$ for $k=0$ to 3 | 0.6472 |
| $P(X\ge5)$ | $1-P(X\le4)$ | 0.1847 |

The mean and variance are both 3. If the interval doubles to two hours, the rate becomes $\lambda t=6$, so the mean count doubles too.
