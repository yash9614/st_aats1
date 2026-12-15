# Bayesian Methods for Data Science

> Topic guide added from *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck), written in my own words. Chapter notes are in [docs/pdf_notes/practical_statistics_for_data_scientists/](docs/pdf_notes/practical_statistics_for_data_scientists/README.md). The book uses Bayesian ideas in **naive Bayes** (Ch 5) and **Thompson-sampling bandits** (Ch 3). This guide connects those to Bayes' theorem in [probability_theory.md](probability_theory.md). The Beta–Binomial section is a short standard supplement. Code: [code/06_power_sample_size_bandit.py](code/06_power_sample_size_bandit.py), [code/08_classification_metrics.py](code/08_classification_metrics.py).

## Bayes' theorem as updating

$$
\underbrace{P(\theta\mid \text{data})}_{\text{posterior}} \;\propto\; \underbrace{P(\text{data}\mid\theta)}_{\text{likelihood}}\;\underbrace{P(\theta)}_{\text{prior}}
$$

| | Frequentist | Bayesian |
|-|-------------|----------|
| Parameter | Fixed, unknown | Random variable with a distribution |
| Output | Point estimate, CI, p-value | Posterior distribution, credible interval |
| Statement | "95% of such intervals contain $\theta$" | "$P(\theta \in [a,b]\mid \text{data}) = 0.95$" |
| Prior knowledge | Not used formally | Encoded in the prior |

## Worked example: rare-event test (base-rate fallacy)

A disease has a prevalence of 1%. The test has sensitivity 99% and specificity 95%.

$$
P(D\mid +)=\frac{0.99\times0.01}{0.99\times0.01+0.05\times0.99}=\frac{0.0099}{0.0594}\approx 0.167
$$

Even with an accurate test, a positive result means only about a 17% chance of disease. The low prior dominates. ([concepts_notes.md](concepts_notes.md) has a similar detector example.)

## Beta–Binomial model for conversion rates

- Prior $p \sim \text{Beta}(\alpha,\beta)$. After observing $s$ successes and $f$ failures, the posterior is $p\mid\text{data} \sim \text{Beta}(\alpha+s,\ \beta+f)$.
- The posterior mean is $\dfrac{\alpha+s}{\alpha+\beta+s+f}$, which shrinks small-sample rates toward the prior.
- **Bayesian A/B test:** sample from both posteriors and estimate $P(p_B > p_A)$ as the share of draws in which B wins.

```python
import numpy as np
rng = np.random.default_rng(0)
a = rng.beta(1 + 200, 1 + 23739 - 200, 100_000)   # control
b = rng.beta(1 + 182, 1 + 22588 - 182, 100_000)   # treatment
print("P(B > A) =", (b > a).mean())
```

## Thompson sampling (book Ch 3)

1. Keep a Beta posterior for each arm.
2. For each new visitor, draw one value from each posterior and show the arm with the largest draw.
3. Update that arm's posterior with the observed reward.

This balances **exploration** (uncertain arms sometimes produce large draws) with **exploitation**. In [code/06](code/06_power_sample_size_bandit.py), the best arm (7% conversion) received about 95% of 20,000 pulls.

## Naive Bayes classifier (book Ch 5)

$$
P(Y=k\mid x_1..x_p) = \frac{P(Y=k)\prod_j P(x_j\mid Y=k)}{\sum_{k'}P(Y=k')\prod_j P(x_j\mid Y=k')}
$$

- The prior is the class frequency, and the likelihoods are per-feature conditional probabilities.
- Use Laplace (add-one) smoothing so that an unseen category doesn't zero out the product.
- Treat the probabilities as rankings rather than calibrated values.

```mermaid
flowchart LR
    PR[Prior belief] --> U((Bayes update))
    L[Likelihood of new data] --> U
    U --> PO[Posterior]
    PO -->|becomes next prior| U
    PO --> D[Decisions: credible interval, P B beats A, bandit allocation]
```


## Naive Bayes variants (round 2)

> Source: [Nrish_Karik_SataDience/ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML): `1.0-Naive Bayes Classifier Indepth Intuition`, `2.0-Variants of Naive Bayes`, `3.0-Naive Bayes Implementation`, and [Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) `8.0-Bayes theorem`. In my own words.

| Variant | Feature type | Likelihood $P(x_j\mid y)$ | Typical use |
|---------|--------------|------------------------------|-------------|
| **Bernoulli NB** | Binary (0/1) features | Bernoulli | Yes/no attributes, binary bag-of-words |
| **Multinomial NB** | Counts or frequencies | Multinomial | Text classification (spam) with bag-of-words or TF-IDF |
| **Gaussian NB** | Continuous features | Normal, with a per-class mean and variance | Measurements such as height, weight, the iris dataset |

$$
\hat y=\arg\max_k\ P(y=k)\prod_{j}P(x_j\mid y=k)
$$

Work in log space, $\sum_j\log P(x_j\mid y)$, to avoid numerical underflow.

```python
from sklearn.naive_bayes import GaussianNB, MultinomialNB, BernoulliNB
from sklearn.datasets import load_iris
X, y = load_iris(return_X_y=True)
print(GaussianNB().fit(X, y).score(X, y))   # ~0.96 on training data
```
