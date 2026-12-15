# PSDS Deep Dives: Short Book Sections Worth Working Through

> **Round 3 addition.** These are sections of *Practical Statistics for Data Scientists* (Bruce, Bruce & Gedeck, 2nd ed.) that the chapter notes only mentioned in passing. Each is expanded here in my own words, with a simulation in [code/19_book_gap_simulations.py](../../../code/19_book_gap_simulations.py). Page numbers refer to the 2nd edition.

## Contents

1. [Vast search effect and target shuffling](#1-vast-search-effect-and-target-shuffling) (Ch. 2, p. 54–55)
2. [Regression to the mean](#2-regression-to-the-mean) (Ch. 2, p. 55)
3. [Weighted median](#3-weighted-median) (Ch. 1, p. 11)
4. [Estimating a failure rate; Weibull](#4-estimating-a-failure-rate-weibull) (Ch. 2, p. 84)
5. [Sampling designs and the size-vs-quality trade-off](#5-sampling-designs-and-the-size-vs-quality-trade-off) (Ch. 2, p. 48–52)
6. [Two-way ANOVA and interactions](#6-two-way-anova-and-interactions) (Ch. 3 ANOVA, Ch. 4 interactions)
7. [Chebyshev's inequality](#7-chebyshevs-inequality) (supplement to Ch. 1–2)

---

## 1. Vast search effect and target shuffling

**Idea.** The book's coin thought experiment:
- If someone *predicts* 10 heads in a row and then does it, that is impressive. The chance is $2^{-10}\approx1/1000$.
- If 20,000 people in a stadium each toss 10 coins, someone almost surely gets 10 heads: $1-(1-2^{-10})^{20000}\approx1$. Picking that person *after the fact* proves nothing.

Data mining has the same problem. Run enough models or features against the same data and something will look significant.

**Simulation (code/19, section 1).** Correlate 200 pure-noise features with a pure-noise target ($n=100$):
- 6 features come out "significant" at $\alpha=0.05$, close to the expected $200\times0.05=10$.
- The best $\lvert r\rvert$ is 0.27.

**Target shuffling** (John Elder's term) is a permutation test for the *whole search*:
1. Shuffle the target many times.
2. Redo the entire search each time.
3. Record the best score.

If your real best score isn't clearly above that null distribution, the discovery is noise. Here, 65% of the shuffles beat the "discovery".

**Defences:**
- hold-out sets (more than one if you search a lot)
- pre-registering hypotheses
- multiple-testing corrections (Bonferroni, FDR; see Ch. 3)
- target shuffling

## 2. Regression to the mean

When performance = skill + luck, the **top performers were probably also lucky**. On a repeat measurement the skill stays but the luck averages out, so their scores fall back towards the mean. This explains:
- the "rookie of the year, sophomore slump" pattern
- Galton's 1886 finding that children of very tall fathers tend to be shorter than their fathers

**Simulation.** Take skill and noise with equal variance, so the reliability is 0.5:
- The top 10% in season 1 averaged 2.49 SD above the mean.
- The same players averaged 1.15 SD in season 2, about half as much, as theory predicts.

If true score $T$ and noise $e$ are independent with $X = T + e$, then the expected season-2 score of a group selected on season 1 is roughly

$$E[X_2\mid X_1]\approx\mu+\rho\,(X_1-\mu),\qquad \rho=\frac{\sigma_T^2}{\sigma_T^2+\sigma_e^2}$$

**Why it matters:**
- A "treatment" given to the worst performers will look effective even if it does nothing.
- You need a **randomized control group**.
- Regression to the mean is a phenomenon, not the modelling method called linear regression.

## 3. Weighted median

Sort the values, attach weights, and take the value where the **cumulative weight first reaches half** of the total. Like the median it is robust. It is the right "typical value" when rows represent groups of different sizes, such as states with different populations.

Illustrative numbers in code/19:

| | Value |
|---|---|
| Median | 5.15 |
| Weighted median | **4.4** (the most populous state dominates) |
| Mean | 4.57 |
| Weighted mean | 4.79 |

In Python, use `wquantiles.median(values, weights=w)` (as the book does), or the cumulative-sum recipe in the script.

## 4. Estimating a failure rate; Weibull

Rare events (for example engine failures) give little data to estimate the Poisson rate $\lambda$.

**Some failures observed.** With $k$ failures in exposure $T$:
- point estimate: $\hat\lambda=k/T$
- exact (Garwood) CI:

$$\left[\frac{\chi^2_{0.025}(2k)}{2T},\ \frac{\chi^2_{0.975}(2k+2)}{2T}\right]$$

Example: 3 failures in 1,200 h gives 2.5 per 1,000 h with 95% CI (0.52, 7.31). Mean time between failures is 400 h. $P(\text{no failure in the next 100 h})=e^{-100\lambda}=0.78$.

**No failures yet.** You can still rule out high rates. This is the book's point: after 20 failure-free hours, a rate of 1 per hour is implausible. The **rule of three** gives a 95% upper bound $\lambda_U\approx3/T$.

**Some data, rate uncertain.** Try several candidate rates and compare each with the observed counts using a chi-square goodness-of-fit test.

**Rate changes over time.** Use the **Weibull** distribution, with shape $\beta$ and scale (characteristic life) $\eta$:
- $\beta>1$: the failure risk rises with age (wear-out)
- $\beta<1$: the failure risk falls (infant mortality)
- $\beta=1$: reduces to the exponential distribution

In Python: `scipy.stats.weibull_min.fit(data, floc=0)`.

## 5. Sampling designs and the size-vs-quality trade-off

The book's key lesson is the **1936 Literary Digest poll**:
- About 10 million responses came from lists of car and phone owners, who were wealthier. It predicted the wrong winner.
- Gallup's much smaller, more carefully drawn samples got it right.

**Quality beats quantity when the bias is systematic.** More biased data just gives you a more precise wrong answer.

The book describes simple random sampling, stratified sampling and the bias vocabulary. The comparison of SRS, stratified, cluster and systematic designs, with simulated standard errors, is in [data_types_sampling_missing_data.md, section 4](../../../data_types_sampling_missing_data.md#4-sampling-techniques). In short:
- stratification reduces the SE (1.84 → 0.69)
- clustering inflates it (→ 16.8)

## 6. Two-way ANOVA and interactions

Ch. 3 covers one-way ANOVA and mentions two-way ANOVA. Ch. 4 explains **interactions** in regression. A two-way (factorial) ANOVA combines the two:

$$y_{ijk}=\mu+\alpha_i+\beta_j+(\alpha\beta)_{ij}+\varepsilon_{ijk}$$

Simulated design × device experiment (code/19, `time ~ C(design) * C(device)`):

| Mean time | desktop | mobile |
|---|---|---|
| Design A | 60.2 | 55.2 |
| Design B | 69.6 | 74.1 |

- The design main effect and the interaction are both significant ($p<0.001$).
- The device main effect is not ($p=0.85$). Mobile is worse with A and better with B, so the two cancel out on average.

**Lesson.** When an interaction is significant, interpret the **simple effects** (design within each device) rather than the main effects alone.

A **repeated-measures** ANOVA (the same subjects under every condition) removes between-subject variance. Use `statsmodels.stats.anova.AnovaRM` or a mixed model.

## 7. Chebyshev's inequality

The book doesn't cover this; it complements the empirical rule. For **any** distribution with finite variance and any $k>1$:

$$P(\lvert X-\mu\rvert\ge k\sigma)\le\frac{1}{k^2}$$

So at least 75% of values lie within 2 SD and at least 88.9% within 3 SD, whatever the shape. The normal-only empirical rule gives 95% and 99.7%. Chebyshev explains why "beyond 3 SD" is a *weak* outlier signal for skewed data. Up to 11% of values can lie there.
