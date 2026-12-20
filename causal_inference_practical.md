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
