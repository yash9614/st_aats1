# Hypothesis Testing — Worked Examples (z, t, estimates, errors)

> **Sources:** the Krish Naik lecture notes in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) (`1.0-Hypothesis Testing And Mechanism`, `2.0-P value`, `3-Z test`, `4.0-student t distribution`, `6.0-ztestvsttest`, `7.0-type1 and type 2 error`, `13-Estimates`), re-explained in my own words with my own numbers, plus cross-links to *Practical Statistics for Data Scientists* (2nd ed.). Part of the [ROADMAP](ROADMAP.md). Code: [code/12_z_t_tests_worked_examples.py](code/12_z_t_tests_worked_examples.py). Related: [inferential_statistics.md](inferential_statistics.md), [codebasics_ztest_hypothesis_testing.md](codebasics_ztest_hypothesis_testing.md).

## Estimates

- **Point estimate:** a single number that estimates a population parameter. For example, the sample mean $\bar x = 59$ estimates $\mu$.
- **Interval estimate (confidence interval):** a range, such as 55–65, at a stated confidence level:

$$
\text{point estimate} \pm \text{margin of error},\qquad
\bar x \pm z_{\alpha/2}\frac{\sigma}{\sqrt n}\ \text{or}\ \bar x \pm t_{\alpha/2,\,n-1}\frac{s}{\sqrt n}
$$

## The testing mechanism

1. State $H_0$ (the default, like "not guilty" in court) and $H_1$.
2. Choose $\alpha$, often 0.05, and decide on one or two tails.
3. Compute the test statistic, such as $z = \dfrac{\bar x - \mu_0}{\sigma/\sqrt n}$.
4. Compare it with the critical value, or compare the p-value with $\alpha$.
5. Conclude: **reject $H_0$** or **fail to reject $H_0$**. Never say "accept $H_0$ as true".

## z-test or t-test?

```mermaid
flowchart TD
    A[Comparing a mean] --> B{Population sigma known?}
    B -->|yes| C{n >= 30?}
    C -->|yes| Z[z-test]
    C -->|no| T1[t-test; z OK only if data is normal]
    B -->|no| T[t-test with s, df = n-1]
    T --> P{Paired measurements?}
    P -->|yes| PT[Paired t-test]
    P -->|no, two groups| W[Welch two-sample t-test]
```

The t distribution uses $s$ in place of $\sigma$ and has heavier tails, with $df = n-1$. Its critical value approaches the z value as $n$ grows: 2.571 at df = 5, 2.042 at df = 30, 1.984 at df = 100, against 1.96 for z.

## Worked example 1 — two-tailed z-test (heights)

A city's average height is claimed to be 168 cm. A sample of $n = 36$ has $\bar x = 169.5$, with $\sigma = 3.9$ known. Test at $\alpha = 0.05$.

$$
H_0:\mu=168,\quad H_1:\mu\ne168,\qquad z=\frac{169.5-168}{3.9/\sqrt{36}}=\frac{1.5}{0.65}=2.31
$$

The critical values are $\pm1.96$, and $2.31 > 1.96$. The p-value is $2(1-\Phi(2.31)) \approx 0.021 < 0.05$. **Reject $H_0$**: the average height differs from 168 cm.

## Worked example 2 — one-tailed z-test (bulb life)

A manufacturer claims its bulbs last 5 years. A sample of 40 bulbs averages 4.8 years, with $\sigma = 0.5$. Is the true mean lower? Use $\alpha = 0.02$.

$$
H_0:\mu\ge5,\quad H_1:\mu<5,\qquad z=\frac{4.8-5}{0.5/\sqrt{40}}=-2.53
$$

The critical value is $z_{0.02} = -2.05$. The p-value is $\Phi(-2.53) \approx 0.0057 < 0.02$. **Reject $H_0$**: the bulbs last less than claimed.

## Worked example 3 — one-sample t-test (σ unknown)

Twelve delivery times (in minutes) have $\bar x = 32.17$ and $s \approx 2.44$. Is the mean different from 30?

