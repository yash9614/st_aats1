# GLMs and Advanced Regression Notes

Practical coverage of models beyond ordinary least squares that appear in industry work and interviews.

## Generalized Linear Models (GLMs)

GLMs extend linear regression to non-normal responses via a link function.

| Response | Distribution | Canonical link | Example use |
|----------|--------------|----------------|-------------|
| Continuous | Gaussian | Identity | Ordinary linear regression |
| Binary | Binomial | Logit | Logistic regression |
| Count | Poisson | Log | Number of events, page views |
| Count (overdispersed) | Negative Binomial | Log | Insurance claims, website visits |

**Key idea:** The linear predictor is linked to the *mean* of the distribution, not necessarily to the raw response.

## Poisson and Negative Binomial regression

- Use for non-negative count data.
- Poisson assumes mean = variance. Real count data often shows overdispersion (variance > mean).
- Negative binomial adds a dispersion parameter and is more flexible.

## Zero-inflated models

Useful when there are more zeros than a standard Poisson or negative binomial would predict (e.g., number of purchases, number of defects).

A zero-inflated model combines:
1. A binary process (“will this observation be a structural zero?”)
2. A count process for the non-zero observations

## Mixed-effects / hierarchical models

Used when observations are grouped (students within schools, users within countries, repeated measures on the same person).

- **Fixed effects:** overall average relationship
- **Random effects:** group-specific deviations

These models allow partial pooling — groups with little data borrow strength from the overall average.

## Survival analysis (brief)

Used when the outcome is “time until an event” and some observations are censored (the event has not happened yet by the end of the study).

- **Kaplan-Meier:** non-parametric survival curve
- **Cox proportional hazards:** semi-parametric regression for survival data

## Information criteria

- **AIC** and **BIC** compare models.
- Lower is better.
- BIC penalizes complexity more heavily than AIC.

## When to go beyond OLS

- Binary outcome → logistic regression
- Count outcome → Poisson or negative binomial
- Grouped / hierarchical data → mixed-effects models
- Time-to-event with censoring → survival models
- Non-linear relationships → GAMs, splines, or tree-based models

## Interview tip

Be ready to explain:
- Why you chose a particular model
- What assumption it makes about the response distribution
- What you would do if that assumption is violated

---

*Related: [regression_correlation.md](regression_correlation.md), [model_evaluation_metrics.md](model_evaluation_metrics.md), [bayesian_intuition.md](bayesian_intuition.md)*
