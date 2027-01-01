# Practical Causal Inference for Data Scientists

A practical guide focused on what industry DS roles actually need. Not a full textbook — just the concepts that come up in interviews and real work.

## Why randomization works

Randomization balances both **observed and unobserved** confounders in expectation. That is why a well-run A/B test gives a causal estimate of the treatment effect, while most observational analyses do not.

## Confounding

A confounder is a variable that influences both the treatment and the outcome.

**Example:** People who exercise more also tend to eat better. If you only compare exercise vs heart disease without accounting for diet, you overstate the benefit of exercise.

**Key rule:** Controlling for a confounder is usually helpful. Controlling for a collider or a post-treatment variable can create bias.

## Directed Acyclic Graphs (DAGs) — basic intuition

- An arrow A → B means A causes B.
- A **confounder** has arrows into both treatment and outcome.
- A **collider** has arrows from both treatment and outcome pointing into it. Conditioning on a collider opens a biasing path.
- A **mediator** lies on the causal path from treatment to outcome. Controlling for it estimates a different effect (direct vs total).

You do not need to be a DAG expert, but you should be able to say: “I would not control for post-treatment variables or colliders without a clear reason.”

## Common observational methods (when you cannot randomize)

| Method | What it does | Main assumption | Typical use |
|--------|--------------|-----------------|-------------|
| Difference-in-Differences (DiD) | Compares change over time in treated vs control groups | Parallel trends | Policy changes, staggered product rollouts |
| Propensity score matching / weighting | Balances observed covariates between treated and control | No unobserved confounding | Marketing campaigns, medical treatments |
| Regression discontinuity (RDD) | Uses a sharp cutoff for treatment assignment | Continuity of potential outcomes around the cutoff | Eligibility thresholds (credit limits, scholarships) |
| Instrumental variables | Uses an instrument that affects treatment but not the outcome except through treatment | Exclusion restriction | Natural experiments |