$$
t=\frac{32.17-30}{2.44/\sqrt{12}}\approx3.07,\quad df=11,\quad t_{crit}=\pm2.201\ \Rightarrow\ p\approx0.011
$$

**Reject $H_0$.** The 95% CI is (30.6, 33.7), which excludes 30, so it agrees with the test.

## Worked example 4 — paired vs unpaired

Eight employees' scores before and after training improved by 1–6 points each.
- A **paired t-test** gives $p \approx 0.0005$.
- **Welch's test**, which wrongly treats the groups as independent, gives $p \approx 0.16$.

Pairing removes the between-person variation, so always use a paired test for before/after data on the same units.

## Type I and Type II errors

| Decision \ Reality | $H_0$ true | $H_0$ false |
|--------------------|-------------|--------------|
| **Reject $H_0$** | **Type I error** (false positive), probability $\alpha$ | Correct (power $=1-\beta$) |
| **Fail to reject $H_0$** | Correct | **Type II error** (false negative), probability $\beta$ |

Court analogy: a Type I error convicts an innocent person, and a Type II error lets a guilty person go free. Lowering $\alpha$ reduces Type I errors but raises $\beta$, unless you increase $n$.

## The p-value in one picture

```mermaid
flowchart LR
    H0[Assume H0 true] --> N[Null distribution of the statistic]
    O[Observed statistic] --> T[Tail area beyond observed = p-value]
    N --> T
    T --> D{p < alpha?}
    D -->|yes| R[Reject H0: result is surprising under H0]
    D -->|no| F[Fail to reject H0: data consistent with H0]
```

---

[ROADMAP](ROADMAP.md) · [Must-know](MUST_KNOW_CONCEPTS.md) · [PSDS Ch 3](docs/pdf_notes/practical_statistics_for_data_scientists/ch03_experiments_and_significance_testing.md) · [ANOVA, chi-square and non-parametric tests](anova_chi_square_nonparametric.md)


## Round 8: p-value with a coin, Type II error numbers, and a test decision table

> **Round 8 addition.** From a closer reading of `2.0-P value`, `6.0-ztestvsttest`, `4.0-sstudent t distribution` and `7.0-type1 and type 2 error` in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats), rewritten in my own words. Numbers are checked by [code/26_round8_distributions_inference.py](code/26_round8_distributions_inference.py).

### The coin experiment from the p-value notes, with numbers

Toss a coin 100 times. $H_0$: the coin is fair, $p=0.5$. $H_1$: it is not fair. Under $H_0$ the number of heads is $\text{Binomial}(100,0.5)$, centred at 50. The notes mark rejection areas in both tails, with $\alpha=0.05$ split as 0.025 per tail.

Suppose 80 heads appear. The two-sided p-value is

$$
p=2\,P(X\ge80 \mid H_0)\approx 1.1\times10^{-9},
$$

far below 0.05, so reject fairness.

Because the count is discrete, the rejection cut-offs are found by exact binomial probabilities. For $n=20$ tosses, rejecting when heads are 15 or more, or 5 or fewer, gives a two-sided probability of about 0.041, the largest cut-off that keeps the error rate at or below 0.05. For $n=30$, the cut-offs are 21 or more, or 9 or fewer, with probability about 0.043.

A **p-value** is the probability, assuming $H_0$ is true, of a result at least as extreme as the one observed. It is not the probability that $H_0$ is true.

### Type I and Type II errors: definitions and a numeric example

The notes list four outcomes:

| Decision | $H_0$ actually true | $H_0$ actually false |
|---|---|---|
| Reject $H_0$ | Type I error | Correct |
| Do not reject $H_0$ | Correct | Type II error |

**Numeric example.** Test $H_0:\mu=100$ against $H_1:\mu>100$ with $\sigma=10$ and $\alpha=0.05$. The true mean is 104. Reject when $\bar x>100+1.645\,\sigma/\sqrt n$.

| $n$ | Rejection threshold | $\beta$ (Type II error) | Power $1-\beta$ |
|---|---|---|---|
| 25 | 103.29 | 0.361 | 0.639 |
| 64 | 102.06 | 0.060 | 0.940 |
| 100 | 101.64 | 0.009 | 0.991 |

