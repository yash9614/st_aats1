# Project 1: A/B Test Readout with SRM and CUPED

**Question.** A product team tested a new checkout page for two weeks. Did it increase sessions per user, and can the result be trusted?

**Data.** Simulated with seed 20270101 (labelled simulated throughout). 20,000 users, assigned 50/50. Each user has `pre_sessions` (the two weeks before the experiment), `sessions` (during the experiment, the primary metric) and `converted`. A second simulated log mimics a logging bug that drops low-activity treatment users, to show what an SRM looks like. Script: [analysis.py](analysis.py). Recorded output: [output.txt](output.txt).

## 1. EDA

- Control: 10,021 users; treatment: 9,979 users.
- Mean sessions: control 5.427, treatment 5.548. Sessions are only mildly skewed (skewness 0.141).
- Pre-period activity predicts the outcome: corr(pre_sessions, sessions) = 0.559, which makes CUPED worthwhile.
- Pre-period balance: treatment − control = −0.026 sessions, 95% CI [−0.082, 0.029], p = 0.354. No sign of imbalance before the experiment.

## 2. Method choice and justification

- **SRM first.** If the split is broken, no metric comparison can be trusted, so the chi-square goodness-of-fit check comes before any outcome analysis.
- **Welch t-test** for the primary metric: two independent groups, large $n$, and Welch does not assume equal variances.
- **Mann–Whitney** as a robustness check that does not rely on means.
- **CUPED** because a correlated pre-experiment covariate is available. It reduces variance without changing what is being estimated, in expectation.
- **Two-proportion z-test** for conversion, the secondary metric.

## 3. Assumption checks

- **SRM:** control 10,021 vs treatment 9,979, $\chi^2 = 0.088$, p = 0.767. Passes.
- **Broken log:** control 9,994 vs treatment 9,503, $\chi^2 = 12.365$, p = 0.000437. Flagged.
- **Randomization balance:** pre-period difference not significant (above).
- **Independence:** one row per user.

## 4. Analysis

| Analysis | Estimate | 95% CI | p |
|---|---|---|---|
| Sessions, treatment − control | 0.122 sessions (+2.24%) | [0.062, 0.182] | 7.0e-05 |
| Sessions, CUPED-adjusted | 0.137 sessions (+2.53% relative to control mean) | [0.088, 0.187] | 6.0e-08 |
| Conversion, treatment − control | +0.12 pp (+0.98% relative) | [−0.80, 1.04] pp | 0.793 |

- Cohen's d for sessions = 0.056: a small standardized effect, as is typical in product experiments.
- Mann–Whitney p = 4.5e-05, consistent with the t-test.
- CUPED: $\theta = 0.601$. Variance after adjustment is 0.688 of the original, a 31.2% reduction, matching $1 - \rho^2 = 0.688$. The CI is 17.1% narrower.
- **Broken log:** the same analysis gives a difference of 0.382 sessions, 95% CI [0.323, 0.441]. Dropping low-activity treatment users inflates the apparent lift about threefold. This is why an SRM stops the readout.

## 5. Interpretation

The new page increased sessions per user by about 0.12–0.14 sessions (roughly 2–2.5%). The interval excludes zero both before and after CUPED. Conversion did not change detectably: the CI runs from −0.80 to +1.04 percentage points, so both a small loss and a small gain remain possible. Because the data are simulated, the true lift in sessions is known to be 0.15, and both estimates are close to it.

## 6. Stakeholder write-up template

> **What we tested:** [change] vs [current experience], [dates], [n] users split [planned ratio].
> **Can we trust it?** SRM check: [pass/fail, counts, p]. Pre-period balance: [ok/not ok].
> **Primary metric ([name]):** [treatment] vs [control]; difference [x] ([relative %]), 95% CI [low, high]. With CUPED: [x], 95% CI [low, high].
> **Secondary metric / guardrails:** [metric]: [difference], 95% CI [low, high]. [Significant or not; what remains possible.]
> **Practical significance:** [is the lift worth the cost? compare with the MDE set before the test.]
> **Recommendation:** [ship / iterate / rerun], because [reason].
> **Caveats:** [duration, novelty, segments not analysed, multiple metrics].

## 7. Extensions

- Add a guardrail metric (for example page-load errors) and apply a multiple-testing correction across metrics.
- Simulate peeking: test after every 1,000 users and record how often p < 0.05 under no true effect.
- Estimate $\theta$ on control only, or with cross-fitting, and compare.
- Try CUPED with a weaker covariate and see how the variance reduction changes with $\rho$.

Related notes: [A/B testing](../../ab_testing.md), [SRM](../../experiment_design_edge_cases.md#4-sample-ratio-mismatch), [CUPED](../../experiment_design_edge_cases.md#7-cuped-variance-reduction). Full narrative case: [A/B case notebook](../notebooks/ab_test_full_case.ipynb). Small hand-checkable cases: [CUPED](../../production_experimentation.md#worked-example-cuped-small-case) and [SRM](../../production_experimentation.md#worked-example-srm-small-cases).
