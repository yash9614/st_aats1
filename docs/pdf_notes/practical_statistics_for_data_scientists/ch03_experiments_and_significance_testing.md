# Chapter 3 — Statistical Experiments and Significance Testing

> Summary notes in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck, O'Reilly 2020). Code: [04_permutation_test.py](../../../code/04_permutation_test.py), [05_anova_chisquare_multiple_testing.py](../../../code/05_anova_chisquare_multiple_testing.py), [06_power_sample_size_bandit.py](../../../code/06_power_sample_size_bandit.py). Topic guides: [anova_chi_square_nonparametric.md](../../../anova_chi_square_nonparametric.md), [ab_testing.md](../../../ab_testing.md), [bayesian_methods.md](../../../bayesian_methods.md).

The classic inference pipeline: **formulate a hypothesis → design an experiment → collect data → draw a conclusion.**

## 1. A/B testing

- Two groups (A = **control**, B = **treatment**) are treated identically except for the change being tested. Subjects are **randomly assigned**.
- Without a control group, you can't separate the treatment effect from other influences such as seasonality or novelty.
- Choose the **single metric** (test statistic) *before* the experiment. Choosing it afterwards invites researcher bias.
- **Blinding**: in a single-blind study the subject doesn't know which arm they are in; in a double-blind study the experimenter doesn't either.
- Why not C, D and more? You can test more arms, but you need more data and multiple-comparison control, and a **bandit** may fit the business goal better.

## 2. Hypothesis tests

- The **null hypothesis ($H_0$)**: nothing happened, and any difference is due to chance. The **alternative ($H_A$)** is its complement.
- A **one-way (one-tailed)** test looks for an effect in one direction only, for example "B is better than the default A". A **two-way (two-tailed)** test looks for any difference.
- Humans underestimate randomness and see patterns in streaks. The null model guards against fooling ourselves.

## 3. Resampling: permutation tests

1. Combine the groups' outcomes into one pool.
2. Shuffle the pool and deal it into groups with the original sizes.
3. Compute the same statistic, such as the difference in means.
4. Repeat R times. The **p-value** is the share of permuted statistics at least as extreme as the observed one.

**Variants**:
- An *exhaustive* (exact) permutation test enumerates every split, which is only feasible for small $n$.
- A *bootstrap* permutation test draws with replacement.

**Pros**:
- There's no normality assumption.
- It works for any statistic, unequal sizes and odd data.

## 4. Significance, p-values and alpha

- **p-value**: the probability, under the null model, of a result at least as extreme as the one observed. It is **not** $P(H_0\text{ true}\mid\text{data})$.
- **Alpha** (often 0.05 or 0.01) is the threshold you set beforehand.
- The **ASA 2016 statement** says p-values measure incompatibility with a model. They do not measure the size or importance of an effect, and decisions should not hinge on a single threshold.
- **Type I error**: concluding there is an effect when it is chance (a false positive, with probability $\alpha$). **Type II error**: missing a real effect (with probability $\beta$). **Power** = $1-\beta$.
- In data science, use p-values as one input. They help most when deciding whether an apparently interesting result is just chance.

## 5. t-tests

$$
t = \frac{\bar{x}_B-\bar{x}_A}{\sqrt{\dfrac{s_A^2}{n_A}+\dfrac{s_B^2}{n_B}}}
$$

Before computers, test statistics were standardized and compared to reference distributions. **Welch's** version, shown above, does not assume equal variances.

## 6. Multiple testing

- Run 20 independent tests at $\alpha=0.05$ when every null is true, and $P(\ge 1\text{ false positive}) = 1-0.95^{20}\approx 0.64$.
- **Bonferroni**: use $\alpha/m$. **Holm** is a step-down version that is less conservative. **Tukey's HSD** compares all pairs of group means. **FDR (Benjamini–Hochberg)** controls the expected proportion of false discoveries.
- In data mining, the cure is a **holdout set** with labelled outcomes, plus awareness of how many things were tried.

## 7. Degrees of freedom

d.f. = $n$ minus the number of constraints. For example, the sample variance uses $n-1$ because $\bar{x}$ is estimated from the same data. It rarely matters for big data. One place it does matter is when a categorical variable with $P$ levels becomes **$P-1$ dummies**, to avoid perfect multicollinearity.

## 8. ANOVA (more than two groups)

- Ask whether the overall spread among group means is larger than chance would produce.
- **Permutation version**: shuffle the values across groups and compare the variance of the group means to the observed one.
- **F-statistic** = (between-group mean square) / (within-group mean square). It follows an F distribution under $H_0$.
- **Two-way ANOVA** adds a second factor and can estimate an **interaction**. The variance decomposition is grand mean + treatment effect + residual.

## 9. Chi-square test and Fisher's exact test

$$
\chi^2 = \sum_{\text{cells}} \frac{(O - E)^2}{E}
$$

- Under independence, the expected count is $E = (\text{row total} \times \text{col total}) / N$.
- The d.f. are $(r-1)(c-1)$. A resampling version is also possible: deal the outcomes to groups at random under $H_0$.
- With small expected counts (below about 5), use **Fisher's exact test**.
- Uses in data science: deciding whether web-test differences are real, and as a filter in feature selection. The book's example is the Imanishi-Kari case, where the digit distribution of lab data suggested fabrication.

## 10. Multi-arm bandits

Instead of a fixed 50/50 split until the test ends, a bandit **shifts traffic toward the better arm while learning** (exploit vs explore).

- **Epsilon-greedy**: explore at random with probability $\epsilon$, otherwise play the current best arm.
- **Thompson sampling** (Bayesian): keep a Beta posterior per arm, draw one sample from each, and play the arm with the largest draw.

Bandits are good for many arms and short-lived decisions such as headlines. Classical A/B tests are better when you need a clean estimate of the effect.

## 11. Power and sample size

Fix three of {effect size, sample size, alpha, power} and the fourth follows. Detecting a small lift needs a huge $n$: going from 1.10% to 1.21% CTR needs about 117k users per arm at 80% power, one-sided. See [code/06](../../../code/06_power_sample_size_bandit.py).

```mermaid
flowchart TD
    Q[What are you comparing?] --> N{Outcome type}
    N -->|numeric, 2 groups| T[t-test / permutation test / Mann-Whitney]
    N -->|numeric, 3+ groups| A[ANOVA / permutation ANOVA / Kruskal-Wallis]
    N -->|counts / proportions| C[Chi-square / two-proportion z / Fisher exact]
    T --> M{Many tests?}
    A --> M
    C --> M
    M -->|yes| B[Bonferroni / Holm / FDR / holdout]
    M -->|no| P[Report effect size + CI + p-value]
```

---

[⬅ Ch 2 Sampling](ch02_data_and_sampling_distributions.md) · [Index](README.md) · [Ch 4 Regression ➡](ch04_regression_and_prediction.md)
