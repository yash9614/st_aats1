# Probability Theory

## Probability Basics

**Probability** is a measure of the chance of an event happening.

- It ranges from **0** (impossible) to **1** (certain).
- It is calculated by dividing the number of favorable outcomes by the total number of possible outcomes:

$$
P(E) = \frac{\text{Number of favorable outcomes}}{\text{Total number of possible outcomes}}
$$

---

## Addition Rule

### Non-overlapping (Mutually Exclusive) Events
When events E and F cannot happen at the same time:

$$
p(E \cup F) = p(E) + p(F)
$$

### Overlapping Events
When events E and F can happen together:

$$
p(E \cup F) = p(E) + p(F) - p(E \cap F)
$$

---

## Multiplication Rule

### Independent Events ("And" Rule)
When the occurrence of one event does not affect the other:

$$
p(E \cap F) = p(E) \times p(F)
$$

### Dependent Events (Conditional Rule)
When the occurrence of one event affects the probability of the other:

$$
p(E \cap F) = p(E) \times p(F \mid E)
$$

---

## Complement Rule

The probability of the complement of event E (E not happening):

$$
p(E') = 1 - p(E)
$$

where $E'$ is the complement of event E.

---

## Conditional Probability

**Conditional probability** means finding the chance of an event happening when we already know that another related event has occurred.

$$
p(E \mid F) = \frac{p(E \cap F)}{p(F)}
$$

---

## Bayes’ Theorem

**Bayes’ Theorem** is a mathematical formula for determining conditional probability (updating the probability of an event based on new evidence).

$$
p(E \mid F) = \frac{p(F \mid E) \cdot p(E)}{p(F)}
$$

- $p(E)$: Prior probability of E
- $p(F \mid E)$: Likelihood
- $p(F)$: Total probability of F
- $p(E \mid F)$: Posterior probability of E given F

---

## Additions from *Practical Statistics for Data Scientists* (2nd ed.)

> Written in my own words. See the [chapter notes](docs/pdf_notes/practical_statistics_for_data_scientists/README.md) and [distributions.md](distributions.md).

### Law of total probability

If $F_1,\dots,F_k$ partition the sample space:

$$
p(E)=\sum_{i=1}^{k} p(E\mid F_i)\,p(F_i)
$$

This gives the denominator of Bayes' theorem: $p(F)=p(F\mid E)p(E)+p(F\mid E')p(E')$.

### Worked Bayes example (rare events)

With a prevalence of 1%, sensitivity of 99% and specificity of 95%:

$$
p(D\mid +)=\frac{0.99\times 0.01}{0.99\times 0.01+0.05\times 0.99}\approx 0.167
$$

A positive result from a good test still means only about a 17% chance of disease. For more, see [bayesian_methods.md](bayesian_methods.md).

### Random variables, expected value and variance

$$
E[X]=\sum_x x\,p(x)\quad\text{(discrete)},\qquad E[X]=\int x\,f(x)\,dx\quad\text{(continuous)}
$$

$$
\operatorname{Var}(X)=E[(X-\mu)^2]=E[X^2]-(E[X])^2
$$

**Rules:**
- $E[aX+b]=aE[X]+b$
- $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$
- $\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y)$

**Book example (EDA chapter):** a site offers a \$300 service (5% of signups take it), a \$50 one (15%), or nothing (80%). The expected value per signup is $300(0.05)+50(0.15)+0(0.80)=22.5$ dollars.

### Counting

$$
n! \qquad P(n,k)=\frac{n!}{(n-k)!}\qquad \binom{n}{k}=\frac{n!}{k!\,(n-k)!}
$$

Binomial probabilities use $\binom{n}{k}$: $P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}$.

### Independence vs mutually exclusive

- **Mutually exclusive** means $p(E\cap F)=0$: the events can't both happen.
- **Independent** means $p(E\cap F)=p(E)p(F)$: one event tells you nothing about the other.
- Two mutually exclusive events with non-zero probability are **never** independent.

### Common discrete and continuous distributions

| Distribution | When | Mean | Variance |
|--------------|------|------|----------|
| Binomial($n,p$) | Successes in $n$ trials | $np$ | $np(1-p)$ |
| Poisson($\lambda$) | Events per interval | $\lambda$ | $\lambda$ |
| Exponential($\lambda$) | Time between events | $1/\lambda$ | $1/\lambda^2$ |
| Normal($\mu,\sigma^2$) | Sums and means (CLT) | $\mu$ | $\sigma^2$ |

### Probability in data science

- **Regression to the mean** and the **hot-hand illusion**: people see patterns in randomness, which is why we test against a null model.
- **Multiple comparisons**: $P(\text{at least one false positive in } m \text{ tests})=1-(1-\alpha)^m$, which is about 0.64 for $m=20$ at $\alpha=0.05$.
- **Base rates** dominate rare-event detection. Always ask for the prior.

---

*Sources: Codebasics Probability Theory lectures; Practical Statistics for Data Scientists, 2nd ed.*

## Worked card examples for the addition and multiplication rules (round 7)

> **Round 7 addition.** The Stats notes illustrate the probability rules with coins, dice and a deck of 52 cards, but leave the card calculations unfinished. These are completed here, in my own words. Source: [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) (13-Probability Addition rule, 14- Probability Multiplication Rule). Numbers are checked by [code/25_stats_math_worked_examples.py](code/25_stats_math_worked_examples.py).

