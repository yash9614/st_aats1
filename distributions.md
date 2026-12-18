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


## Round 8: fuller treatment of each distribution (Nrish_Karik_SataDience/Stats)

> **Round 8 addition.** A second, closer pass over the distribution notes in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) (`3-Bernoulli`, `6-Normal Guassian`, `7-Standard Normal Distribution And Z score`, `8-Uniform`, `9-Log Normal`, `10-Power Law`, `11-Pareto`), re-read from page images. Everything below is rewritten in my own words and adds worked numbers, intuition, a comparison table, a decision flow and interview Q&A. Numbers are checked by [code/26_round8_distributions_inference.py](code/26_round8_distributions_inference.py).

### Bernoulli: intuition and a worked example

One trial with two outcomes, coded 1 (success) and 0 (failure). The notes use a new smartphone: 60% of users use it, so $p=0.6$ and $q=0.4$.

- $E[X]=0\cdot q+1\cdot p=0\cdot0.4+1\cdot0.6=0.6=p$.
- $\operatorname{Var}(X)=pq=0.6\times0.4=0.24$.
- Median and mode are both 1, because $p>0.5$.

Intuition: the mean of a 0/1 variable is just the proportion of 1s, and the variance is largest at $p=0.5$ (0.25) and shrinks to 0 when the outcome is certain.

### Normal and standard normal: standardization worked

The standard normal is the normal rescaled to mean 0 and SD 1 using the **z-score**:

$$
z=\frac{x-\mu}{\sigma}.
$$

**Worked example.** For $X=\{1,2,3,4,5\}$, the mean is $\mu=3$ and the population SD is $\sigma=\sqrt{2}\approx1.414$.

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $z=(x-3)/1.414$ | $-1.414$ | $-0.707$ | $0$ | $0.707$ | $1.414$ |

The handwritten note divides by 1 instead of 1.414 and writes $-2,-1,0,1,2$; the correct divisor gives the standardized values above. Standardizing keeps the shape and only changes the scale, which is why one z-table serves every normal distribution.

**Question from the notes:** if $\mu=4$ and $\sigma=1$, how many SDs away from the mean is 4.25? $z=(4.25-4)/1=0.25$, a quarter of an SD above. For 2.5, $z=-1.5$, and $P(X\le2.5)=\Phi(-1.5)\approx0.0668$.

**Empirical rule.** For exam scores with $\mu=70$ and $\sigma=8$: about 68% lie in $[62,78]$, about 95% in $[54,86]$, and about 99.7% in $[46,94]$.

### Uniform: candy-shop example completed

Daily candy sales are uniform on $[10,40]$, so the density is $1/30$.

| Quantity | Calculation | Result |
|---|---|---|
| $P(15\le X\le30)$ | $(30-15)/30$ | 0.5 |
| $P(X\ge20)$ | $(40-20)/30$ | 0.667 |
| Mean = median | $(10+40)/2$ | 25 |
| Variance | $(40-10)^2/12$ | 75 |

Intuition: every interval of the same length inside $[a,b]$ has the same probability, so the probability is just the length of the interval divided by $b-a$. A continuous uniform is the model behind random-number generators and behind the probability integral transform.

### Log-normal: formulas and numbers

If $Y=\ln X\sim N(\mu,\sigma^2)$, then $X$ is log-normal. Here $\mu$ and $\sigma$ describe the **log** of $X$, not $X$ itself.

$$
\operatorname{median}(X)=e^{\mu},\qquad E[X]=e^{\mu+\sigma^2/2},\qquad \operatorname{Var}(X)=(e^{\sigma^2}-1)\,e^{2\mu+\sigma^2}.
$$

| $\sigma$ (with $\mu=0$) | Median | Mean | Variance | Skewness |
|---|---|---|---|---|
| 0.25 | 1 | 1.032 | 0.069 | 0.78 |
| 0.5 | 1 | 1.133 | 0.365 | 1.75 |
| 1.0 | 1 | 1.649 | 4.671 | 6.18 |

The mean is always larger than the median, and the gap grows with $\sigma$. That is the right skew. Examples from the notes: world wealth, lengths of forum comments, chess-game lengths, dwell time on articles, employee salaries.

**Check with a log transform:** plot $\ln X$; if the points fall on a straight line in a normal QQ-plot, the data are log-normal.

### Power law and Pareto: formulas and the 80/20 rule

**Pareto Type I** survival function and density, for $x\ge x_m$:

$$
P(X>x)=\left(\frac{x_m}{x}\right)^{\alpha},\qquad f(x)=\frac{\alpha x_m^{\alpha}}{x^{\alpha+1}}.
$$

With $x_m=1$ and $\alpha=2$: $P(X>2)=0.25$, $P(X>4)=0.0625$, the median is $\sqrt2\approx1.414$, and the mean is $\alpha x_m/(\alpha-1)=2$. The mean lies above the median because of the long tail.

**Share held by the top fraction $p$** of a Pareto population (when $\alpha>1$):

$$
\text{share}=p^{\,1-1/\alpha}.
$$

