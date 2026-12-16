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
16. **[Conceptual] What does the law of total variance say?** $\operatorname{Var}(X)=E[\operatorname{Var}(X\mid Y)]+\operatorname{Var}(E[X\mid Y])$: total variance = average within-group variance + variance of the group means. It explains ANOVA's split into within- and between-group variation.

## Random variables and distributions

### Random variables and distributions: Basic

17. **[Conceptual] What is a random variable, and what is the difference between discrete and continuous ones?** A random variable assigns a number to each outcome of a random process. Discrete ones take countable values (counts) and are described by a PMF. Continuous ones take values in intervals and are described by a PDF, where probabilities are areas.
18. **[Numerical] Find the expected value and variance of a fair six-sided die.** $E[X]=(1+2+3+4+5+6)/6=3.5$. $E[X^2]=(1+4+9+16+25+36)/6=15.1667$, so $\operatorname{Var}(X)=15.1667-3.5^2\approx2.9167$.
19. **[Conceptual] Give the rules for $E[aX+b]$ and $\operatorname{Var}(aX+b)$.** $E[aX+b]=aE[X]+b$ and $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$. Adding a constant shifts the mean but doesn't change the spread; scaling multiplies the variance by the square.
20. **[Numerical] $\operatorname{Var}(X)=4$. What is $\operatorname{Var}(2X+3)$?** $2^2\times4=16$.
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
46. **[Conceptual] What is the mean squared error of an estimator in terms of bias and variance?** $\operatorname{MSE}(\hat\theta)=\operatorname{Bias}(\hat\theta)^2+\operatorname{Var}(\hat\theta)$.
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

56. **[Conceptual] What is the Cramér–Rao lower bound?** A lower bound on the variance of any unbiased estimator: $\operatorname{Var}(\hat\theta)\ge1/I(\theta)$, where $I(\theta)$ is the Fisher information. An unbiased estimator that reaches it is efficient.
57. **[Conceptual] What is a sufficient statistic?** A statistic that captures all the information in the sample about a parameter. Given it, the data tell you nothing more about the parameter. For normal data with known variance, the sample mean is sufficient for the mean.
58. **[Conceptual] What is the difference between a confidence interval and a credible interval?** A confidence interval comes from a procedure that covers the fixed parameter in a stated share of repeated samples. A credible interval is a Bayesian interval that contains the parameter with a stated posterior probability, given the prior and the data.
59. **[Scenario] A stakeholder wants a 99% CI instead of 95% because 'more confidence is better'. What do you explain?** Higher confidence gives a wider interval. The choice trades certainty against precision; 95% is conventional, and the right level depends on the cost of being wrong.

## Hypothesis testing

### Hypothesis testing: Basic

60. **[Conceptual] What is a test statistic?** A single number computed from the data that measures how far the data are from what the null hypothesis predicts, in units of its standard error. Large absolute values are evidence against the null.
61. **[Compare] Statistical significance vs practical significance?** Statistical significance says an effect is unlikely under the null. Practical significance asks whether the effect is large enough to matter. With big samples, tiny effects can be statistically significant.
62. **[True/False] True or false: a p-value of 0.049 and one of 0.051 are very different kinds of evidence.** False. They are nearly the same evidence; 0.05 is a conventional cutoff, not a cliff. Report the p-value and a CI.
63. **[True/False] True or false: failing to reject the null proves the null is true.** False. It means the data did not provide enough evidence against the null. The study may simply lack power; a confidence interval shows which effects are still plausible.

### Hypothesis testing: Intermediate

