# Industry Readiness Checklist for Statistics in Data Science

A short checklist of topics that frequently appear in DS interviews and real product/analytics work. Use this after finishing the core ROADMAP.

## Core statistical reasoning (covered well in this repo)
- [ ] Correctly interpret a p-value and a confidence interval
- [ ] Explain Type I vs Type II error and power in a product context
- [ ] Know when the CLT can be trusted and when to prefer bootstrap or permutation tests
- [ ] Handle multiple testing (Bonferroni, FDR, or sequential methods)
- [ ] Check OLS assumptions and know alternatives (robust SE, transformations, regularization)
- [ ] Distinguish prediction intervals from confidence intervals
- [ ] Explain bias-variance tradeoff
- [ ] Recognize Simpson’s paradox and selection bias

## Experimentation (strengthened in Round 11)
- [ ] Design an A/B test end-to-end (hypothesis, metric, sample size, analysis plan, pitfalls)
- [ ] Check for sample ratio mismatch
- [ ] Understand peeking and sequential testing risks
- [ ] Know when interference or network effects invalidate simple A/B analysis
- [ ] Communicate results with effect size + interval, not just p-value

## Causal thinking (Round 11)
- [ ] Distinguish correlation from causation
- [ ] Identify potential confounders
- [ ] Know the basic idea of DiD, propensity scores, and RDD
- [ ] Prefer randomization when possible; state assumptions clearly for observational work

## Modeling beyond OLS (Round 11)
- [ ] Choose logistic, Poisson, or negative binomial when appropriate
- [ ] Recognize when mixed-effects or survival models are relevant
- [ ] Use AIC/BIC for model comparison

## Time series awareness (Round 11)
- [ ] Know what stationarity is and why it matters
- [ ] Use proper time-series cross-validation (no random shuffling)
- [ ] Have a basic mental model of trend + seasonality decomposition

## Communication (Round 11)
- [ ] Explain a confidence interval and a non-significant result to a non-technical PM
- [ ] Separate statistical significance from practical significance
- [ ] State limitations and assumptions clearly

## Quick self-test
If you can answer the following out loud without notes, you are in good shape for most DS interviews:

1. Walk me through designing and analyzing an A/B test for a new checkout flow.
2. A model has high AUC but the business says it is useless. Why might that be?
3. How would you estimate the impact of a feature that was never A/B tested?
4. What does a non-significant result actually tell you?
5. How do you detect and handle outliers in a production dataset?

---

*Related files: [ROADMAP.md](ROADMAP.md), [MUST_KNOW_CONCEPTS.md](MUST_KNOW_CONCEPTS.md), [which_test_or_method.md](which_test_or_method.md), [statistics_pitfalls.md](statistics_pitfalls.md), and the Round 11 notes.*
