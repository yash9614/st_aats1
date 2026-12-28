# Interview Edge Cases and Gotchas

Short, high-leverage traps that interviewers use to see whether you understand statistics beyond the formulas. Each trap has the mistake, a worked example or rule, and how to avoid it.

## Contents

- [1. Simpson's paradox](#1-simpsons-paradox)
- [2. Paired vs two-sample tests and the user vs event grain](#2-paired-vs-two-sample-tests-and-the-user-vs-event-grain)
- [3. Interpreting interaction terms](#3-interpreting-interaction-terms)
- [4. P-value fallacies and statistical vs practical significance](#4-p-value-fallacies-and-statistical-vs-practical-significance)
- [5. Peeking, optional stopping and multiple testing](#5-peeking-optional-stopping-and-multiple-testing)
- [6. Regression to the mean, survivorship bias, selection bias and the base-rate fallacy](#6-regression-to-the-mean-survivorship-bias-selection-bias-and-the-base-rate-fallacy)
- [7. Log-transforming the target vs the features](#7-log-transforming-the-target-vs-the-features)
- [8. Zero-inflated and heavy-tailed metrics](#8-zero-inflated-and-heavy-tailed-metrics)

## 1. Simpson's paradox

**Trap.** Reporting the overall comparison when a lurking variable changes the story.

**Worked example (illustrative conversion data).**

| Segment | Variant A | Variant B |
|---------|-----------|-----------|
| Mobile | 2/10 = 20% | 3/15 = 20% |
| Desktop | 7/10 = 70% | 4/5 = 80% |
| **Overall** | **9/20 = 45%** | **7/20 = 35%** |

Overall, A looks better (45% vs 35%). Within each device, B is equal or better (20% vs 20% on mobile, 80% vs 70% on desktop). The reversal happens because A sent half its traffic to high-converting desktop users, while B sent most of its traffic to mobile users.

**How to detect it.**
- Break the metric down by plausible segments (device, country, new vs returning, traffic source).
- Check whether segment mix differs between groups. In an A/B test, a mix difference can signal sample ratio mismatch or a targeting bug.

**How to fix it.** Decide from the causal story which comparison answers the question. If device is a confounder, compare within device or use a mix-adjusted (standardized) rate. See the [casebook example](stats_casebook_worked_problems.md#simpsons-paradox) and the [SQL version](sql_stats_interview_qa.md#problem-2-expose-simpsons-paradox-overall-vs-stratified).

## 2. Paired vs two-sample tests and the user vs event grain

**Trap.** Using an unpaired test on matched measurements, or treating repeated events from the same user as independent.

**Rule.**
- Same subjects measured twice (before/after) or matched pairs: paired test on the differences.
- Different, independent subjects: two-sample test (Welch by default).
- See the [worked paired vs unpaired example](hypothesis_testing_worked_examples.md#worked-example-4--paired-vs-unpaired).

**Grain example (illustrative).**

| Variant | Sessions | Clicks | Event-level CTR | Users | Users with a click | User-level rate |
|---------|----------|--------|-----------------|-------|--------------------|-----------------|
| A | 6 | 2 | 33.3% | 3 | 2 | 66.7% |
| B | 5 | 3 | 60.0% | 3 | 2 | 66.7% |

At the session level B looks much better, but one heavy user drives the session counts, and at the user level the variants tie. Sessions from one user are correlated, so a test that counts sessions as independent overstates the sample size and makes p-values too small.

**Fix.** Aggregate to the randomization unit (usually the user) before testing, or use cluster-robust standard errors. See [SQL: user-level vs event-level grain](sql_stats_interview_qa.md#problem-4-user-level-vs-event-level-aggregation-grain).

## 3. Interpreting interaction terms

**Trap.** Reading a main effect as "the" effect of a variable when an interaction is in the model.

**Example.** Model: $\hat y = 10 + 2x + 3d + 4\,(x \cdot d)$, where $d$ is a 0/1 group indicator.

| Term | Coefficient | Meaning *with* the interaction |
|------|-------------|-------------------------------|
| $x$ | 2 | Slope of $x$ **only when $d = 0$** |
| $d$ | 3 | Difference between groups **only when $x = 0$** |
| $x \cdot d$ | 4 | How much the slope of $x$ changes when $d = 1$ |

So the slope is 2 for group 0 and $2 + 4 = 6$ for group 1. The group gap is 3 at $x = 0$ but $3 + 4 \cdot 5 = 23$ at $x = 5$.

**Rule.** When an interaction is present, main effects are conditional effects at the reference level (or at zero). Say "when the other variable is at its reference value", and report effects at meaningful values. Centering continuous predictors can make main effects easier to interpret. See [what is a statistical interaction?](interview_qa_round12_pdf_compilation.md#17-what-is-a-statistical-interaction) and [two-way ANOVA and interactions](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md#6-two-way-anova-and-interactions).

## 4. P-value fallacies and statistical vs practical significance

**Trap statements and corrections.**

| Wrong statement | Correction |
|-----------------|------------|
| "p = 0.03 means a 3% chance the null is true." | p is computed *assuming* the null is true; it is not $P(H_0 \mid \text{data})$. |
| "p = 0.20 proves there is no effect." | Absence of evidence is not evidence of absence. Look at the confidence interval and power. |
| "p = 0.049 and p = 0.051 are very different results." | The 0.05 cutoff is a convention; the evidence changes smoothly. |
| "A tiny p-value means a big effect." | With large $n$, trivial effects become highly significant. |
| "A significant result will replicate." | Significance in one study does not guarantee replication. |

**Statistical vs practical significance.** A lift of 0.1 percentage points can be statistically significant with millions of users but not worth the engineering cost. Always pair the p-value with the effect size, its confidence interval, and the business threshold. See [communicating uncertainty](communicating_uncertainty.md#better-ways-to-talk-about-p-values).

## 5. Peeking, optional stopping and multiple testing

**Peeking.** If you check a fixed-horizon test repeatedly and stop when $p < 0.05$, the chance of at least one false positive rises well above 5%. Fixes: commit to the sample size in advance, or use sequential methods (alpha spending, always-valid p-values, Bayesian sequential tests). See [peeking and sequential testing](production_experimentation.md#peeking-and-sequential-testing).

**Multiple testing.** With $m$ independent true nulls, the chance of at least one false positive is $1 - (1-\alpha)^m$.

| Tests $m$ | Chance of ≥ 1 false positive at $\alpha = 0.05$ | Bonferroni threshold $0.05/m$ |
|-----------|-----------------------------------------------|-------------------------------|
| 5 | 22.6% | 0.0100 |
| 10 | 40.1% | 0.0050 |
| 20 | 64.2% | 0.0025 |

- **Bonferroni** controls the family-wise error rate (any false positive). Simple and conservative.
- **Holm** is a step-down version that is uniformly more powerful than Bonferroni.
- **Benjamini–Hochberg** controls the false discovery rate (expected share of false positives among discoveries). Better when screening many metrics or features.

See [multiple testing](anova_chi_square_nonparametric.md#multiple-testing) and [Holm and Benjamini–Hochberg](practical_concepts_and_numbers_round6.md#8-multiple-metrics-holm-and-benjaminihochberg).

## 6. Regression to the mean, survivorship bias, selection bias and the base-rate fallacy

| Trap | What happens | Example | Guard |
|------|--------------|---------|-------|
| Regression to the mean | Extreme observations tend to be followed by less extreme ones, even without any intervention | The worst-performing stores improve next quarter after "extra coaching" | Use a control group of equally extreme units |
| Survivorship bias | Only units that survived are observed | Studying only successful startups to find success factors | Include failures; define the cohort at the start |
| Selection bias | The sample is chosen in a way related to the outcome | Surveying only active users about satisfaction | Random sampling; compare respondents and non-respondents |
| Base-rate fallacy | Ignoring prevalence when interpreting a test | A 99% accurate test for a 1% disease | Use Bayes' theorem |

**Base-rate numbers.** Prevalence 1%, sensitivity 99%, specificity 95%:
$$P(D \mid +) = \frac{0.99 \times 0.01}{0.99 \times 0.01 + 0.05 \times 0.99} \approx 0.167$$
Only about 1 in 6 positive results is a true case.

More: [selection bias and regression to the mean](docs/pdf_notes/practical_statistics_for_data_scientists/ch02_data_and_sampling_distributions.md#2-selection-bias-and-regression-to-the-mean), [regression to the mean deep dive](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md#2-regression-to-the-mean), [rare-event test](bayesian_methods.md#worked-example-rare-event-test-base-rate-fallacy), [pitfalls list](statistics_pitfalls.md).

## 7. Log-transforming the target vs the features

**Trap.** Fitting a model on $\log y$, predicting, and exponentiating the prediction as if it were the mean of $y$.

**Why it is biased.** By Jensen's inequality, for a non-linear transform, $\mathbb{E}[e^Y] \ne e^{\mathbb{E}[Y]}$. If the log-scale errors are normal with variance $\sigma^2$, then
$$
\mathbb{E}[y \mid x] = \exp\!\left(\mu(x) + \frac{\sigma^2}{2}\right)
$$
while $e^{\mu(x)}$ is the *median*.

**Numbers.** If $\log y \sim N(3, 0.8^2)$, the median is $e^3 \approx 20.09$ but the mean is $e^{3 + 0.32} \approx 27.66$, about 38% higher.

**Rules.**
- Log target: coefficients become multiplicative (a coefficient of 0.05 means roughly +5%). Back-transform with a correction if you need the mean, or report the median and say so.
- Log features: used to reduce skew or model diminishing effects; coefficients describe changes per log-unit of the feature.
- Zeros: use $\log(1 + y)$ and remember the interpretation changes.

See [log-normal, power law and Pareto](distributions.md#log-normal-power-law-and-pareto).

## 8. Zero-inflated and heavy-tailed metrics

**Trap.** Comparing means of metrics like revenue per user, where most users spend nothing and a few spend a lot.

**What goes wrong.**
- The mean is dominated by a few large values, so its sampling distribution is skewed and normal approximations need larger samples.
- A small change in the share of zeros and a change among spenders can look the same in the mean.

**What helps.**
- Report the share of zeros separately from the average among non-zero users.
- Use bootstrap confidence intervals for the difference in means or medians.
- Use trimmed or winsorized means to limit the influence of extremes ([winsorizing](practical_concepts_and_numbers_round6.md#2-winsorizing)).
- Use rank-based tests such as Mann–Whitney when the question is about stochastic ordering rather than the mean. Note that Mann–Whitney does not directly test equality of means.
- Consider hurdle or zero-inflated models ([zero-inflated models](glm_and_advanced_regression.md#zero-inflated-models)).
- In experiments, cap outliers using a threshold fixed *before* looking at results, and apply the same rule to both arms.

---

Related: [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md#canonical-answers-high-frequency-core) · [statistics_pitfalls.md](statistics_pitfalls.md) · [mock_interviews_30min.md](mock_interviews_30min.md)