64. **[Numerical] $\bar x=104$, $H_0:\mu=100$, $s=15$, $n=25$. Compute t and the two-sided p-value.** $t=(104-100)/(15/5)=1.333$ with $df=24$; two-sided $p\approx0.195$. Do not reject.
65. **[Numerical] Paired differences are 2, 3, 1, 4, 0. Compute the paired t statistic and decide at 5%.** Mean difference $=2$; SD of differences $\approx1.581$; $t=2/(1.581/\sqrt5)\approx2.828$ with $df=4$; $p\approx0.047$. Reject at 5%, though the sample is tiny.
66. **[Conceptual] What is Cohen's d, and how is it interpreted?** The difference between two means divided by the pooled SD: $d=(\bar x_1-\bar x_2)/s_p$. Rough conventions: 0.2 small, 0.5 medium, 0.8 large. Means 52 and 48 with pooled SD 10 give $d=0.4$.
67. **[Numerical] A die is rolled 100 times with faces grouped: observed 30, 20, 50 against equal expected counts. Test whether it is fair with chi-square.** Expected is $33.33$ each. $\chi^2=(30-33.33)^2/33.33+(20-33.33)^2/33.33+(50-33.33)^2/33.33=14.0$, $df=2$, $p\approx0.0009$. Reject fairness.
68. **[Compare] Odds ratio vs relative risk?** Relative risk is the ratio of two probabilities, $p_1/p_2$. The odds ratio is the ratio of odds, $[p_1/(1-p_1)]/[p_2/(1-p_2)]$. For rare outcomes they are similar; for common outcomes the odds ratio is further from 1. In the table [[30,10],[20,40]], OR $=6$ while RR $=2.25$.
69. **[Conceptual] What is the Mann–Whitney U test, and what does it actually test?** A rank-based test for two independent groups. It tests whether a randomly chosen value from one group tends to be larger than one from the other. It is not strictly a test of medians unless the distributions have the same shape.
70. **[True/False] True or false: if a 95% confidence interval for a difference excludes 0, the two-sided test at 5% will reject the null of no difference.** True for the standard tests where the interval and test are dual, such as z- and t-based intervals. The interval gives more information because it shows the range of plausible effect sizes.

### Hypothesis testing: Advanced

71. **[Conceptual] What is the Neyman–Pearson lemma about?** For testing a simple null against a simple alternative, the likelihood-ratio test is the most powerful test for a given significance level.
72. **[Conceptual] What is a likelihood-ratio test?** It compares the maximum likelihood under the null with the maximum under the larger model: $\Lambda=L(\hat\theta_0)/L(\hat\theta)$. Under regularity conditions, $-2\log\Lambda$ is approximately chi-square with degrees of freedom equal to the number of restrictions.
73. **[Conceptual] Explain p-hacking and give two examples.** Trying many analyses, subgroups, outcomes or stopping points and reporting only the significant ones. Examples: stopping data collection when p drops below 0.05; testing several outcomes and reporting the best.
74. **[Scenario] A stakeholder says: 'The p-value is 0.20, so there is an 80% chance the treatment works.' What do you say?** The p-value is not the probability that the hypothesis is true. It is the probability, assuming no effect, of data at least as extreme as observed. A CI shows which effect sizes remain plausible.
75. **[Conceptual] What are equivalence tests and non-inferiority tests?** They reverse the usual logic. An equivalence test tries to show that a difference is smaller than a pre-set margin. A non-inferiority test tries to show a new treatment is not worse by more than a margin. They are used when 'no significant difference' is not enough to claim similarity.
76. **[Interpret] A test reports t = −2.5 with df = 30 and a two-sided p = 0.018. What do you conclude, and what else do you want to see?** Reject the null at 5%: the estimate is 2.5 standard errors below the null value. Also ask for the effect size, its confidence interval, the sample size and whether the test was pre-specified.

## Experiments and A/B testing

### Experiments and A/B testing: Basic

77. **[Conceptual] Why randomize in an experiment?** Random assignment balances both known and unknown confounders between groups on average, so differences in outcome can be attributed to the treatment.
78. **[Compare] Observational study vs experiment?** In an observational study the treatment is not assigned by the researcher, so confounders may differ between groups and causal claims are weak. In an experiment, random assignment supports causal conclusions.

### Experiments and A/B testing: Intermediate

79. **[Conceptual] What is blocking (stratified randomization) in an experiment, and why use it?** Group units by a variable that affects the outcome (for example device type), then randomize within each block. It reduces variance and guarantees balance on that variable.
80. **[Conceptual] What is a crossover design, and what is a carryover effect?** Each subject receives each treatment in sequence. A carryover effect happens when the earlier treatment still influences the later period; washout periods help.
81. **[Scenario] A stakeholder wants to test 5 button colours at once and look at every pair. What do you suggest?** Use a multi-arm design with one control, correct for multiple comparisons, and size the sample for the number of comparisons. If the goal is simply to find the best colour quickly, a multi-arm bandit is an option.
82. **[Conceptual] What is the difference between the unit of randomization and the unit of analysis?** The unit of randomization is what gets assigned to treatments (for example a user or a cluster). The unit of analysis is what is measured (for example sessions). If they differ, observations are correlated and SEs must account for clustering.
83. **[Interpret] A 50/50 experiment ends with 10,400 users in A and 9,600 in B. Compute the chi-square statistic for the split and say what to do.** Expected 10,000 each: $\chi^2=400^2/10000+400^2/10000=32$ on 1 degree of freedom, far beyond 3.84. The assignment or logging is probably broken (a sample ratio mismatch), so investigate before trusting any metric.

