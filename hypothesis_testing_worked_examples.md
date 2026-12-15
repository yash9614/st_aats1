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