**Worked numbers:** [difference-in-differences, small case](#worked-example-difference-in-differences-small-case) and [propensity score matching and IPW, small case](#worked-example-propensity-score-matching-and-ipw-small-case), both checked by [code/34](code/34_round11_worked_examples.py). Choosing between methods: [causal method decision flow](VISUAL_DIAGRAMS_GUIDE.md#8-choosing-a-causal-method-for-observational-data).

## Selection bias

People who choose a treatment are often systematically different from those who do not.

**Classic example:** Users who opt into a premium feature already have higher engagement. Comparing them directly to non-users overstates the feature’s impact.

## Practical advice for DS interviews and work

- Always ask: “Could there be confounding?”
- Prefer randomized experiments when possible.
- For observational data, clearly state the assumptions you are making.
- Never claim causality from a simple correlation or from a regression that only controls for a few variables without thinking about the data-generating process.
- When presenting observational results, use language like “associated with” rather than “causes” unless the design supports it.

## Interview prompts this prepares you for

- “How would you estimate the effect of a feature that was not A/B tested?”
- “What is the difference between correlation and causation?”
- “Give an example of Simpson’s paradox or selection bias.”
- “Why is randomization better than matching on observed variables?”
- “What is a confounder vs a collider?”

---

*Recommended further reading: The Effect by Nick Huntington-Klein (free online) or Causal Inference for the Brave and True.*

*Related in this repo: [ab_testing.md](ab_testing.md), [production_experimentation.md](production_experimentation.md), [statistics_pitfalls.md](statistics_pitfalls.md)*


## Worked example: difference-in-differences, small case

Six stores, three of which adopted a new layout between the two periods. Weekly revenue:

| Store | Group | Before | After | Change |
|---|---|---|---|---|
| C1 | comparison | 20 | 23 | +3 |
| C2 | comparison | 24 | 25 | +1 |
| C3 | comparison | 22 | 24 | +2 |
| T1 | treated | 26 | 34 | +8 |
| T2 | treated | 30 | 36 | +6 |
| T3 | treated | 28 | 35 | +7 |

**Step 1: group means.**

| Group | Before | After | Change |
|---|---|---|---|
| Comparison | 22 | 24 | +2 |
| Treated | 28 | 35 | +7 |

**Step 2: difference of changes.**

$$
\widehat{\text{DiD}} = (35 - 28) - (24 - 22) = 7 - 2 = 5
$$

**Step 3: compare with naive estimates.** The after-only difference is $35 - 24 = 11$, which mostly reflects that treated stores started higher (28 vs 22). The treated stores' own change is $+7$, which includes the $+2$ that comparison stores gained anyway.

**Step 4: regression form.** On the long data (one row per store and period), fit

$$
y = \beta_0 + \beta_1 \,\text{treated} + \beta_2 \,\text{after} + \beta_3 \,(\text{treated} \times \text{after}) + \varepsilon
$$

The interaction coefficient $\beta_3$ is the DiD estimate. Here $\beta_0 = 22$, $\beta_1 = 6$, $\beta_2 = 2$ and $\beta_3 = 5$.

**Step 5: uncertainty.** Regress each store's change on the treated indicator. The estimate is 5.000 with SE 0.816, 95% CI [2.733, 7.267], p = 0.0036 on 4 degrees of freedom. With only six stores this interval is illustrative; real panels use many more units and cluster standard errors by unit.

**Reading.** The layout is associated with about 5 extra units of revenue per store, **if** treated and comparison stores would have changed by the same amount without it (parallel trends). With one pre-period you cannot check that assumption well; see the event study in [Project 4](projects/04_causal_diff_in_diff/README.md), where the assumption fails.

Code: [code/34_round11_worked_examples.py](code/34_round11_worked_examples.py), section 1. Full case: [Project 4](projects/04_causal_diff_in_diff/README.md) and the [observational causal notebook](projects/notebooks/observational_causal_case.ipynb).

## Worked example: propensity score matching and IPW, small case

Ten customers, one covariate $x$ (for example prior activity), treatment indicator and outcome $y$:

| Customer | $x$ | Treated | $y$ |
|---|---|---|---|
| A | 1 | 0 | 10 |
| B | 2 | 0 | 12 |
| C | 3 | 0 | 13 |
| D | 4 | 0 | 15 |
| E | 5 | 0 | 18 |
| F | 2 | 1 | 15 |
| G | 3 | 1 | 17 |
| H | 4 | 1 | 18 |
| I | 5 | 1 | 21 |
| J | 6 | 1 | 22 |

**Naive comparison.** Treated mean $18.6$, control mean $13.6$, difference $5.0$. Treated customers have higher $x$ on average (4.0 vs 3.0), and $y$ rises with $x$, so the naive difference mixes the treatment with the covariate.

**Matching on $x$ (nearest neighbour, with replacement).**

| Treated | Match | $y$ treated | $y$ match | Difference |
|---|---|---|---|---|
| F | B | 15 | 12 | 3 |
| G | C | 17 | 13 | 4 |
| H | D | 18 | 15 | 3 |
| I | E | 21 | 18 | 3 |
| J | E | 22 | 18 | 4 |

Matching estimate (effect on the treated, ATT) $= (3 + 4 + 3 + 3 + 4)/5 = 3.4$. J has no control with $x = 6$, so it is matched to E, the closest available.

**Propensity scores.** A logistic regression of treatment on $x$ gives scores from 0.231 (A) to 0.769 (J). Customers with the same $x$ get the same score, so here matching on the score is the same as matching on $x$.

**Inverse probability weighting for the ATT.** Treated customers get weight 1; controls get weight $e(x)/(1 - e(x))$, which upweights controls who look like treated customers:

| Control | A | B | C | D | E |
|---|---|---|---|---|---|
| Weight | 0.301 | 0.486 | 0.786 | 1.272 | 2.056 |

The weighted control mean is 15.333, so the IPW ATT is $18.6 - 15.333 = 3.267$. After weighting, the mean $x$ is 4.000 for treated and 3.876 for controls, so balance improves. The IPW estimate of the average effect over everyone (ATE, normalized weights) is 3.363.

**Reading.** All three adjustments give about 3.3–3.4, below the naive 5.0. They rely on $x$ capturing the confounding; an unmeasured confounder would still bias them.

Code: [code/34_round11_worked_examples.py](code/34_round11_worked_examples.py), section 2. Larger simulated case: [observational causal notebook](projects/notebooks/observational_causal_case.ipynb).
