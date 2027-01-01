# Production Experimentation and Metrics Notes

Practical knowledge for running and interpreting experiments in real product environments.

## Metric design

- **Primary metric:** The main decision metric (e.g., conversion rate, revenue per user, retention).
- **Guardrail metrics:** Metrics you do not want to harm (latency, error rate, customer support contacts, long-term retention).
- **Proxy / leading metrics:** Short-term metrics expected to correlate with longer-term outcomes.

**Ratio metrics caution:** Metrics like revenue per user or clicks per session can move in unexpected ways if the denominator changes. Always check both numerator and denominator.

## Sample ratio mismatch (SRM)

If the observed split between treatment and control is statistically far from the intended split, something is wrong (bucketing bug, filtering logic, instrumentation issue, or bot traffic).

**Always check SRM before interpreting results.** A significant SRM usually invalidates the experiment.

**Worked numbers:** [SRM, small cases](#worked-example-srm-small-cases), checked by [code/34](code/34_round11_worked_examples.py).

## Peeking and sequential testing

Looking at results repeatedly and stopping early inflates the Type I error rate.

**Safer approaches:**
- Pre-commit to a fixed sample size or duration
- Use sequential testing methods (mSPRT, Bayesian sequential designs)
- Use always-valid confidence intervals or alpha-spending rules

## Interference and network effects

When one user’s treatment affects another user, the simple SUTVA assumption breaks.

**Examples:** Viral features, marketplace ranking, pricing, shared inventory, social features.

**Mitigations:** Cluster randomization, switchback experiments, geo experiments, or careful modeling of interference.

## CUPED and variance reduction

CUPED uses pre-experiment covariates (especially the same metric measured before the experiment) to reduce variance and increase power. It is standard in mature experimentation platforms.

**Worked numbers:** [CUPED, small case](#worked-example-cuped-small-case), checked by [code/34](code/34_round11_worked_examples.py). Full analysis: [A/B case notebook](projects/notebooks/ab_test_full_case.ipynb).

## Novelty and primacy effects

- **Novelty effect:** Users react strongly (positively or negatively) to something new; the effect fades.
- **Primacy effect:** Users need time to adapt; early results understate long-term impact.

Longer experiments, holdout groups, or post-experiment analysis help detect these.

## Communicating results

- Lead with effect size + confidence interval, not just the p-value.
- Distinguish statistical significance from practical significance.
- Mention power and what a non-significant result does *not* mean.
- Be transparent about multiple testing, peeking, and any data quality issues.

## Interview prompts

- “Walk me through how you would design an A/B test for feature X.”
- “What is sample ratio mismatch and why does it matter?”
- “How do you handle multiple metrics or multiple variants?”
- “A test is not significant after two weeks. What do you do?”
- “How would you detect interference in an experiment?”

---

*Complements the existing [ab_testing.md](ab_testing.md) and [communicating_uncertainty.md](communicating_uncertainty.md).*


## Worked example: CUPED, small case

Twelve users, six per arm. $X$ is the metric measured before the experiment and $Y$ is the metric during it.

| User | Arm | $X$ | $Y$ |
|---|---|---|---|
| a | control | 2 | 3 |
| b | control | 4 | 5 |
| c | control | 5 | 4 |
| d | control | 6 | 7 |
| e | control | 8 | 9 |
| f | control | 5 | 6 |
| g | treatment | 3 | 5 |
| h | treatment | 4 | 4 |
| i | treatment | 6 | 8 |
| j | treatment | 7 | 8 |
| k | treatment | 9 | 10 |
| l | treatment | 1 | 9 |

**Step 1: estimate $\theta$ on all users.**

$$
\theta = \frac{\text{Cov}(Y, X)}{\text{Var}(X)} = \frac{3.0909}{5.6364} = 0.5484, \qquad \bar X = 5
$$

**Step 2: adjust each user.** $Y_{\text{cuped}} = Y - 0.5484 \,(X - 5)$. For example, user a: $3 - 0.5484 \,(2 - 5) = 4.645$; user l: $9 - 0.5484 \,(1 - 5) = 11.194$.

| User | a | b | c | d | e | f | g | h | i | j | k | l |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $Y_{\text{cuped}}$ | 4.645 | 5.548 | 4.000 | 6.452 | 7.355 | 6.000 | 6.097 | 4.548 | 7.452 | 6.903 | 7.806 | 11.194 |

**Step 3: compare.**

| Metric | Control mean | Treatment mean | Difference | Welch 95% CI | p |
|---|---|---|---|---|---|
| Raw $Y$ | 5.667 | 7.333 | 1.667 | [−1.231, 4.565] | 0.229 |
| CUPED | 5.667 | 7.333 | 1.667 | [−0.729, 4.062] | 0.147 |

**Step 4: variance reduction.** $\text{corr}(Y, X) = 0.562$, so $\rho^2 = 0.316$. The variance of $Y_{\text{cuped}}$ is 3.669 against 5.364 for $Y$, a ratio of 0.684, matching $1 - \rho^2$. The CI width falls from 5.796 to 4.790.

**Reading.** Because the arms have the same mean $X$ (5.0 each), the estimated difference does not change; only the noise shrinks. In real experiments the pre-period means differ slightly by chance, so the estimate can move a little, but it remains unbiased with randomization. With 12 users neither interval excludes zero; the point is the narrower interval.

Code: [code/34_round11_worked_examples.py](code/34_round11_worked_examples.py), section 3. Larger cases: [Project 1](projects/01_ab_test_srm_cuped/README.md) and the [A/B case notebook](projects/notebooks/ab_test_full_case.ipynb).

## Worked example: SRM, small cases

$$
\chi^2 = \sum_j \frac{(O_j - E_j)^2}{E_j}, \qquad df = k - 1
$$

| Case | Observed | Expected | $\chi^2$ | df | p |
|---|---|---|---|---|---|
| Planned 50/50 | 4,850 / 5,150 | 5,000 / 5,000 | $150^2/5000 + 150^2/5000 = 9.0$ | 1 | 0.0027 |
| Three equal arms | 3,400 / 3,300 / 3,300 | 3,333.33 each | 2.0 | 2 | 0.368 |
| Planned 70/30 | 6,300 / 2,700 | 6,300 / 2,700 | 0.0 | 1 | 1.000 |

**Reading.** The first case is below 0.05 but above the common 0.001 alarm level: worth checking, not automatically broken. Always compare with the **planned** split, which is not always 50/50. Code: [code/34_round11_worked_examples.py](code/34_round11_worked_examples.py), section 4.