Larger samples shrink the SE, so the threshold moves toward 100 and a true mean of 104 is more likely to be detected. To reduce both errors at once, increase $n$.

### Degrees of freedom, intuitively

With $n=3$ observations and a known mean, the deviations must sum to zero, so once two deviations are chosen the third is fixed. That leaves $df=n-1=2$ free pieces of information. This is why the sample variance divides by $n-1$ and the one-sample t has $n-1$ degrees of freedom.

### Decision table: z vs t vs chi-square vs ANOVA

| Question | Data | Test | Statistic idea | Main assumption |
|---|---|---|---|---|
| Is one mean equal to a value, $\sigma$ known? | 1 numeric sample | One-sample z | $(\bar x-\mu_0)/(\sigma/\sqrt n)$ | Normal data or large $n$ |
| Is one mean equal to a value, $\sigma$ unknown? | 1 numeric sample | One-sample t | $(\bar x-\mu_0)/(s/\sqrt n)$, $df=n-1$ | Roughly normal or large $n$ |
| Do two independent groups differ in mean? | 2 numeric samples | Two-sample t (Welch) | Difference of means over SE | Independence; robust to unequal variances with Welch |
| Do paired measurements differ? | Paired numeric | Paired t | Mean difference over its SE | Differences roughly normal |
| Do 3 or more groups differ in mean? | Numeric, one factor | One-way ANOVA | Between-group variance / within-group variance ($F$) | Independence, roughly normal residuals |
| Does a variance equal a value? | 1 numeric sample | Chi-square variance test | $(n-1)s^2/\sigma_0^2$ | Normal data (sensitive to departures) |
| Are observed counts as expected? | Counts | Chi-square goodness of fit | $\sum(O-E)^2/E$ | Expected counts at least 5 |
| Are two categorical variables related? | Contingency table | Chi-square independence | Same formula, $df=(r-1)(c-1)$ | Expected counts at least 5; otherwise Fisher exact |
| Is a proportion equal to a value? | Binary | One-proportion z, or exact binomial | $(\hat p-p_0)/\sqrt{p_0(1-p_0)/n}$ | $np$ and $n(1-p)$ large for z |

```mermaid
flowchart TD
    Q[What is the outcome?] --> T{Type of outcome}
    T -->|categorical counts| C{One or two variables?}
    C -->|one| G[Chi-square goodness of fit]
    C -->|two| I[Chi-square independence or Fisher exact]
    T -->|numeric| N{What is being compared?}
    N -->|a variance| V[Chi-square variance test]
    N -->|means| M{How many groups?}
    M -->|one| S{Sigma known?}
    S -->|yes| Z[z-test]
    S -->|no| O[One-sample t-test]
    M -->|two| P{Paired?}
    P -->|yes| PT[Paired t-test]
    P -->|no| W[Welch two-sample t-test]
    M -->|three or more| A[One-way ANOVA, then post-hoc tests]
```

More detail on ANOVA and chi-square is in [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md), and a broader guide is in [which_test_or_method.md](which_test_or_method.md).

### Common mistakes

- Treating the p-value as the probability that $H_0$ is true.
- Using a z-test when $\sigma$ is unknown and $n$ is small.
- Using a two-sample t-test on paired data.
- Running several t-tests to compare three or more groups instead of ANOVA, which inflates the Type I error.
- Using chi-square when expected counts are below 5.
- Choosing one or two tails after seeing the data.

### Interview-style Q&A

1. **What is a p-value?** The probability of data at least as extreme as observed, assuming $H_0$ is true.
2. **When do you use t instead of z?** When the population SD is unknown, especially with small samples.
3. **What is a Type I error?** Rejecting a true $H_0$; its probability is $\alpha$.
4. **What is power?** $1-\beta$, the probability of rejecting $H_0$ when it is false.
5. **Why ANOVA instead of many t-tests?** It tests all group means at once while keeping the overall Type I error at $\alpha$.
6. **Why $n-1$ degrees of freedom?** Deviations from the sample mean sum to zero, so one is determined by the others.