A deck has 52 cards, with 4 kings and 13 hearts; one card is the king of hearts.

**Addition, mutually exclusive.** Drawing a king or drawing a queen: $P=4/52+4/52=8/52\approx0.1538$.

**Addition, not mutually exclusive.** Drawing a king or a heart:

$$
P(K\cup H)=P(K)+P(H)-P(K\cap H)=\frac{4}{52}+\frac{13}{52}-\frac{1}{52}=\frac{16}{52}\approx0.3077 .
$$

Without subtracting the overlap, the king of hearts would be counted twice.

**Multiplication, independent.** Two coin tosses: $P(\text{heads and then tails})=0.5\times0.5=0.25$.

**Multiplication, dependent.** Draw two cards without replacement. The chance that the first is a king and the second is a queen:

$$
P(K_1\cap Q_2)=P(K_1)\,P(Q_2\mid K_1)=\frac{4}{52}\times\frac{4}{51}\approx0.00603 .
$$

The second probability changes because one card has been removed. If the first card were replaced, the draws would be independent and the probability would be $(4/52)^2\approx0.00592$.


## Round 8: conditional probability and Bayes worked problems

> **Round 8 addition.** From a closer reading of `8.0-Bayes theorem` in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats), rewritten in my own words with extra worked problems. Numbers are checked by [code/27_round8_bayes_tests_pca.py](code/27_round8_bayes_tests_pca.py).

### The bag example from the notes

A bag holds 3 red and 2 yellow balls, so $P(R)=3/5$ and $P(Y)=2/5$ on the first draw. Balls are drawn **without replacement**.

$$
P(R_1\cap Y_2)=P(R_1)\,P(Y_2\mid R_1)=\frac{3}{5}\times\frac{2}{4}=\frac{6}{20}=0.3 .
$$

Other sequences:

| Event | Calculation | Result |
|---|---|---|
| First yellow, second yellow | $(2/5)\times(1/4)$ | 0.10 |
| First yellow, second red | $(2/5)\times(3/4)$ | 0.30 |
| Second ball yellow (either first colour) | $(3/5)(2/4)+(2/5)(1/4)$ | 0.40 |

The last row uses the **law of total probability**. The probability that the second ball is yellow equals the probability that the first is yellow, which is a useful symmetry check.

### Bayes with two directions

Because $P(A\cap B)=P(A)P(B\mid A)=P(B)P(A\mid B)$,

$$
P(B\mid A)=\frac{P(B)\,P(A\mid B)}{P(A)},\qquad P(A)=P(A\mid B)P(B)+P(A\mid B^c)P(B^c).
$$

### Worked problem 1: defective parts from two machines

Machine A makes 60% of parts with a 1% defect rate. Machine B makes 40% with a 2% defect rate. A part is defective. What is the probability it came from A?

$$
P(D)=0.6\times0.01+0.4\times0.02=0.006+0.008=0.014,
$$

$$
P(A\mid D)=\frac{0.006}{0.014}\approx0.429,\qquad P(B\mid D)=\frac{0.008}{0.014}\approx0.571 .
$$

Although A makes more parts, a defective part is more likely to come from B, because B's defect rate is twice as high.

### Worked problem 2: a medical test

A disease affects 1% of people. A test has 99% sensitivity and 95% specificity. Given a positive result:

$$
P(+)=0.01\times0.99+0.99\times0.05=0.0099+0.0495=0.0594,
$$

$$
P(\text{disease}\mid +)=\frac{0.0099}{0.0594}\approx0.167 .
$$

Only about 1 in 6 positives are true cases, because false positives from the large healthy group swamp the true positives. A natural-frequency view of 10,000 people: 100 are ill and about 99 test positive; 9,900 are healthy and about 495 test positive; $99/(99+495)\approx0.167$.

### Worked problem 3: Bayes in a model (house price)

The notes write Bayes for a dataset where the target is price $y$ and the features are size, number of rooms and location:

$$
P(y\mid x_1,x_2,x_3)=\frac{P(y)\,P(x_1,x_2,x_3\mid y)}{P(x_1,x_2,x_3)} .
$$

In words: posterior = prior $\times$ likelihood / evidence. The naive Bayes classifier uses the same formula and assumes the features are conditionally independent given $y$; see [bayesian_methods.md](bayesian_methods.md).

```mermaid
flowchart TD
    A[Need P of cause given evidence] --> B[List the possible causes and their priors]
    B --> C[Write the likelihood of the evidence under each cause]
    C --> D[Compute total probability of the evidence by summing prior x likelihood]
    D --> E[Posterior = prior x likelihood / total]
    E --> F[Check the posteriors over all causes sum to 1]
```

### Common mistakes

- Swapping $P(A\mid B)$ and $P(B\mid A)$.
- Ignoring the base rate (prior), which matters most when the event is rare.
- Forgetting to include all ways the evidence can occur in $P(A)$.
- Treating draws without replacement as independent.

### Interview-style Q&A

1. **State Bayes' theorem.** $P(B\mid A)=P(B)P(A\mid B)/P(A)$.
2. **What are prior, likelihood and posterior?** Prior is the belief before evidence, likelihood is how probable the evidence is given the cause, posterior is the updated belief.
3. **Why can a very accurate test give mostly false positives?** When the condition is rare, even a small false-positive rate applies to a large healthy group.
4. **Independent vs dependent events?** Independent: $P(A\mid B)=P(A)$. Dependent: knowing one changes the other, as in sampling without replacement.

