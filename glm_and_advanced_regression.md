# GLMs and Advanced Regression Notes

Practical coverage of models beyond ordinary least squares that appear in industry work and interviews.

## Generalized Linear Models (GLMs)

GLMs extend linear regression to non-normal responses via a link function.

| Response | Distribution | Link | Example |
|----------|--------------|------|---------|
| Continuous | Gaussian | Identity | Ordinary regression |
| Binary | Binomial | Logit | Logistic regression |
| Count | Poisson | Log | Number of events |
| Count (overdispersed) | Negative Binomial | Log | Claims, website visits |

**Key idea:** The linear predictor is linked to the mean of the distribution, not necessarily to the response itself.

## Poisson and Negative Binomial regression

- Use for count data.
- Poisson assumes mean = variance. Real data often has overdispersion (variance > mean).
- Negative binomial is more flexible for overdispersed counts.

## Zero-inflated models

When you have more zeros than a Poisson or negative binomial would predict (e.g., number of purchases, number of defects).

Zero-inflated models combine a binary process (“will this observation be zero?”) with a count process.

## Mixed-effects / hierarchical models

Used when observations are grouped (students within schools, users within countries, repeated measures on the same person).

- Fixed effects: overall average relationship
- Random effects: group-specific deviations

Useful for partial pooling and accounting for clustering.

## Survival analysis (brief)

Used when the outcome is “time until an event” and some observations are censored (the event has not happened yet).

- Kaplan-Meier: non-parametric survival curve
- Cox proportional hazards: semi-parametric regression for survival data

## Information criteria

- **AIC** and **BIC** are used for model comparison.
- Lower is better.
- BIC penalizes complexity more than AIC.

## When to go beyond OLS

- Binary outcome → logistic
- Count outcome → Poisson or negative binomial
- Grouped / hierarchical data → mixed effects
- Time-to-event with censoring → survival models
- Non-linear relationships → GAMs, splines, or trees

---

*Interview tip: Be ready to explain why you chose a particular model and what assumption it makes about the response distribution.*
