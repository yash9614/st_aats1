# Statistics Interview Questions, Round 5

> **Round 5 addition.** 123 new statistics interview questions with answers, grouped by topic and difficulty (basic, intermediate, advanced). Each question is tagged with its style: conceptual, compare, scenario, interpret, numerical, true/false or coding. The main source is *Practical Statistics for Data Scientists*, 2nd ed.; the rest are standard statistics interview topics that fit this repo. Answers are my own wording.
>
> Earlier banks: [conceptual](statistics_interview_questions.md), [Codebasics](codebasics_statistics_interview_questions.md), [PSDS 50](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md), [extended 45](interview_qa_extended.md), [Complete Statistics 38](interview_qa_complete_statistics.md), [book round 4 (80)](interview_qa_book_round4.md), [coding-style](practical_interview_questions.md). The round-5 questions were checked against all of them.
>
> Numerical answers can be reproduced with [code/23_round5_answer_checks.py](code/23_round5_answer_checks.py).

## Contents

- [Probability and counting](#probability-and-counting) (16): [Basic](#probability-and-counting-basic), [Intermediate](#probability-and-counting-intermediate), [Advanced](#probability-and-counting-advanced)
- [Random variables and distributions](#random-variables-and-distributions) (17): [Basic](#random-variables-and-distributions-basic), [Intermediate](#random-variables-and-distributions-intermediate), [Advanced](#random-variables-and-distributions-advanced)
- [Descriptive statistics](#descriptive-statistics) (11): [Basic](#descriptive-statistics-basic), [Intermediate](#descriptive-statistics-intermediate), [Advanced](#descriptive-statistics-advanced)
- [Sampling and estimation](#sampling-and-estimation) (15): [Basic](#sampling-and-estimation-basic), [Intermediate](#sampling-and-estimation-intermediate), [Advanced](#sampling-and-estimation-advanced)
- [Hypothesis testing](#hypothesis-testing) (17): [Basic](#hypothesis-testing-basic), [Intermediate](#hypothesis-testing-intermediate), [Advanced](#hypothesis-testing-advanced)
- [Experiments and A/B testing](#experiments-and-ab-testing) (10): [Basic](#experiments-and-ab-testing-basic), [Intermediate](#experiments-and-ab-testing-intermediate), [Advanced](#experiments-and-ab-testing-advanced)
- [Regression and correlation](#regression-and-correlation) (13): [Basic](#regression-and-correlation-basic), [Intermediate](#regression-and-correlation-intermediate), [Advanced](#regression-and-correlation-advanced)
- [Bayesian statistics](#bayesian-statistics) (8): [Basic](#bayesian-statistics-basic), [Intermediate](#bayesian-statistics-intermediate), [Advanced](#bayesian-statistics-advanced)
- [Time series and ML-adjacent statistics](#time-series-and-ml-adjacent-statistics) (8): [Basic](#time-series-and-ml-adjacent-statistics-basic), [Intermediate](#time-series-and-ml-adjacent-statistics-intermediate), [Advanced](#time-series-and-ml-adjacent-statistics-advanced)
- [Python and coding-style statistics](#python-and-coding-style-statistics) (8): [Intermediate](#python-and-coding-style-statistics-intermediate), [Advanced](#python-and-coding-style-statistics-advanced)
- [Flashcards](#flashcards) (70)
- [Counts](#counts)

## Probability and counting

### Probability and counting: Basic

1. **[Conceptual] What is the complement rule, and when is it the easiest way to compute a probability?** $P(A^c)=1-P(A)$. It is easiest for 'at least one' questions: compute 1 minus the probability that none occur. For example, the chance of at least one six in two dice rolls is $1-(5/6)^2\approx0.3056$.
2. **[Compare] Mutually exclusive vs independent events: can events be both?** Mutually exclusive events cannot happen together, so $P(A\cap B)=0$. Independent events carry no information about each other, so $P(A\cap B)=P(A)P(B)$. If both events have positive probability, they cannot be both: if one happens, the other certainly did not, which is information.
3. **[Conceptual] Define conditional probability and write the multiplication rule.** $P(A\mid B)=P(A\cap B)/P(B)$, the probability of A when B is known to have happened. Rearranged, $P(A\cap B)=P(B)\,P(A\mid B)$.
4. **[Numerical] $P(A)=0.5$, $P(B)=0.4$ and $P(A\cap B)=0.2$. Find $P(A\cup B)$ and say whether A and B are independent.** $P(A\cup B)=0.5+0.4-0.2=0.7$. Check independence: $P(A)P(B)=0.5\times0.4=0.2=P(A\cap B)$, so A and B **are** independent.
5. **[Conceptual] What is the law of total probability?** Split the sample space into disjoint cases $B_1,\dots,B_k$. Then $P(A)=\sum_i P(A\mid B_i)P(B_i)$. It is the denominator in Bayes' theorem.
6. **[True/False] True or false: if $P(A\mid B)=P(B\mid A)$, then $P(A)=P(B)$.** True when both conditional probabilities are defined and $P(A),P(B)>0$. By Bayes, $P(A\mid B)/P(B\mid A)=P(A)/P(B)$, so equality of the conditionals means $P(A)=P(B)$. The common mistake is to treat $P(A\mid B)$ and $P(B\mid A)$ as the same thing in general; they are equal only in this special case.
7. **[True/False] True or false: in a stratified random sample, every individual has the same probability of being selected.** True only if the sampling fraction is the same in every stratum (proportional allocation). With disproportionate allocation, such as oversampling a small stratum, selection probabilities differ, and weights are used in the analysis so estimates stay representative.

### Probability and counting: Intermediate

8. **[Numerical] A disease affects 1% of people. A test has 99% sensitivity and 95% specificity. Given a positive result, what is the probability of having the disease?** By Bayes: $P(D\mid+)=\dfrac{0.99\times0.01}{0.99\times0.01+0.05\times0.99}=\dfrac{0.0099}{0.0099+0.0495}=0.1667$. Only about 1 in 6 positives is a true case, because false positives from the large healthy group outnumber true positives.
9. **[Scenario] A stakeholder says: 'The test is 99% accurate, so a positive result means the person is almost certainly sick.' How do you respond?** Accuracy on its own ignores the base rate. With a rare condition, even a small false-positive rate applied to the many healthy people produces many false positives. Compute the positive predictive value with Bayes' theorem, as in the previous question, where it is about 17%.
10. **[Numerical] In the birthday problem, what is the probability that at least two of 23 people share a birthday (ignoring leap years)?** $1-\prod_{i=0}^{22}\frac{365-i}{365}\approx0.507$. It passes 50% at 23 people because the number of *pairs* grows with $\binom{n}{2}$, much faster than $n$.
11. **[Conceptual] Explain the Monty Hall problem and the winning strategy.** You pick one of three doors, one of which hides a prize. The host, who knows where the prize is, opens another door showing no prize. Switching to the remaining door wins with probability $2/3$; staying wins with $1/3$. Your first pick is right only $1/3$ of the time, and when it is wrong the remaining unopened door must hold the prize.
12. **[Numerical] A family has two children, and at least one is a boy. What is the probability both are boys? Assume each child is a boy or a girl with equal probability, independently.** The equally likely outcomes are BB, BG, GB, GG. Conditioning on 'at least one boy' leaves BB, BG, GB, so $P(\text{both boys})=1/3$. The answer depends on how the information was obtained; 'the older one is a boy' gives $1/2$.
13. **[Compare] Permutations vs combinations: when do you use each?** Permutations count ordered arrangements, $P(n,k)=n!/(n-k)!$. Combinations count unordered selections, $\binom{n}{k}=n!/(k!(n-k)!)$. Use permutations when order matters (rankings, passwords) and combinations when it doesn't (choosing a committee, lottery numbers).

### Probability and counting: Advanced

14. **[Conceptual] What is the prosecutor's fallacy?** Confusing $P(\text{evidence}\mid\text{innocent})$ with $P(\text{innocent}\mid\text{evidence})$. A match that is rare among innocent people can still leave a high probability of innocence if there are millions of possible suspects.
15. **[Conceptual] State the law of total expectation (tower property) and give a use.** $E[X]=E[E[X\mid Y]]$. It lets you compute an overall average by averaging conditional averages, for example overall revenue = sum over segments of (segment mean × segment share).
16. **[Conceptual] What does the law of total variance say?** $\text{Var}(X)=E[\text{Var}(X\mid Y)]+\text{Var}(E[X\mid Y])$: total variance = average within-group variance + variance of the group means. It explains ANOVA's split into within- and between-group variation.

## Random variables and distributions

### Random variables and distributions: Basic

17. **[Conceptual] What is a random variable, and what is the difference between discrete and continuous ones?** A random variable assigns a number to each outcome of a random process. Discrete ones take countable values (counts) and are described by a PMF. Continuous ones take values in intervals and are described by a PDF, where probabilities are areas.
18. **[Numerical] Find the expected value and variance of a fair six-sided die.** $E[X]=(1+2+3+4+5+6)/6=3.5$. $E[X^2]=(1+4+9+16+25+36)/6=15.1667$, so $\text{Var}(X)=15.1667-3.5^2\approx2.9167$.
19. **[Conceptual] Give the rules for $E[aX+b]$ and $\text{Var}(aX+b)$.** $E[aX+b]=aE[X]+b$ and $\text{Var}(aX+b)=a^2\text{Var}(X)$. Adding a constant shifts the mean but doesn't change the spread; scaling multiplies the variance by the square.
20. **[Numerical] $\text{Var}(X)=4$. What is $\text{Var}(2X+3)$?** $2^2\times4=16$.
21. **[Compare] PDF vs CDF: which one gives $P(X\le x)$ directly?** The CDF, $F(x)=P(X\le x)$. The PDF must be integrated up to $x$ to get the same probability, and the PDF is the derivative of the CDF.

### Random variables and distributions: Intermediate

22. **[Numerical] Compute $P(X=5)$ for $X\sim\text{Binomial}(10,0.5)$.** $\binom{10}{5}/2^{10}=252/1024\approx0.2461$.
23. **[Conceptual] What is the geometric distribution, and what are its mean and variance (trials until first success)?** It counts the number of independent trials with success probability $p$ until the first success. Mean $1/p$, variance $(1-p)/p^2$. With $p=0.2$, the mean is 5 trials and $P(\text{first success on trial }3)=0.8^2\times0.2=0.128$.
24. **[Compare] Binomial vs hypergeometric distribution?** Both count successes in draws. Binomial assumes each draw has the same success probability (sampling with replacement, or from a very large population). Hypergeometric samples *without* replacement from a finite population, so the probability changes after each draw.
25. **[Numerical] A box has 50 items, 5 of them defective. You draw 10 without replacement. What is the probability of exactly 2 defectives?** Hypergeometric: $\binom{5}{2}\binom{45}{8}/\binom{50}{10}\approx0.2098$.
26. **[Numerical] For a normal variable, what is $P(X>\mu+1.5\sigma)$?** $1-\Phi(1.5)\approx0.0668$.
27. **[Numerical] Which z-value is the 90th percentile of the standard normal?** $z=\Phi^{-1}(0.9)\approx1.28$.
28. **[Conceptual] If $X\sim\text{Poisson}(2)$ and $Y\sim\text{Poisson}(3)$ are independent, what is the distribution of $X+Y$, and $P(X+Y=0)$?** Poisson(5), because independent Poisson variables add their rates. $P(X+Y=0)=e^{-5}\approx0.0067$.
29. **[Conceptual] What is the negative binomial distribution used for?** It counts the number of trials until a fixed number $r$ of successes, or equivalently models counts that are more variable than Poisson (overdispersed counts), where the variance exceeds the mean.

### Random variables and distributions: Advanced

30. **[Conceptual] What is a moment-generating function, and why is it useful?** $M_X(t)=E[e^{tX}]$. Its derivatives at 0 give the moments, and it identifies a distribution uniquely. It makes it easy to find the distribution of sums of independent variables, because MGFs multiply.
31. **[Conceptual] What is the difference between convergence in probability and convergence in distribution?** Convergence in probability: $X_n$ gets close to a specific random variable or constant (the law of large numbers: $\bar X_n\to\mu$). Convergence in distribution: the CDF of $X_n$ approaches that of a limiting distribution (the CLT: $\sqrt n(\bar X_n-\mu)\to N(0,\sigma^2)$).
32. **[Compare] Law of large numbers vs central limit theorem?** The LLN says the sample mean converges to the population mean as $n$ grows. The CLT describes *how* it fluctuates around that mean: approximately normal with SD $\sigma/\sqrt n$.
33. **[Conceptual] What is the delta method used for?** To approximate the distribution of a smooth function of an estimator. If $\sqrt n(\hat\theta-\theta)\to N(0,\sigma^2)$, then $\sqrt n(g(\hat\theta)-g(\theta))\to N(0,[g'(\theta)]^2\sigma^2)$. It gives SEs for ratios, logs and other transformations.

## Descriptive statistics

### Descriptive statistics: Basic

34. **[Numerical] For 4, 8, 6, 5, 3, 7, 9, compute the mean, median, sample variance and sample SD.** Mean $=42/7=6$; median $=6$. Sample variance $=28/6\approx4.6667$; sample SD $\approx2.160$.
35. **[Conceptual] What is the mode, and can a dataset have more than one?** The most frequent value. Yes: two modes make it bimodal, more make it multimodal. For continuous data the mode is the peak of the density.
36. **[Compare] Geometric mean vs arithmetic mean: when is the geometric mean appropriate?** The geometric mean, $\left(\prod x_i\right)^{1/n}$, suits ratios and growth rates, such as investment returns or population growth. It is always ≤ the arithmetic mean for positive values. For 1, 2, 4, 8 it is $(64)^{1/4}\approx2.828$, while the arithmetic mean is 3.75.
37. **[Numerical] You drive to a town at 40 km/h and back at 60 km/h. What is your average speed?** The harmonic mean: $2/(1/40+1/60)=48$ km/h, not 50, because you spend more time at the slower speed.
38. **[True/False] True or false: the median is always between the minimum and the maximum, and so is the mean.** True. Both are weighted or positional summaries within the data range. The mean can be close to an extreme if outliers pull it, but it cannot go outside the range.

### Descriptive statistics: Intermediate

39. **[Numerical] Among the values 5, 15, 25, 35, 45, 55, 65, 75, what is the percentile rank of 35, using the share of values strictly below it?** 3 of 8 values are below 35, so $3/8=0.375$, the 37.5th percentile.
40. **[Conceptual] What is a trimmed mean's breakdown behaviour compared with the median?** The median can tolerate nearly 50% contamination before becoming arbitrarily wrong. A trimmed mean that removes a fraction $\alpha$ from each end tolerates about $\alpha$ contamination. The mean has a breakdown point of 0: one extreme value can move it anywhere.
41. **[Scenario] A stakeholder asks for 'the average' order value. The data has a few very large orders. What do you present?** Show the median and mean together, plus percentiles such as p90 and p99, and a histogram. Explain that the mean reflects total revenue per order but is pulled up by large orders, while the median describes the typical order.
42. **[Compare] Percentile vs percentile rank?** A percentile is a *value* below which a given share of data falls (the 90th percentile latency is 320 ms). A percentile rank is the *share* of data below a given value (a latency of 320 ms is at the 90th percentile).

### Descriptive statistics: Advanced

43. **[Conceptual] What are L-moments, and why are they sometimes preferred to skewness and kurtosis?** L-moments are summaries built from linear combinations of order statistics (L-mean, L-scale, L-skewness, L-kurtosis). They exist whenever the mean exists and are less sensitive to outliers than ordinary skewness and kurtosis, which use third and fourth powers.
44. **[Conceptual] Why can two datasets have the same mean, variance, skewness and kurtosis but look very different?** Moments don't determine the distribution uniquely, and summary statistics can hide multimodality or gaps. Anscombe's quartet shows the same issue for regression summaries. Always plot.

## Sampling and estimation

### Sampling and estimation: Basic

45. **[Conceptual] What makes an estimator unbiased, and is unbiased always better?** An estimator is unbiased if its expected value equals the true parameter. Not always better: a slightly biased estimator can have lower mean squared error if its variance is much smaller, as with ridge regression.
46. **[Conceptual] What is the mean squared error of an estimator in terms of bias and variance?** $\text{MSE}(\hat\theta)=\text{Bias}(\hat\theta)^2+\text{Var}(\hat\theta)$.
47. **[Numerical] A sample has $s=12$ and $n=36$. What is the standard error of the mean?** $12/\sqrt{36}=2$.
48. **[Compare] Consistency vs unbiasedness?** Unbiasedness is about the estimator's average over repeated samples of a fixed size. Consistency means the estimator converges to the true value as the sample size grows. An estimator can be biased but consistent, such as dividing the variance by $n$ instead of $n-1$.

### Sampling and estimation: Intermediate

49. **[Numerical] $\bar x=50$, $s=8$, $n=64$. Compute a 95% CI for the mean using z.** $50\pm1.96\times8/8=50\pm1.96=(48.04,\ 51.96)$.
50. **[Numerical] 120 of 400 users converted. Give a 95% CI for the conversion rate.** $\hat p=0.30$; $SE=\sqrt{0.3\times0.7/400}\approx0.0229$; $0.30\pm1.96\times0.0229=(0.255,\ 0.345)$.
51. **[Numerical] How many respondents are needed for a 95% margin of error of ±3% on a proportion, using $p=0.5$?** $n=(1.96\times0.5/0.03)^2\approx1067.1$, so 1,068.
52. **[Numerical] What is the two-sided 5% critical value of the t-distribution with 10 degrees of freedom?** $t_{0.975,10}\approx2.228$.
53. **[Conceptual] What is maximum likelihood estimation, in plain terms?** Choose the parameter values that make the observed data most probable under the model. For a normal distribution it gives the sample mean and the variance divided by $n$.
54. **[Compare] Method of moments vs maximum likelihood?** Method of moments matches sample moments to theoretical moments; it is simple but often less efficient. MLE maximizes the likelihood; it is usually more efficient for large samples and has well-developed theory, but may need numerical optimization.
55. **[True/False] True or false: a larger sample always gives a more accurate estimate of the population mean.** False in general. A larger *random* sample reduces variance, but a larger biased sample stays biased. Accuracy needs both low bias and low variance.

### Sampling and estimation: Advanced

56. **[Conceptual] What is the Cramér–Rao lower bound?** A lower bound on the variance of any unbiased estimator: $\text{Var}(\hat\theta)\ge1/I(\theta)$, where $I(\theta)$ is the Fisher information. An unbiased estimator that reaches it is efficient.
57. **[Conceptual] What is a sufficient statistic?** A statistic that captures all the information in the sample about a parameter. Given it, the data tell you nothing more about the parameter. The sample mean is sufficient for the mean of a normal distribution.

[... remaining content continues with all other sections and flashcards unchanged except for the operatorname fixes ...]