### Experiments and A/B testing: Advanced

84. **[Compare] Intention-to-treat vs per-protocol analysis?** Intention-to-treat (ITT) compares users by the group they were assigned to, whether or not they actually received or used the treatment. Per-protocol compares only those who followed the assignment. ITT preserves the balance created by randomization and answers 'what happens if we roll this out'. Per-protocol can be biased, because people who comply may differ systematically from those who don't. For example, if many users in the treatment arm never see the new feature, ITT dilutes the effect, while per-protocol may overstate it.
85. **[Conceptual] What is the winner's curse in A/B testing?** When a significant result is found, especially in small or underpowered tests, the estimated lift tends to be exaggerated. Re-test or use shrinkage before forecasting impact.
86. **[Scenario] An A/B test shows a significant lift in clicks but revenue per user drops. How do you report it?** Report both metrics with CIs, check guardrail metrics, and consider whether clicks are a good proxy for value. A decision should rest on the primary business metric, not on the metric that happened to improve.

## Regression and correlation

### Regression and correlation: Basic

87. **[Numerical] $r=0.6$. What share of the variance is explained in simple linear regression?** $r^2=0.36$, or 36%.
88. **[Numerical] $r=0.5$, $s_y=10$, $s_x=2$. What is the slope of the least-squares line?** $b_1=r\,s_y/s_x=0.5\times10/2=2.5$.
89. **[Conceptual] What does the intercept mean, and when is it meaningless?** The predicted response when all predictors are 0. It is meaningless if 0 is outside the range of the predictors, for example predicting weight from height.

### Regression and correlation: Intermediate

90. **[Compare] $R^2$ vs correlation: how are they related, and how do they differ?** In simple linear regression with an intercept, $R^2=r^2$. $r$ has a sign and describes direction; $R^2$ is non-negative and generalizes to multiple regression.
91. **[Numerical] An event has probability 0.25. What are its odds and its log-odds?** Odds $=p/(1-p)=0.25/0.75=1/3\approx0.333$, so the event is 1 to 3 against. Log-odds $=\log(1/3)\approx-1.099$. Probabilities run from 0 to 1, odds from 0 to $\infty$, and log-odds over the whole real line, which is why logistic regression models the log-odds.
92. **[Numerical] A logistic coefficient is 0.693. What is the odds ratio? If the log-odds are 0, what is the probability? If the odds are 4, what is the probability?** $e^{0.693}\approx2.0$: the odds double. Log-odds 0 gives $p=0.5$. Odds 4 gives $p=4/5=0.8$.
93. **[Conceptual] What is Poisson regression, and when is an offset used?** A GLM for counts with a log link. An offset, such as $\log(\text{exposure})$, is used when counts come from different exposure periods or populations, so the model describes *rates*.
94. **[Scenario] A stakeholder sees a regression coefficient and asks: 'If we increase advertising by 10%, will sales rise by this amount?' How do you answer?** Only if the relationship is causal and the model is appropriate. Observational regressions can be confounded, and a log or linear specification changes interpretation. Suggest an experiment or a causal design.

### Regression and correlation: Advanced

95. **[Conceptual] What is robust regression, and how does it differ from OLS?** Robust regression reduces the influence of outliers, for example by minimizing absolute deviations (least absolute deviations) or using Huber loss, instead of squared errors. OLS is efficient when errors are normal but sensitive to outliers.
96. **[Conceptual] What is quantile regression, and why use it?** It models conditional quantiles, such as the median or the 90th percentile, instead of the conditional mean. It is useful for skewed outcomes, heteroskedasticity, or when tail behaviour matters.
97. **[Conceptual] What is the difference between fixed effects and random effects?** Fixed effects estimate a separate intercept for each group and remove time-invariant group differences. Random effects treat group effects as draws from a distribution, which is more efficient if the group effects are uncorrelated with the predictors.
98. **[Interpret] A regression output shows Durbin–Watson = 0.8. What does that suggest?** Positive autocorrelation of residuals (Durbin–Watson near 2 means none; values well below 2 suggest positive autocorrelation). Common in time series; SEs are then unreliable. Consider time-series models or robust SEs.
99. **[Interpret] A model summary shows a coefficient of 3.2 with standard error 0.4. Compute the t-statistic and interpret.** $t=3.2/0.4=8$, far beyond typical critical values, so the coefficient is clearly different from zero given the other predictors. Still check practical size and assumptions.

