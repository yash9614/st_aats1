# Project 4: Difference-in-Differences for a Store Rollout

**Question.** A retailer rolled out a new store layout to some stores from week 27. Did the new layout change weekly revenue per store?

**Data.** Simulated panel with seed 7 (labelled simulated). 60 stores over 52 weeks (3,120 store-weeks); 30 stores adopt the new layout from week 27. Adoption is **not random**: larger, faster-growing stores were more likely to adopt. The true effect built into the simulation is 4.0 (thousand per store-week), which lets us see which estimator gets close. Script: [analysis.py](analysis.py). Recorded output: [output.txt](output.txt).

## 1. EDA

Mean weekly revenue:

| Group | Pre (weeks 1–26) | Post (weeks 27–52) |
|---|---|---|
| Comparison | 32.955 | 29.651 |
| Treated | 48.215 | 51.690 |

- Treated stores are larger on average (1,085.5 vs 830.7 sq m).
- Pre-period weekly trend: comparison −0.0015, treated 0.1303. The treated stores were already growing faster before the rollout.

## 2. Method choice and justification

- A randomized experiment was not run, and adoption depended on store characteristics, so a plain treated-vs-untreated comparison is confounded.
- **Difference-in-differences (DiD)** compares the change over time in treated stores with the change in comparison stores. It removes fixed differences between stores and shocks common to all stores, **if** the two groups would have followed parallel trends without the rollout.
- Store and week fixed effects, with standard errors clustered by store because weeks within a store are correlated.

## 3. Assumption checks

- **Parallel trends:** the event study shows pre-period lead coefficients drifting upward (for example −2.796 in week 5 and 2.471 in week 19, relative to week 26). The joint test that all pre-period leads are zero gives F = 2.466, p = 0.0023. **Parallel trends is rejected.**
- **Placebo:** a fake rollout at week 14, using only pre-period data, gives 2.111, 95% CI [0.724, 3.498], p = 0.0029. A "effect" before treatment is a warning sign.
- **Clustering:** non-robust SE 0.254 vs cluster SE 0.565, so ignoring clustering would make the result look more precise than it is.

## 4. Analysis

| Estimator | Estimate | 95% CI |
|---|---|---|
| Naive: post-period treated − comparison | 22.039 | [20.967, 23.111] (store-weeks treated as independent) |
| Naive: treated stores, post − pre | 3.475 | — |
| DiD with store and week fixed effects, clustered SEs | 6.779 | [5.672, 7.887] |
| DiD allowing group-specific linear trends | 3.613 | [2.070, 5.155] |
| True simulated effect | 4.0 | — |

- The manual 2×2 DiD equals the regression estimate (6.779).
- Event-study lags after the rollout average 6.639, and they grow over time (about 5 early on, about 8 near the end), which is what a continuing trend difference produces.

## 5. Interpretation

The naive post-period comparison (22.0) mostly reflects that treated stores were bigger and busier to begin with. Standard DiD (6.779) removes fixed differences but still attributes the faster pre-existing growth of treated stores to the layout, so it overstates the true effect of 4.0, and its CI [5.672, 7.887] does not contain 4.0. Because the parallel-trends checks fail, the standard DiD estimate should not be reported as the causal effect. Allowing group-specific linear trends gives 3.613, 95% CI [2.070, 5.155], which covers 4.0. The honest conclusion is that the layout appears to raise revenue, but the size of the effect depends on how the differing trends are handled.

This project is deliberately a case where the key assumption fails, because checking assumptions is the main skill in observational causal work.

## 6. Stakeholder write-up template

> **Question:** [what change was made, where, when?]
> **Why not a simple comparison:** [how treated units differ].
> **Method:** difference-in-differences, which compares changes over time.
> **Assumption checks:** parallel pre-trends [hold / fail, with test result]; placebo [result].
> **Estimate:** [x] per [unit], 95% CI [low, high]. Sensitivity: [alternative specification].
> **Conclusion:** [effect and direction], with [confidence level] and [limitations].
> **Next step:** [for example a randomized rollout or more pre-period data].

## 7. Extensions

- Simulate a version where adoption is random and confirm that standard DiD recovers the true effect and the pre-trend tests pass.
- Try matching stores on size and pre-period growth before DiD.
- Use a wild cluster bootstrap for inference with only 60 clusters.
- Add staggered adoption dates and see why two-way fixed effects can be biased there.

Related notes: [practical causal inference](../../causal_inference_practical.md). Small hand-checkable case: [DiD worked example](../../causal_inference_practical.md#worked-example-difference-in-differences-small-case). Observational alternative: [causal case notebook](../notebooks/observational_causal_case.ipynb).
