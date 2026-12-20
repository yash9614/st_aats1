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