## Bayesian statistics

### Bayesian statistics: Basic

100. **[Conceptual] What are the prior, likelihood and posterior?** The prior describes beliefs about a parameter before seeing data. The likelihood is the probability of the data given the parameter. The posterior combines them: posterior $\propto$ likelihood × prior.
101. **[Compare] Bayesian vs frequentist probability: what's the core difference?** Frequentists treat probability as long-run frequency and parameters as fixed unknowns. Bayesians treat probability as a degree of belief and parameters as random, described by distributions.

### Bayesian statistics: Intermediate

102. **[Conceptual] What is a conjugate prior? Give an example.** A prior that gives a posterior in the same family. Beta is conjugate for the binomial: a Beta$(\alpha,\beta)$ prior plus $s$ successes and $f$ failures gives Beta$(\alpha+s,\beta+f)$.
103. **[Numerical] Start with a uniform Beta(1,1) prior. After 8 successes in 10 trials, what is the posterior and its mean?** Posterior Beta$(1+8,\ 1+2)=$ Beta(9, 3); mean $=9/12=0.75$. The MLE would be 0.8; the prior pulls it slightly toward 0.5.
104. **[Conceptual] What is a credible interval, and how do you read '95% credible interval (0.2, 0.4)'?** Given the prior and data, there is a 95% posterior probability that the parameter lies between 0.2 and 0.4.

### Bayesian statistics: Advanced

105. **[Conceptual] What is a Bayes factor?** The ratio of the marginal likelihood of the data under two hypotheses. It measures how much the data shift the odds from prior to posterior, and unlike a p-value it can provide evidence for the null.
106. **[Conceptual] Why are MCMC methods used in Bayesian analysis?** Many posteriors have no closed form. Markov chain Monte Carlo draws samples from the posterior so that expectations, intervals and probabilities can be estimated from the samples.
107. **[Scenario] A stakeholder asks whether a Bayesian A/B test can be stopped early without problems. What do you say?** Bayesian posterior probabilities can be monitored more flexibly than fixed-horizon p-values, but stopping as soon as a threshold is crossed can still inflate error rates. Use decision thresholds tied to expected loss, and check calibration by simulation.

## Time series and ML-adjacent statistics

### Time series and ML-adjacent statistics: Basic

108. **[Conceptual] What is a time series, and what components are often separated?** Observations ordered in time. Often separated into trend, seasonality and remainder (residual).
109. **[Compare] Cross-sectional data vs time-series data for modelling?** Cross-sectional observations are often treated as independent. Time-series observations are ordered and often autocorrelated, so random train/test splits leak information and independence assumptions fail.

### Time series and ML-adjacent statistics: Intermediate

110. **[Conceptual] What does stationarity mean, and why does it matter?** A stationary series has constant mean, variance and autocorrelation structure over time. Many time-series models assume it; differencing or detrending can help achieve it.
111. **[Conceptual] What is autocorrelation?** The correlation of a series with its own past values at a given lag. High autocorrelation means past values carry information about future values.
112. **[Conceptual] What is data leakage, statistically speaking?** When information that wouldn't be available at prediction time, or from the validation data, influences training. It makes evaluation optimistic. Examples: scaling before splitting, using future values, target leakage in features.

### Time series and ML-adjacent statistics: Advanced

113. **[Coding] Write a function that computes the Brier score of predicted probabilities, and a baseline value to compare it with.** `def brier(y, p): return float(np.mean((np.asarray(p, dtype=float) - np.asarray(y, dtype=float)) ** 2))`. Lower is better. Always predicting 0.5 gives 0.25, so a binary model should beat that; predicting the base rate $\bar y$ for everyone gives $\bar y(1-\bar y)$, a stronger baseline. For a rare outcome, compare against the base-rate baseline rather than 0.25.
114. **[Conceptual] What is calibration of predicted probabilities?** A calibrated model's predicted probabilities match observed frequencies: among cases predicted at 0.7, about 70% are positive. Check with a calibration plot or Brier score; recalibrate with Platt scaling or isotonic regression.
115. **[Interpret] A model's Brier score is 0.25 for a binary outcome. Is that good?** The Brier score is the mean squared error of predicted probabilities. Always predicting 0.5 gives 0.25, so 0.25 is no better than that baseline. Lower is better.

## Python and coding-style statistics

### Python and coding-style statistics: Intermediate

