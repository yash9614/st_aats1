# Bayesian Intuition for Data Scientists

Practical notes that go beyond the basic Beta-Binomial A/B test coverage already in the repo.

## Prior, Likelihood, Posterior

$$
\text{Posterior} \propto \text{Likelihood} \times \text{Prior}
$$

- **Prior:** What you believe before seeing the data.
- **Likelihood:** How well the data is explained by different parameter values.
- **Posterior:** Updated belief after seeing the data.

## When Bayesian methods are useful

- Small sample sizes (prior regularizes estimates)
- Hierarchical data (partial pooling)
- Sequential updating (new data arrives over time)
- When you want full uncertainty quantification (posterior distribution, not just a point estimate)
- Decision-making under uncertainty (expected value of actions)

## Credible intervals vs confidence intervals

- **Credible interval (Bayesian):** There is a 95% probability that the parameter lies in this interval, given the data and prior.
- **Confidence interval (Frequentist):** If we repeated the experiment many times, 95% of the intervals would contain the true parameter.

Many practitioners find the Bayesian interpretation more intuitive, but the two can give similar results with weak priors and large samples.

## Hierarchical models

Especially useful when you have many groups with different amounts of data.

Example: Estimating conversion rates for hundreds of ad creatives. Groups with little data borrow strength from the overall average.

## MCMC basics

Markov Chain Monte Carlo is the computational method used to sample from complex posteriors when analytical solutions are not available.

In practice you usually use libraries (PyMC, Stan, Turing) rather than writing MCMC yourself.

## Common interview questions

- “What is the difference between a prior and a posterior?”
- “When would you prefer a Bayesian approach over a frequentist one?”
- “Explain a credible interval to a non-technical stakeholder.”
- “How does hierarchical modeling help with sparse data?”

---

*The existing [bayesian_methods.md](bayesian_methods.md) covers Beta-Binomial and Thompson sampling. This file adds the broader intuition.*