| $\alpha$ | Share held by the top 20% |
|---|---|
| 1.161 | 0.80 |
| 2 | 0.447 |
| 3 | 0.342 |

So $\alpha\approx1.16$ gives the classic 80/20 rule. Larger $\alpha$ means a thinner tail and less concentration. The notes list the 80/20 pattern for IPL teams (20% of teams win about 80% of matches), wealth, oil from a nation's wells, word frequencies, defects fixed by 20% of causes in an IT setting, and sales from 20% of products in a slow-moving product line.

**Pareto vs log-normal:** both are right-skewed, but a log-normal tail decays faster than any power law. On a log-log plot of $P(X>x)$, a Pareto is a straight line, while a log-normal bends downward.

### Reading a QQ-plot

A QQ-plot compares sorted sample values with the quantiles expected from a reference distribution (usually the normal).

- Points on the straight line: the sample matches the reference.
- Both ends curving up (an S on its side): right skew or heavy right tail.
- Both ends curving away in opposite directions: heavy tails on both sides.
- An S that flattens at the ends: light tails.

For five standard-normal draws, the expected quantiles at plotting positions $(i-0.5)/n$ are $-1.282,-0.524,0,0.524,1.282$.

### Comparison of the right-skewed and flat distributions

| Distribution | Support | Shape | Key parameter | Mean exists? | Typical check |
|---|---|---|---|---|---|
| Uniform | $[a,b]$ | Flat | bounds $a,b$ | Yes, $(a+b)/2$ | Histogram is flat |
| Log-normal | $(0,\infty)$ | Right-skewed, moderate tail | $\mu,\sigma$ of $\ln X$ | Yes | $\ln X$ looks normal |
| Power law / Pareto | $[x_m,\infty)$ | Right-skewed, very heavy tail | exponent $\alpha$ | Only if $\alpha>1$; variance only if $\alpha>2$ | Straight line on a log-log survival plot |

```mermaid
flowchart TD
    A[Right-skewed positive data] --> B[Plot histogram and log-log survival curve]
    B --> C{Straight line on log-log survival plot?}
    C -->|yes| D[Power law / Pareto: estimate alpha, use median or tail share]
    C -->|no| E{Is ln of the data roughly normal?}
    E -->|yes| F[Log-normal: model ln X with normal methods]
    E -->|no| G[Try Box-Cox or Yeo-Johnson, then recheck with a QQ-plot]
```

### When to use, and common mistakes

- **Use** the Bernoulli for one yes/no outcome and the binomial for counts of successes in fixed trials.
- **Use** the uniform when every value in a bounded range is equally likely; don't use it for data with a peak.
- **Use** the log-normal for positive, multiplicative processes (growth, incomes, durations); **use** Pareto or power laws when a small share dominates the total.
- **Mistake:** reading $\mu$ and $\sigma$ of a log-normal as the mean and SD of $X$. They belong to $\ln X$.
- **Mistake:** using the mean to summarize a Pareto with $\alpha\le1$, where the mean is infinite.
- **Mistake:** calling any skewed data a power law without checking the log-log plot.
- **Mistake:** using a z-score with the sample SD as if it were a known population $\sigma$; when $\sigma$ is unknown, inference uses the t distribution.

### Interview-style Q&A

1. **What is the difference between a PMF and a PDF?** A PMF gives $P(X=x)$ for a discrete variable. A PDF gives density; probabilities are areas, and $P(X=a)=0$.
2. **Why standardize?** To compare values on different scales and to use one standard normal table for probabilities.
3. **What makes a distribution log-normal?** Its logarithm is normal. It is positive and right-skewed.
4. **What is the 80/20 rule in a Pareto distribution?** With $\alpha\approx1.16$, the top 20% of units hold about 80% of the total.
5. **How do you tell Pareto from log-normal?** Pareto gives a straight line on a log-log survival plot; log-normal bends, and $\ln X$ is normal for log-normal data.
6. **What does a QQ-plot show?** Whether sample quantiles line up with theoretical quantiles; curvature shows skew or heavy tails.


## Round 9: 14 practical distribution examples & goodness-of-fit suite

> **Round 9 addition.** For 14 real-world worked scenarios drawn from *Practical Statistics for Data Scientists* (Ch. 2) and [krishnaik06/The-Grand-Complete-Data-Science-Materials — Complete Statistics](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics) — covering Normal clinical relief times, Binomial vs Poisson vs Normal factory defects (+ Chi-square GOF), zero sales in 200 clicks, Geometric/Negative Binomial, Hypergeometric vs Binomial, Exponential memorylessness (+ the SciPy `expon(0.2)` pitfall), Gamma, Weibull, Rule of Three for zero failures, Log-Normal/Box-Cox/Yeo-Johnson transforms, Beta-Binomial updating, Student's t heavy tails, Chi-square variance CI & Iris ANOVA, and the large-$n$ normality trap — see [distributions_practical_examples.md](distributions_practical_examples.md) and [code/28_round9_practical_distributions.py](code/28_round9_practical_distributions.py).
