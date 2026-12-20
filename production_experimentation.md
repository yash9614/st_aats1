# Production Experimentation and Metrics Notes

Practical knowledge for running and interpreting experiments in real product environments.

## Metric design

- **Primary metric:** The main decision metric (e.g., conversion rate, revenue per user).
- **Guardrail metrics:** Metrics you do not want to harm (latency, error rate, customer satisfaction).
- **Proxy metrics:** Short-term metrics that correlate with long-term outcomes.

Be careful with ratio metrics (e.g., revenue / users). They can behave counterintuitively.

## Sample ratio mismatch (SRM)

If the observed split between treatment and control is far from the intended split, something is wrong with the experiment (bucketing bug, filtering, instrumentation).

Always check SRM before interpreting results.

## Peeking and sequential testing

Looking at results repeatedly and stopping early inflates Type I error.

Solutions:
- Fixed sample size decided in advance
- Sequential testing methods (e.g., mSPRT, Bayesian sequential)
- Always-valid confidence intervals

## Interference and network effects

When one user’s treatment affects another user (social features, marketplaces, shared resources), the simple A/B assumption breaks.

Examples: viral features, ranking algorithms, pricing.

Special designs (cluster randomization, switchback experiments) are sometimes needed.

## CUPED and variance reduction

CUPED uses pre-experiment data to reduce variance and increase power. Common in mature experimentation platforms.

## Novelty effects

Users may react strongly to a new feature at first, then the effect fades. Long-running experiments or holdout groups help detect this.

## Communicating results

- Report effect size + confidence interval, not just p-value.
- State the practical significance, not only statistical significance.
- Mention power and what a non-significant result does *not* mean.
- Be transparent about multiple testing and peeking.

## Interview prompts

- “Walk me through how you would design an A/B test for feature X.”
- “What is sample ratio mismatch and why does it matter?”
- “How do you handle multiple metrics or multiple variants?”
- “A test is not significant after two weeks. What do you do?”

---

*Complements the existing [ab_testing.md](ab_testing.md).*
