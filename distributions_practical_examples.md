# Practical Examples on Probability Distributions (Round 9)

> **Sources:** *Practical Statistics for Data Scientists* (2nd ed., Chapter 2 — Data and Sampling Distributions) and [krishnaik06/The-Grand-Complete-Data-Science-Materials — Complete Statistics](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics) (*Final Stats Intrerview Q&A.pdf*, *Hypothesis_Testing.ipynb*, *Stats_Practicals.ipynb*, and *stats1–5.pdf*). Every scenario is rewritten in my own words with complete worked numbers, parameter intuition, SciPy patterns, and common traps. All numbers are verified by [code/28_round9_practical_distributions.py](code/28_round9_practical_distributions.py).
>
> **Companion guides:** [distributions.md](distributions.md) (quick reference & Round 7–8 notes), [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md), [interview_qa_distributions_and_applied_round9.md](interview_qa_distributions_and_applied_round9.md).

## Contents

1. [Normal & Z-Scores: Clinical Trial Drug Relief Times](#1-normal--z-scores-clinical-trial-drug-relief-times)
2. [Binomial vs Poisson vs Normal: Light Bulb Factory Quality Control](#2-binomial-vs-poisson-vs-normal-light-bulb-factory-quality-control)
3. [Binomial: Zero Sales in 200 Clicks (PSDS Ch. 2)](#3-binomial-zero-sales-in-200-clicks-psds-ch-2)
4. [Geometric & Negative Binomial: Cold-Calling & Overdispersed Counts](#4-geometric--negative-binomial-cold-calling--overdispersed-counts)
5. [Hypergeometric vs Binomial: Small-Lot QA Inspection](#5-hypergeometric-vs-binomial-small-lot-qa-inspection)
6. [Exponential & Memorylessness: Support Call Wait Times (PSDS Ch. 2)](#6-exponential--memorylessness-support-call-wait-times-psds-ch-2)
7. [Gamma: Waiting Time Until the k-th Event](#7-gamma-waiting-time-until-the-k-th-event)
8. [Weibull: Changing Failure Rates & Reliability (PSDS Ch. 2)](#8-weibull-changing-failure-rates--reliability-psds-ch-2)
9. [Zero Observed Failures: Rule of Three & Exact Upper Bounds (PSDS Ch. 2)](#9-zero-observed-failures-rule-of-three--exact-upper-bounds-psds-ch-2)
10. [Log-Normal & Transformations: E-Commerce Page Load Times](#10-log-normal--transformations-e-commerce-page-load-times)
11. [Beta: Bayesian Conversion-Rate Updating](#11-beta-bayesian-conversion-rate-updating)
12. [Student's t vs Normal: Small Samples & Heavy Tails (PSDS Ch. 2)](#12-students-t-vs-normal-small-samples--heavy-tails-psds-ch-2)
13. [Chi-Square & F: Variance Confidence Interval & Iris One-Way ANOVA](#13-chi-square--f-variance-confidence-interval--iris-one-way-anova)
14. [Normality & Goodness-of-Fit Testing Suite (and the Large-n Trap)](#14-normality--goodness-of-fit-testing-suite-and-the-large-n-trap)

---

## 1. Normal & Z-Scores: Clinical Trial Drug Relief Times

*Completes the pharmaceutical relief-time use case from Complete Statistics with full numbers and normality checks.*

A clinical trial measures time to symptom relief (hours) modeled as $T \sim N(\mu=3.40,\, \sigma=0.60)$.

- **Share of patients relieved within 3 hours:**
  $$
  z = \frac{3.00 - 3.40}{0.60} = -0.6667 \implies P(T \le 3.00) = \Phi(-0.6667) \approx 0.2525 \ (25.25\%).
  $$
- **90th percentile relief time** (time by which 90% of patients feel relief):
  $$
  t_{0.90} = \mu + z_{0.90}\sigma = 3.40 + 1.2816 \times 0.60 \approx 4.17\text{ hours}.
  $$
- **Empirical rule bands:** ~68% in $[2.80, 4.00]\text{ h}$, ~95% in $[2.20, 4.60]\text{ h}$, ~99.7% in $[1.60, 5.20]\text{ h}$.

On a reproducible trial sample of $n=30$ patients (seed 42; $\bar x = 3.410$, $s = 0.466$):

| Normality Check | Statistic | p-value | Verdict |
|---|---|---|---|
| Shapiro-Wilk | $W = 0.9651$ | $0.4161$ | Consistent with normal |
| D'Agostino-Pearson | $K^2$ | $0.3757$ | Consistent with normal |
| Anderson-Darling | $A^2 = 0.3221$ | $0.1500$ | Consistent with normal |
| Q-Q plot correlation | $R^2 = 0.9683$ | — | Points align with diagonal |

> **Trap:** Never run a one-sample Kolmogorov-Smirnov test with sample-estimated $(\bar x, s)$ plugged into `scipy.stats.kstest` and trust its nominal p-value—estimating parameters from the same sample makes the KS p-value overly optimistic (use Shapiro-Wilk, Anderson-Darling, or Lilliefors instead).

---

## 2. Binomial vs Poisson vs Normal: Light Bulb Factory Quality Control

*Completes the factory defective-bulb use case from Complete Statistics.*

A factory produces $n=200$ bulbs per daily batch with defect rate $p=0.02$ (expected defects $\lambda = np = 4$). Quality control flags a batch whenever **more than 5%** of bulbs are defective ($X > 10$).

| Model | Formula / Setup | $P(X > 10)$ | Notes |
|---|---|---|---|
| **Exact Binomial** | $\text{Binom}(200, 0.02)$ | $0.002531$ | Exact answer for fixed $n$ and independent trials |
| **Poisson approx.** | $\text{Poisson}(\lambda=4)$ | $0.002840$ | Close because $n$ is large and $p$ is small |
| **Normal approx. (cc)** | $N(4,\, 3.92)$ at $10.5$ | $0.000514$ | **Poor in the tail** because $np=4 < 10$ (skewed) |

**Testing whether daily defect counts fit a Poisson($\lambda=4$) model:** Over 100 days, suppose the observed frequencies for defect counts $\{0\text{–}1,\, 2,\, 3,\, 4,\, 5,\, 6,\, \ge 7\}$ are $[10, 14, 19, 20, 15, 11, 11]$. Expected counts under $\text{Poisson}(4)$ are $[9.16, 14.65, 19.54, 19.54, 15.63, 10.42, 11.07]$ (all $\ge 5$).

$$
\chi^2 = \sum \frac{(O_i - E_i)^2}{E_i} = 0.1903,\qquad df = 6,\qquad p = 0.9999.
$$

There is no evidence against a Poisson(4) defect process. If $\lambda$ had been estimated from the 100-day sample instead of fixed at 4, subtract 1 degree of freedom ($df = k - 1 - 1 = 5$).

---

## 3. Binomial: Zero Sales in 200 Clicks (PSDS Ch. 2)

If each ad click converts independently with $p=0.02$:

- **Probability of 0 sales in 200 clicks:**
  $$
  P(X=0) = (1 - 0.02)^{200} = 0.98^{200} \approx 0.0176 \ (1.76\%).
  $$
- **Minimum clicks needed for a 95% chance of at least 1 sale:**
  $$
  1 - 0.98^n \ge 0.95 \implies n \ge \frac{\ln(0.05)}{\ln(0.98)} \approx 148.28 \implies n = 149\text{ clicks}.
  $$

Check: $1 - 0.98^{149} = 0.9507$.

---

## 4. Geometric & Negative Binomial: Cold-Calling & Overdispersed Counts

A sales rep closes a deal on each independent call with probability $p=0.15$.

- **Geometric (trials until the 1st sale):**
  - Expected calls: $E[X] = 1/p = 6.67$.
  - Chance of closing within 5 calls: $P(X \le 5) = 1 - (1-0.15)^5 \approx 0.5563$.
  - **Memoryless property:** After 3 unsuccessful calls, the probability of needing more than 5 additional calls is identical to starting fresh:
    $$
    P(X > 8 \mid X > 3) = \frac{0.85^8}{0.85^3} = 0.85^5 = P(X > 5) \approx 0.4437.
    $$
- **Negative Binomial (trials until the $r=3$-rd sale):**
  - Expected calls: $r/p = 3/0.15 = 20.0$.
  - Variance: $r(1-p)/p^2 = 3(0.85)/0.0225 \approx 113.33$.
  - Chance of reaching 3 sales in $\le 15$ calls: $P(\text{failures} \le 12) \approx 0.3958$ (`stats.nbinom.cdf(12, 3, 0.15)`).

> **Practical modeling insight:** In real-world count data (support tickets, insurance claims, clicks per user), variance often exceeds the mean (**overdispersion**). Poisson forces $\text{Var}(X) = E[X]$, so switching to a **Negative Binomial** model handles the extra variance cleanly.

---

## 5. Hypergeometric vs Binomial: Small-Lot QA Inspection

A small batch contains $N=25$ circuit boards, of which $K=5$ are defective ($20\%$). An inspector tests $n=10$ boards **without replacement**. Because the sampling fraction is $n/N = 40\%$, treating draws as independent (Binomial) distorts both tail probabilities and variance:

| Quantity | Hypergeometric (exact) | Binomial (approx.) | Why they differ |
|---|---|---|---|
| $P(X = 0)$ (miss all defects) | $0.0565$ | $0.1074$ | Binomial nearly **doubles** the risk of missing all defects |
| $P(X \ge 3)$ | $0.3012$ | $0.3222$ | Sampling without replacement narrows the spread |
| Mean $E[X]$ | $2.0$ | $2.0$ | Same expected count $n(K/N)$ |
| Variance $\operatorname{Var}(X)$ | $1.0$ | $1.6$ | Finite-population factor $(N-n)/(N-1) = 15/24 = 0.625$ |

**Rule of thumb:** Use Hypergeometric whenever sampling without replacement takes more than ~5–10% of a finite population.

---

## 6. Exponential & Memorylessness: Support Call Wait Times (PSDS Ch. 2)

If customer service calls arrive as a Poisson process at rate $\lambda = 0.2$ calls/minute, the waiting time $T$ between consecutive calls is $\text{Exponential}(\text{rate}=0.2)$, with mean $1/\lambda = 5$ minutes.

- **Wait longer than 10 minutes:** $P(T > 10) = e^{-0.2 \times 10} = e^{-2} \approx 0.1353$.
- **Median wait time:** $t_{0.5} = \frac{\ln 2}{\lambda} = 5\ln 2 \approx 3.466$ minutes (always smaller than the mean because of right skew).
- **Memoryless property:** $P(T > 15 \mid T > 5) = e^{-0.2(15-5)} = e^{-2} = P(T > 10) \approx 0.1353$.

> **Famous SciPy Pitfall (from PSDS Ch. 2):** Calling `scipy.stats.expon(0.2)` passes `0.2` as **`loc`** (a +0.2 shift with default `scale=1`, giving mean `1.2`), **NOT** as the rate $\lambda$! Always pass `scale=1/lam`, e.g., `stats.expon(scale=1/0.2)`.

---

## 7. Gamma: Waiting Time Until the k-th Event

The Exponential models the wait for 1 event; the **Gamma** models the total wait for $k$ independent Poisson events: $T_k \sim \text{Gamma}(\text{shape}=k,\, \text{scale}=\theta = 1/\lambda)$.

With call rate $\lambda=0.2$/min ($\theta=5$ min), the wait until the **5th call** has:

- Mean: $k\theta = 5 \times 5 = 25$ minutes.
- Standard deviation: $\sqrt{k}\,\theta = 5\sqrt{5} \approx 11.18$ minutes.
- Probability all 5 calls arrive within 15 minutes: $P(T_5 \le 15) \approx 0.1847$ (`stats.gamma.cdf(15, a=5, scale=5)`).

---

## 8. Weibull: Changing Failure Rates & Reliability (PSDS Ch. 2)

When the failure rate changes over a component's life, replace the Exponential with **Weibull($\beta, \eta$)**, where $\beta$ is the shape and $\eta$ is the characteristic life (scale):

$$
S(t) = P(T > t) = \exp\!\left(-\left(\frac{t}{\eta}\right)^{\beta}\right),\qquad \text{median} = \eta(\ln 2)^{1/\beta}.
$$

Using the PSDS Ch. 2 parameters ($\beta = 1.5$, $\eta = 5000$ hours — wear-out):

- Survival at $t = 2000$ h: $S(2000) \approx 0.7765$.
- Survival at $t = 5000$ h: $S(5000) = e^{-1} \approx 0.3679$ (always $36.8\%$ at $t=\eta$, regardless of $\beta$!).
- Median lifetime: $5000(\ln 2)^{1/1.5} \approx 3916.1$ h; mean lifetime: $5000\,\Gamma(1 + 1/1.5) \approx 4513.7$ h.

Comparing shapes at fixed $\eta = 5000$ h:

| Shape $\beta$ | Hazard regime | $S(1000\text{ h})$ | $S(5000\text{ h})$ | Median lifetime |
|---|---|---|---|---|
| $0.7$ | Infant mortality (decreasing hazard) | $0.7232$ | $0.3679$ | $2962.0$ h |
| $1.0$ | Constant hazard (Exponential) | $0.8187$ | $0.3679$ | $3465.7$ h |
| $2.5$ | Wear-out (increasing hazard) | $0.9823$ | $0.3679$ | $4318.2$ h |

---

## 9. Zero Observed Failures: Rule of Three & Exact Upper Bounds (PSDS Ch. 2)

If a new microservice runs for $n=300$ server-days with **0 failures**, the sample failure rate $\hat p = 0$ is not proof that the true failure rate is zero. To get a 95% one-sided upper confidence bound on $p$:

- **Exact binomial upper bound:** $1 - 0.05^{1/300} \approx 0.00994$ ($0.994\%$).
- **Rule of Three shortcut:** $3/n = 3/300 = 0.01000$ ($1.00\%$).
- **Exact Poisson rate upper bound:** $\chi^2_{0.95,\,2} / (2n) = 5.9915 / 600 \approx 0.00999$ ($0.999\%$).

All three agree to ~1% per server-day. Notice how the Rule of Three works cleanly whenever $n \ge 30$ and $0$ events occur.

---

## 10. Log-Normal & Transformations: E-Commerce Page Load Times

*Completes the e-commerce page-load use case from Complete Statistics and clarifies the PDF vs PMF distinction.*

- **Clarifying PDF vs PMF:** Page load time is a **continuous** random variable, so its distribution is described by a **PDF** (estimated via histogram or KDE), not a PMF. Computing frequencies of rounded values like `2.7 s` gives an *empirical* discrete distribution of rounded timestamps, not a true PMF of continuous latency.
- **Transforming skewed load times:** On $n=80$ right-skewed latency measurements drawn from $\text{LogNormal}(\mu=1.0, \sigma=0.55)$ (seed 123):

| Representation | Skewness | Shapiro-Wilk p-value | Q-Q Plot $R^2$ |
|---|---|---|---|
| Raw latency $x$ | $1.197$ | $1.01 \times 10^{-5}$ | $0.8958$ |
| Natural log $\ln(x)$ | $0.000$ | $0.3829$ | $0.9840$ |
| Box-Cox ($\hat\lambda = 0.000$) | $0.000$ | $0.3829$ | $0.9840$ |
| Yeo-Johnson ($\hat\lambda = -0.375$) | $0.020$ | $0.3472$ | $0.9844$ |

Box-Cox automatically recovers $\hat\lambda \approx 0$, which is the natural log! Use **Yeo-Johnson** instead of Box-Cox whenever the column contains zeros or negative values.

---

## 11. Beta: Bayesian Conversion-Rate Updating

Model an unknown checkout conversion rate $p \in (0,1)$ with a conjugate **Beta($\alpha, \beta$)** prior:

- **Prior:** $\text{Beta}(2, 18)$ — encodes a prior mean of $2/(2+18) = 10\%$ with the strength of 20 pseudo-visits.
- **Observed data:** $14$ conversions out of $100$ visits ($86$ non-conversions).
- **Posterior:** $\text{Beta}(2+14,\, 18+86) = \text{Beta}(16, 104)$:
  - Posterior mean: $16/120 \approx 13.33\%$ (pulled smoothly between the 10% prior and the 14% sample rate).
  - 95% credible interval: $(0.0788,\, 0.1994)$ (`stats.beta.ppf([0.025, 0.975], 16, 104)`).

Unlike a frequentist CI, this interval has the direct probability interpretation: given the prior and data, there is a 95% probability that $p$ lies between $7.9\%$ and $19.9\%$.

---

## 12. Student's t vs Normal: Small Samples & Heavy Tails (PSDS Ch. 2)

When $\sigma$ is estimated from a small sample (or when modeling heavy-tailed financial returns), Student's $t$ has noticeably wider intervals and much heavier tails than the Normal:

| Degrees of freedom ($df$) | $t_{0.975,\,df}$ | CI width ratio vs Normal | $P(\lvert T \rvert > 3)$ |
|---|---|---|---|
| $4$ | $2.776$ | $1.417\times$ | $0.0399$ (**14.8×** Normal!) |
| $10$ | $2.228$ | $1.137\times$ | $0.0133$ |
| $30$ | $2.042$ | $1.042\times$ | $0.0054$ |
| $100$ | $1.984$ | $1.012\times$ | $0.0034$ |
| Normal ($\infty$) | $1.960$ | $1.000\times$ | $0.0027$ |

A 3-sigma event is almost 15 times more likely under $t_4$ than under a Normal distribution—this is why PSDS Ch. 2 emphasizes long-tailed distributions for stock returns.

---

## 13. Chi-Square & F: Variance Confidence Interval & Iris One-Way ANOVA

- **Chi-Square CI for population variance $\sigma^2$:** For $n=20$ normal observations ($df=19$) with sample variance $s^2 = 16$:
  $$
  \left(\frac{(n-1)s^2}{\chi^2_{0.975,\,19}},\; \frac{(n-1)s^2}{\chi^2_{0.025,\,19}}\right) = \left(\frac{304}{32.852},\; \frac{304}{8.907}\right) = (9.25,\ 34.13).
  $$
  Taking square roots gives a 95% CI for $\sigma$ of $(3.04,\, 5.84)$. Notice the interval is **asymmetric** because $\chi^2$ is right-skewed.
- **$F$-distribution in One-Way ANOVA (Iris `petal_width` from *Hypothesis_Testing.ipynb*):** Comparing `petal_width` across the 3 Iris species ($n=50$ each):
  - Group means (SDs): setosa $0.246\ (0.105)$, versicolor $1.326\ (0.198)$, virginica $2.026\ (0.275)$.
  - One-way ANOVA: $F = 960.01$, $p = 4.17 \times 10^{-85}$ → reject $H_0$ (species means are not equal).
  - Non-parametric check (Kruskal-Wallis, since variances differ across species): $H = 131.19$, $p = 3.26 \times 10^{-29}$ — confirms the same conclusion robustly.

---

## 14. Normality & Goodness-of-Fit Testing Suite (and the Large-n Trap)

```mermaid
flowchart TD
    A[Need to check distribution fit] --> B[Plot histogram / KDE and Q-Q plot first]
    B --> C{Discrete counts or continuous?}
    C -->|Discrete counts| D[Compare empirical PMF vs model PMF; Chi-square GOF if E >= 5]
    C -->|Continuous| E{Sample size n?}
    E -->|n <= 5000| F[Shapiro-Wilk + Anderson-Darling + Q-Q R2]
    E -->|n > 5000| G[Rely on Q-Q plot, skewness and kurtosis; formal tests over-reject]
    F --> H{Severely skewed?}
    H -->|Yes| I[Try log, Box-Cox for x > 0, or Yeo-Johnson for any x]
    H -->|No| J[Proceed with parametric model or bootstrap check]
```

**The Large-$n$ Normality Trap:** Draw $n=5000$ values from $t_{20}$ (nearly normal: skewness $0.022$, excess kurtosis $0.269$, Q-Q $R^2 = 0.9989$). Shapiro-Wilk still rejects normality with $p = 0.0020$! With large $n$, formal normality tests have so much power that they reject harmless, tiny deviations from perfection. Always combine visual diagnostics (Q-Q plot) with practical impact (CLT protects sample means and OLS slopes at large $n$).

---

[README](README.md) · [ROADMAP](ROADMAP.md) · [distributions.md](distributions.md) · [Round 9 Interview Q&A](interview_qa_distributions_and_applied_round9.md) · [code/28](code/28_round9_practical_distributions.py)