116. **[Coding] Write Python to compute a bootstrap 95% CI for the median of an array `x`.** `rng = np.random.default_rng(0)` then `boots = [np.median(rng.choice(x, len(x))) for _ in range(5000)]`, then `np.percentile(boots, [2.5, 97.5])`. Resample with replacement, same size as `x`.
117. **[Coding] Write a function that returns the standard error of the mean.** `def sem(x): x = np.asarray(x); return x.std(ddof=1) / np.sqrt(len(x))`. Use `ddof=1` for the sample SD.
118. **[Coding] How do you run a Welch two-sample t-test in scipy, and what does it return?** `stats.ttest_ind(a, b, equal_var=False)` returns a statistic and a two-sided p-value. Welch's test does not assume equal variances.
119. **[Coding] Show how to compute a confidence interval for a mean with scipy when σ is unknown.** `stats.t.interval(0.95, df=len(x)-1, loc=np.mean(x), scale=stats.sem(x))`.

### Python and coding-style statistics: Advanced

120. **[Coding] Compute the 25th percentile of [1, 2, 3, 4] with numpy. Why might two tools disagree?** `np.percentile([1,2,3,4], 25)` gives 1.75 with the default linear method; `method='weibull'` gives 1.25. Percentile definitions differ in how they interpolate, which matters for small samples.
121. **[Coding] Write pandas code for a contingency table and a chi-square test of independence.** `tab = pd.crosstab(df['a'], df['b'])` then `chi2, p, dof, expected = stats.chi2_contingency(tab, correction=False)`. Use `correction=False` to match the textbook formula on 2×2 tables.
122. **[Coding] How would you check whether residuals are roughly normal in Python?** Plot a QQ-plot with `stats.probplot(resid, plot=plt)` and look at the tails. Optionally add `stats.shapiro(resid)`, remembering that large samples make small deviations significant.
123. **[Coding] Implement the odds ratio from a 2×2 table [[a, b], [c, d]] and its log confidence interval.** `orr = (a*d)/(b*c)`; `se = np.sqrt(1/a + 1/b + 1/c + 1/d)`; CI `np.exp(np.log(orr) ± 1.96*se)`. Add 0.5 to each cell if any is zero.

## Flashcards

70 new cards with one-line answers. They don't repeat the 92 cards in [round 4](interview_qa_book_round4.md#flashcards).

