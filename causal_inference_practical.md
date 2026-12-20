# Practical Causal Inference for Data Scientists

A practical guide focused on what industry DS roles actually need. Not a full textbook — just the concepts that come up in interviews and real work.

## Why randomization works

Randomization balances both **observed and unobserved** confounders in expectation. That is why a well-run A/B test gives a causal estimate of the treatment effect, while most observational analyses do not.

## Confounding

A confounder is a variable that influences both the treatment and the outcome.

Example: People who exercise more also eat better. If you only look at exercise vs heart disease, you overstate the benefit of exercise because diet is a confounder.

**Key rule:** Controlling for a confounder is good. Controlling for a collider or a mediator can create bias.

## Directed Acyclic Graphs (DAGs) — basic intuition

- Arrow from A → B means A causes B.
- A confounder has arrows into both treatment and outcome.
- A collider has arrows from both treatment and outcome into it. Conditioning on a collider opens a biasing path.

You do not need to be a DAG expert, but you should be able to say: “I would not control for post-treatment variables or colliders.”

## Common observational methods (when you cannot randomize)

| Method | What it does | Main assumption | Typical use |
|--------|--------------|-----------------|-------------|
| Difference-in-Differences (DiD) | Compares change over time in treated vs control groups | Parallel trends | Policy changes, product launches that affect some users |
| Propensity score matching / weighting | Balances observed covariates between treated and control | No unobserved confounding (selection on observables) | Marketing campaigns, medical treatments |
| Regression discontinuity (RDD) | Uses a sharp cutoff for treatment | Continuity around the cutoff | Scholarship eligibility, credit limits |
| Instrumental variables | Uses an instrument that affects treatment but not outcome except through treatment | Exclusion restriction | When you have a natural experiment |

## Selection bias

People who choose a treatment are often systematically different from those who do not.

Classic example: Users who opt into a premium feature already have higher engagement. Comparing them to non-users overstates the feature’s impact.

## Practical advice for DS interviews

- Always ask: “Could there be confounding?”
- Prefer randomized experiments when possible.
- For observational data, state your assumptions clearly.
- Never claim causality from a simple correlation or from a model that only controls for a few variables without thinking about the data-generating process.

## Interview prompts this prepares you for

- “How would you estimate the effect of a feature that was not A/B tested?”
- “What is the difference between correlation and causation?”
- “Give an example of Simpson’s paradox or selection bias.”
- “Why is randomization better than matching on observed variables?”

---

*Recommended further reading: The Effect by Nick Huntington-Klein (free online) or Causal Inference for the Brave and True.*