| # | Front | Back |
|---|---|---|
| 1 | Complement rule? | $P(A^c)=1-P(A)$ |
| 2 | Mutually exclusive means? | Cannot occur together: $P(A\cap B)=0$ |
| 3 | Independent means? | $P(A\cap B)=P(A)P(B)$ |
| 4 | Conditional probability? | $P(A\mid B)=P(A\cap B)/P(B)$ |
| 5 | Law of total probability? | $P(A)=\sum_i P(A\mid B_i)P(B_i)$ |
| 6 | Bayes' theorem? | $P(A\mid B)=P(B\mid A)P(A)/P(B)$ |
| 7 | Positive test, rare disease? | Most positives can be false; use the base rate |
| 8 | Birthday problem: 50% at? | 23 people |
| 9 | Monty Hall: switch wins with? | Probability 2/3 |
| 10 | Combinations count? | Unordered selections, $\binom{n}{k}$ |
| 11 | Permutations count? | Ordered arrangements, $n!/(n-k)!$ |
| 12 | Linearity of expectation needs independence? | No, it always holds |
| 13 | Var(aX+b)? | $a^2\operatorname{Var}(X)$ |
| 14 | Var(X+Y)? | $\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y)$ |
| 15 | Variance of a fair die? | About 2.92 |
| 16 | Geometric (trials to first success) mean? | $1/p$ |
| 17 | Hypergeometric sampling? | Without replacement from a finite population |
| 18 | Negative binomial models? | Trials to r successes, or overdispersed counts |
| 19 | Sum of independent Poissons? | Poisson with summed rates |
| 20 | Law of large numbers says? | Sample mean converges to the population mean |
| 21 | LLN vs CLT? | Where the mean goes vs how it fluctuates |
| 22 | Delta method? | Approximate distribution of a function of an estimator |
| 23 | Geometric mean suits? | Growth rates and ratios |
| 24 | Average speed over equal distances? | Harmonic mean |
| 25 | Harmonic mean of 40 and 60? | 48 |
| 26 | Breakdown point of the mean? | 0: one point can move it anywhere |
| 27 | Breakdown point of the median? | About 50% |
| 28 | Percentile vs percentile rank? | A value vs the share below a value |
| 29 | Unbiased estimator? | Its expected value equals the parameter |
| 30 | Estimator MSE? | Bias squared + variance |
| 31 | Biased but consistent possible? | Yes, e.g. variance divided by n |
| 32 | MLE idea? | Parameters that make observed data most likely |
| 33 | Cramér–Rao bound? | Minimum variance of unbiased estimators, $1/I(\theta)$ |
| 34 | Sufficient statistic? | Keeps all sample information about the parameter |
| 35 | Credible interval? | Posterior probability range for the parameter |
| 36 | Sample size for proportion margin E? | $n=z^2p(1-p)/E^2$ |
| 37 | n for ±3% at 95%, p=0.5? | 1,068 |
| 38 | t critical, df 10, 5% two-sided? | About 2.23 |
| 39 | Cohen's d? | Mean difference divided by pooled SD |
| 40 | Cohen's d conventions? | 0.2 small, 0.5 medium, 0.8 large |
| 41 | Odds ratio in 2x2 [[a,b],[c,d]]? | $ad/(bc)$ |
| 42 | Relative risk vs odds ratio? | Ratio of probabilities vs ratio of odds |
| 43 | Mann–Whitney tests? | Whether one group tends to have larger values |
| 44 | Likelihood-ratio statistic? | $-2\log\Lambda$, approx chi-square |
| 45 | Neyman–Pearson? | Likelihood-ratio test is most powerful for simple hypotheses |
| 46 | p-hacking? | Trying analyses until one is significant |
| 47 | Equivalence test? | Shows difference is within a pre-set margin |
| 48 | Non-inferiority test? | Shows not worse than control by more than a margin |
| 49 | Blocking in experiments? | Randomize within groups of a prognostic variable |
| 50 | Crossover design risk? | Carryover effects |
| 51 | Winner's curse in A/B tests? | Significant lifts are often overestimated |
| 52 | Unit of randomization vs analysis? | What is assigned vs what is measured |
| 53 | Slope from r? | $b_1=r\,s_y/s_x$ |
| 54 | Simple regression $R^2$? | Equals $r^2$ |
| 55 | Poisson regression link? | Log link; offset for exposure gives rates |
| 56 | Quantile regression? | Models conditional quantiles, e.g. median |
| 57 | Robust regression? | Reduces outlier influence, e.g. LAD or Huber loss |
| 58 | Durbin–Watson near 2? | No autocorrelation |
| 59 | Conjugate prior for binomial? | Beta distribution |
| 60 | Beta(1,1) + 8 successes in 10? | Posterior Beta(9, 3), mean 0.75 |
| 61 | Bayes factor? | Ratio of marginal likelihoods of two hypotheses |
| 62 | MCMC used for? | Sampling from posteriors without closed form |
| 63 | Stationarity? | Constant mean, variance and autocorrelation over time |
| 64 | Autocorrelation? | Correlation of a series with its own lagged values |
| 65 | Data leakage? | Unavailable or validation information influences training |
| 66 | Calibration? | Predicted probabilities match observed frequencies |
| 67 | Brier score? | Mean squared error of predicted probabilities |
| 68 | Brier score of always 0.5? | 0.25 |
| 69 | scipy Welch test? | ttest_ind(a, b, equal_var=False) |
| 70 | Sample SE in numpy? | std(ddof=1)/sqrt(n) |

## Counts

| Grouping | Count |
|---|---|
| Difficulty: Basic | 34 |
| Difficulty: Intermediate | 52 |
| Difficulty: Advanced | 37 |
| Style: Conceptual | 52 |
| Style: Compare | 16 |
| Style: Numerical | 26 |
| Style: True/False | 7 |
| Style: Scenario | 8 |
| Style: Interpret | 5 |
| Style: Coding | 9 |
| Topic: Probability and counting | 16 |
| Topic: Random variables and distributions | 17 |
| Topic: Descriptive statistics | 11 |
| Topic: Sampling and estimation | 15 |
| Topic: Hypothesis testing | 17 |
| Topic: Experiments and A/B testing | 10 |
| Topic: Regression and correlation | 13 |
| Topic: Bayesian statistics | 8 |
| Topic: Time series and ML-adjacent statistics | 8 |
| Topic: Python and coding-style statistics | 8 |
| **Total questions** | **123** |
| Flashcards | 70 |

---

[ROADMAP](ROADMAP.md) · [Index](statistics_materials_index.md) · [Round 4 questions](interview_qa_book_round4.md) · [Decision guide](which_test_or_method.md)
