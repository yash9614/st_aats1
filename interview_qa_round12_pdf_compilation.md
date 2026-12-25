# Statistics Interview Questions from a 2020 Data Science Interview Compilation (Round 12)

> **Round 12.** Questions distilled from a 2020 data science interview Q&A compilation (Statistics, Data Science, Data Analysis, Machine Learning and Miscellaneous sections, plus the statistics-flavoured items in its later "Top 100 Machine Learning" list). Only the statistics-type questions are handled here: sampling, distributions, the CLT, hypothesis testing, p-values, errors and power, confidence intervals, A/B testing, correlation, bias, regression interpretation, probability puzzles, and outliers or missing data. Machine learning algorithms and neural networks are left to the ML and DL notes.
>
> Answers are written in my own words. Where the compilation's answer is wrong, vague or outdated, the entry says so under **Correction**. Every number below is checked by [code/30_round12_pdf_interview_checks.py](code/30_round12_pdf_interview_checks.py). Any data table marked *illustrative* is made up to show the arithmetic, not a measured result.
>
> **Related notes:** [sampling and missing data](data_types_sampling_missing_data.md) · [sampling, bootstrap and CLT](sampling_bootstrap_clt.md) · [hypothesis testing worked examples](hypothesis_testing_worked_examples.md) · [probability theory](probability_theory.md) · [regression and correlation](regression_correlation.md) · [Round 9 interview Q&A](interview_qa_distributions_and_applied_round9.md)

---

## Contents

- [A. Probability puzzles](#a-probability-puzzles-1-4)
- [B. Sampling designs and sampling bias](#b-sampling-designs-and-sampling-bias-5-9)
- [C. Inference: p-values, confidence intervals, errors and power](#c-inference-p-values-confidence-intervals-errors-and-power-10-14)
- [D. Regression interpretation and assumptions](#d-regression-interpretation-and-assumptions-15-19)
- [E. Distributions, CLT and resampling](#e-distributions-clt-and-resampling-20-23)
- [F. Describing data, outliers and missing values](#f-describing-data-outliers-and-missing-values-24-27)
- [G. Experiments and time series](#g-experiments-and-time-series-28-29)
- [H. Coverage map of the compilation's statistics questions](#h-coverage-map-of-the-compilations-statistics-questions)

---

## A. Probability puzzles (1-4)

### 1. In any 15-minute interval the chance of seeing at least one shooting star is 20%. What is the chance of seeing at least one in an hour?

Use the complement. An hour has four 15-minute intervals. If the intervals are independent, the chance of seeing **none** in one interval is $1 - 0.2 = 0.8$, so the chance of seeing none in all four is $0.8^4 = 0.4096$.

$$
P(\text{at least one in an hour}) = 1 - 0.8^4 = 1 - 0.4096 = 0.5904
$$

The compilation reaches the same number. The assumption worth stating out loud is independence between intervals (a Poisson process for sightings). If sightings cluster, for example because of a meteor shower, the intervals are positively dependent and the true probability is lower than $0.5904$.

*Follow-up:* "at least one" questions are almost always easiest through $1 - P(\text{none})$.

### 2. How can you generate a random number uniformly from 1 to 7 using only a fair six-sided die?

One roll gives six equally likely outcomes, and 7 does not divide 6, so a single roll cannot work. Two rolls give $6 \times 6 = 36$ equally likely ordered pairs. Keep the largest multiple of 7 that is at most 36, which is 35, and reject the rest:

1. Roll twice and read the pair as an index $k = 6(r_1 - 1) + r_2$, so $k$ runs from 1 to 36.
2. If $k = 36$, that is $(6, 6)$, roll both dice again.
3. Otherwise return $((k - 1) \bmod 7) + 1$.

Each of the 35 kept outcomes is equally likely, and each output 1 to 7 is hit by exactly $35 / 7 = 5$ of them, so each output has probability $5/35 = 1/7$. The expected number of roll-pairs is $36/35 \approx 1.03$, so rejection almost never costs anything.

**Correction / caution:** the compilation says to roll again "if 6 appears twice", which is fine, but it describes the grouping loosely. What matters is that the kept set has a size divisible by 7 and that the mapping splits it into equal groups.

### 3. A couple has two children, and at least one is a girl. What is the probability that both are girls?

With equally likely, independent children, the sample space is $\{BB, BG, GB, GG\}$. Conditioning on "at least one girl" removes $BB$ and leaves three equally likely outcomes, only one of which is $GG$:

$$
P(GG \mid \text{at least one girl}) = \frac{1}{3}
$$

**Correction:** the compilation answers $\tfrac{1}{2}$. That is the answer to a different question, such as "the older child is a girl" or "a randomly chosen child is a girl", where only $GB$ (or $BG$) and $GG$ remain in a way that gives $\tfrac{1}{2}$. The answer depends on **how the information was learned**. If families with at least one girl are the ones who tell you, $\tfrac{1}{3}$ is right. The same point is made for the boy version in [Round 5, Q12](interview_qa_round5.md).

### 4. A jar has 1000 coins: 999 fair and 1 double-headed. You pick one at random and get 10 heads in a row. What is the probability that the next toss is a head?

This is a Bayes update followed by a prediction. Let $D$ be the double-headed coin and $F$ a fair coin.

$$
P(10\text{ heads} \mid F) = \frac{1}{2^{10}} = \frac{1}{1024}, \qquad P(10\text{ heads} \mid D) = 1
$$

$$
P(D \mid 10\text{ heads}) = \frac{0.001 \times 1}{0.001 \times 1 + 0.999/1024} = \frac{0.001}{0.001976} \approx 0.5062
$$

The next toss is a head for sure if the coin is double-headed, and with probability $1/2$ if it is fair:

$$
P(\text{next head} \mid 10\text{ heads}) = 0.5062 \times 1 + 0.4938 \times 0.5 \approx 0.7531
$$

The compilation gets the same result (it rounds the intermediate values to 0.5061 and 0.4939). The lesson: ten heads is strong evidence, but the prior odds of 999 to 1 against the trick coin are almost as strong, so after the data the two coins are about equally likely.

---

## B. Sampling designs and sampling bias (5-9)

### 5. What is sampling, and which sampling methods should you be able to name?

Sampling means studying a subset to learn about a population, because measuring everyone is too costly or impossible. Split the methods into two families.

**Probability sampling** (every unit has a known, non-zero chance of selection, so sampling error can be estimated):

| Method | How it works | Watch out for |
|---|---|---|
| Simple random | every unit equally likely | needs a full list (sampling frame) |
| Systematic | random start, then every $k$-th unit | bias if the list has a cycle of period $k$ |
| Stratified | split into homogeneous strata, sample within **every** stratum | needs stratum labels for all units |
| Cluster | split into clusters, randomly select **some** clusters, observe units inside them | units in a cluster are alike, so the standard error is larger than for simple random sampling of the same size |
| Multistage | cluster sampling repeated in stages, e.g. cities, then blocks, then households | variance adds up across stages |

**Non-probability sampling** (selection chances unknown, so inference to the population is not justified by design):

| Method | How it works |
|---|---|
| Convenience | whoever is easy to reach |
| Consecutive | every eligible unit in sequence until the target size is reached |
| Purposive (judgmental) | the analyst picks units that fit chosen criteria |
| Quota | fill preset quotas per subgroup, but **without** random selection inside the quota |

Quota sampling looks like stratified sampling but is not: the interviewer chooses who fills each quota, which lets selection bias in. The core designs with simulated standard errors are in [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md); multistage, quota, purposive and consecutive sampling are the ones added here.

### 6. What is the difference between stratified and cluster sampling?

In **stratified** sampling the groups are internally similar, and you sample **from every group**. This usually *reduces* variance compared with simple random sampling.

In **cluster** sampling the groups (clusters) are ideally mini versions of the population, and you sample **some whole groups**. This is cheaper when the population is spread out, but usually *increases* variance, because members of one cluster resemble each other.

A quick memory aid: stratified = all groups, some units; cluster = some groups, (often) all units.

### 7. What kinds of selection bias can occur, and what is attrition bias?

Selection bias happens when the way units enter or stay in the data is related to what you are measuring, so the sample does not represent the target population. Useful subtypes:

- **Sampling / undercoverage bias:** some members of the population have no or little chance of being sampled.
- **Self-selection (volunteer) bias:** people who choose to respond differ from those who do not.
- **Attrition bias:** units drop out before the end of a study, and dropping out is related to the outcome. Example: in a weight-loss trial, participants who are not losing weight quit, so the completers look better than the treatment really is.
- **Survivorship bias:** only the units that "survived" a process are visible (see Q8).
- **Cherry-picking / data selection:** choosing subsets, time windows or exclusions after seeing results.

**Correction:** the compilation lists "time interval" bias, where a trial stops early at an extreme value, as a type of selection bias. Early stopping at an extreme is better described as a **stopping-rule** problem that exaggerates effects; it is related to peeking in experiments (see [production_experimentation.md](production_experimentation.md)), not to who gets selected.

### 8. What is survivorship bias? Give an example.

Survivorship bias is drawing conclusions from the cases that made it through a selection process while ignoring the ones that did not, because the failures are invisible.

Classic example: in World War II, analysts studied bullet holes on returning bombers to decide where to add armour. The returning planes showed where a plane could be hit **and survive**; the places with no holes on survivors were where hits were fatal, so those were the places to reinforce.

Business example: judging a strategy by the companies still operating during a recession ignores the companies that failed and disappeared from the data. The compilation uses this example too.

### 9. What is undercoverage bias? Why did the 1936 Literary Digest poll fail?

Undercoverage happens when part of the target population is missing from the sampling frame, so it cannot be selected.

In 1936 the *Literary Digest* ran a huge straw poll, drawing names largely from telephone directories, car registration lists and club memberships. It predicted a landslide for Landon, but Roosevelt won easily. Two problems combined: the frame **under-covered** lower-income voters, who were less likely to own phones or cars, and **non-response** was heavy and uneven. A huge sample does not fix a biased sampling process. The poll is also discussed in [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md).

---

## C. Inference: p-values, confidence intervals, errors and power (10-14)

### 10. What is a p-value?

The p-value is the probability, **assuming the null hypothesis is true**, of observing a test statistic at least as extreme as the one computed from the data.

$$
p = P(T \ge t_{\text{obs}} \mid H_0) \quad \text{(one-sided form)}
$$

A small p-value means the data would be unusual if $H_0$ were true, which is evidence against $H_0$.

**Correction:** the compilation calls the p-value as the smallest significance level that still lets you reject the null. That describes how p-values are *used* (reject when $p \le \alpha$) but not what they *are*. Also avoid these misreadings:
- it is **not** the probability that $H_0$ is true;
- it is **not** the probability that the result happened by chance alone, unless you add "assuming $H_0$ is true";
- a large p-value does not prove $H_0$; it may just mean low power.

### 11. What is the difference between a point estimate and a confidence interval?

A **point estimate** is a single number, such as a sample mean $\bar x$, used to estimate a parameter. A **confidence interval** is a range built by a procedure that, over repeated samples, contains the true parameter in a stated proportion of cases (the confidence level $1 - \alpha$).

$$
\bar x \pm t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}
$$

**Correction:** the compilation says a confidence interval tells you how likely that particular interval is to contain the parameter. Once an interval is computed, the parameter is either inside it or not; the 95% describes the long-run success rate of the **procedure**. In the simulation in code/30, 95% intervals for a mean covered the true mean in about 95% of repeated samples. If you want a probability statement about the parameter given the data, that is a Bayesian **credible interval**, which needs a prior (see [bayesian_intuition.md](bayesian_intuition.md)).

### 12. What is the difference between Type I and Type II errors?

| | $H_0$ true | $H_0$ false |
|---|---|---|
| **Reject $H_0$** | Type I error, probability $\alpha$ | Correct decision, probability = power |
| **Do not reject $H_0$** | Correct decision | Type II error, probability $\beta$ |

- **Type I:** rejecting a true null (false positive).
- **Type II:** failing to reject a false null (false negative).

**Correction:** one of the compilation's later answers says a Type II error happens when the null is false and "we **accept** it". We never accept the null; we **fail to reject** it, because absence of evidence is not evidence of absence. Also, calling a Type I error a "false positive" is fine as an analogy with classification, but the two live in different settings: hypothesis tests versus predicted labels.

For a two-sided z-test of a mean with $\sigma = 1$, true difference $0.5$, $\alpha = 0.05$ and $n = 30$, the Type II error rate is about $0.218$ and power about $0.782$ (code/30).

### 13. What is statistical power, and how do you calculate it?

Power is the probability of rejecting $H_0$ when $H_0$ is false: $\text{power} = 1 - \beta$. It grows with sample size, effect size and $\alpha$, and shrinks as the noise grows. Studies are often planned for 80% power.

For a two-sided z-test of a mean, with effect size $d = \delta / \sigma$:

$$
\text{power} \approx 1 - \Phi\!\left(z_{1-\alpha/2} - d\sqrt{n}\right) + \Phi\!\left(-z_{1-\alpha/2} - d\sqrt{n}\right)
$$

For $d = 0.5$ and $\alpha = 0.05$:

| $n$ | Power |
|---|---|
| 20 | 0.609 |
| 30 | 0.782 |
| 50 | 0.942 |
| 64 | 0.979 |

**Correction:** the compilation's question asks about "statistical power **of sensitivity**" and then answers with the classifier formula $\text{sensitivity} = TP/(TP + FN)$. Sensitivity and power are related ideas (both are "true positive" rates), but power is a property of a hypothesis test, not a classifier metric, and the answer never explains how to compute power.

### 14. When is a false positive worse than a false negative, and vice versa?

It depends on the cost of each mistake.

- **False positive more costly:** a spam filter that sends an important email to junk; a fraud block that freezes a legitimate customer's card; telling a healthy person they have a serious disease when the follow-up is invasive.
- **False negative more costly:** missing a fraudulent transaction; missing a cancer diagnosis; failing to detect a safety fault.
- **Both costly:** loan approval, where approving a borrower who defaults loses money and rejecting a good borrower loses profit.

In hypothesis-testing language, a false positive is a Type I error and a false negative is a Type II error. The threshold $\alpha$ and the decision cutoff should reflect these costs rather than defaulting to 0.05 or 0.5.

---

## D. Regression interpretation and assumptions (15-19)

### 15. In linear regression, what do the coefficient, its p-value and $R^2$ tell you?

- **Coefficient:** the estimated change in the mean of $y$ for a one-unit increase in that predictor, **holding the other predictors fixed**. Units matter, and "holding fixed" is not the same as a causal effect unless the design supports it.
- **p-value of a coefficient:** tests $H_0: \beta_j = 0$ given the other predictors. A small p-value says the coefficient is distinguishable from zero; it does **not** say the variable is important. With large $n$, tiny effects get tiny p-values.
- **$R^2$:** the share of the variance of $y$ explained by the model, $R^2 = 1 - SS_{\text{res}} / SS_{\text{tot}}$. It never decreases when predictors are added, so compare models with adjusted $R^2$ or out-of-sample error.

**Correction:** the compilation says the p-value is the lowest significance level at which a coefficient counts as relevant and that a lower p-value means the variable is "more important". Both are misleading: significance is not importance, and "relevant" should read "statistically distinguishable from zero". It also writes "95% confidentiality" where it means 95% confidence.

### 16. What are the assumptions of linear regression?

The usual checklist, often remembered as **LINE**:

1. **Linearity:** $E[y \mid x]$ is linear in the predictors (after any transformations).
2. **Independence** of errors (or a modelled dependence, e.g. in time series).
3. **Normality** of errors: needed mainly for exact small-sample t and F inference; with large $n$ the CLT makes it less critical.
4. **Equal variance** (homoscedasticity) of errors.

**Corrections to the compilation's list:**
- It says that the **dependent variables** (plural) have a linear relationship with the regressors. There is one dependent variable; it should say the dependent variable.
- It lists "**minimal multicollinearity**" as an assumption. Multicollinearity is not an assumption of OLS. Perfect collinearity makes the coefficients non-unique; high collinearity inflates standard errors but does not bias the fitted values.
- It says the errors "are normally distributed **and independent**". Normality is the least important of the assumptions for estimation, and it applies to the errors, not to the predictors or to $y$ itself.

### 17. What is a statistical interaction?

An interaction exists when the effect of one predictor on the outcome **depends on the level of another predictor**. To estimate it you need observations at combinations of the predictors' levels (a factorial design in experiments), and in regression you add a product term:

$$
y = \beta_0 + \beta_1 x + \beta_2 D + \beta_3\, x D + \varepsilon
$$

The slope of $x$ is $\beta_1$ when $D = 0$ and $\beta_1 + \beta_3$ when $D = 1$. For example, with $\hat y = 10 + 2x + 3D + 1.5\,xD$ the slope is 2 for $D=0$ and 3.5 for $D=1$ (see [Round 6, Q67](interview_qa_round6_practical.md)).

In A/B testing, an interaction between treatment and a segment (heterogeneous treatment effect) means the treatment helps one group more than another. The compilation's example (stress and practice affecting memorisation together) points the right way but gives no numbers.

### 18. What are the drawbacks of the linear model?

- It assumes a linear mean; curvature or interactions must be added explicitly.
- It is sensitive to outliers and high-leverage points.
- Coefficients become unstable with strong multicollinearity.
- Ordinary linear regression is a poor fit for binary, count or bounded outcomes, where GLMs (logistic, Poisson) are appropriate (see [glm_and_advanced_regression.md](glm_and_advanced_regression.md)).
- Extrapolation beyond the observed range of predictors is unreliable.

**Correction:** the compilation lists "overfitting or underfitting problems that it can't solve". Linear models can overfit (many predictors relative to $n$) and underfit (missing curvature), and both can be handled, for example with regularisation or added terms. It is not a drawback unique to linear models.

### 19. What is the variance inflation factor (VIF)?

For predictor $j$, regress it on all the other predictors and take that regression's $R_j^2$:

$$
\text{VIF}_j = \frac{1}{1 - R_j^2}
$$

$\text{VIF}_j = 1$ means no linear relation with the other predictors. Common rough flags are VIF above 5 or 10. VIF measures how much the variance of $\hat\beta_j$ is inflated by collinearity.

**Correction:** the compilation defines VIF as a ratio of "model variance" to the variance of a single-predictor model. That is not the definition; use the formula above.

---

## E. Distributions, CLT and resampling (20-23)

### 20. What is the Central Limit Theorem, and why is it important?

For i.i.d. draws with finite mean $\mu$ and finite variance $\sigma^2$, the sampling distribution of the sample mean approaches a normal distribution as $n$ grows:

$$
\bar X_n \;\approx\; N\!\left(\mu,\ \frac{\sigma^2}{n}\right)
$$

It matters because it lets us build confidence intervals and z/t tests for means without knowing the population's shape.

**Corrections:** the compilation says the mean "will be normally distributed" and calls it "the sample population". Say **approximately** normal, and say **sample mean**. It also leaves out the conditions: independent draws and a finite variance. Heavy-tailed distributions without finite variance (e.g. Cauchy) do not obey the CLT.

*Simulation check (code/30):* for samples from an Exponential distribution (skewness 2), the skewness of the sample mean falls from about 2 to about 0.63 at $n = 10$ and about 0.2 at $n = 100$.

### 21. What is the Law of Large Numbers, and how is it different from the CLT?

The LLN says the sample mean converges to the population mean as $n$ grows. The CLT describes the **shape and scale** of the fluctuations around that mean: they are approximately normal with standard deviation $\sigma/\sqrt{n}$.

**Correction:** the compilation says the sample mean, variance and standard deviation converge to the quantities they estimate. That is true for averages of i.i.d. quantities with finite expectation, but the LLN is usually stated for the sample mean; the variance claim needs finite variance.

### 22. Give examples of data that are not normally distributed.

- **Bernoulli / Binomial:** yes/no outcomes, number of conversions in $n$ visits.
- **Poisson:** counts of events per interval, such as calls per hour.
- **Exponential:** waiting times between events; right-skewed.
- **Log-normal:** incomes, claim sizes; right-skewed and positive.
- **Uniform:** random arrival position within a fixed window.

Why it matters: many summaries and tests assume normality, but for means the CLT often helps at moderate $n$. For skewed data, medians, rank tests or a distribution matched to the data (e.g. a Poisson GLM) may be better.

### 23. Why is resampling done?

Resampling reuses one sample to estimate the variability of a statistic or a model's performance.

- **Bootstrap:** draw samples of size $n$ **with replacement** from the data, recompute the statistic each time, and use the spread of the results for standard errors and confidence intervals.
- **Permutation test:** shuffle group labels to build the null distribution of a test statistic.
- **Cross-validation:** split the data into folds to estimate out-of-sample performance.

The compilation's description is broadly right, but it says the observations left out of a bootstrap sample can serve as a test set. That describes **out-of-bag** evaluation, which is a use of the bootstrap, not its definition.

---

## F. Describing data, outliers and missing values (24-27)

### 24. What is the difference between univariate, bivariate and multivariate analysis?

- **Univariate:** one variable at a time. Summaries: mean, median, mode, variance, range; plots: histogram, box plot.
- **Bivariate:** two variables and their relationship. Tools: scatter plot, correlation, cross-tabulation, simple regression.
- **Multivariate:** three or more variables together. Tools: multiple regression, PCA, clustering.

**Correction:** the compilation's Miscellaneous answer says multivariate data "contains more than one dependent variable". That is not required; multivariate just means several variables are analysed jointly.

### 25. What is the difference between long and wide data formats?

- **Wide:** one row per subject, with repeated measurements in separate columns (e.g. `score_week1`, `score_week2`).
- **Long:** one row per subject per measurement, with a column identifying the measurement (e.g. `week`, `score`).

Long format suits grouped summaries, mixed models and most plotting libraries; wide format suits paired comparisons and a compact view. In pandas, `melt` goes wide to long and `pivot` goes long to wide.

### 26. How should outliers be treated?

First decide **why** the value is extreme:
1. **Data error** (wrong unit, typo): correct it if possible, otherwise remove it and record why.
2. **Real but rare:** keep it, and consider robust methods (median, rank tests, robust regression) or report results with and without it.
3. **Heavy skew:** transform (log, Box-Cox) rather than delete.

Capping (winsorising) at a percentile is an option, but it changes the data, so state it. Replacing outliers with the mean is rarely a good idea because it shrinks variance artificially.

**Correction:** the compilation suggests replacing outliers with the mean or median, "standardizing the feature" to smooth outliers (standardising does not change which points are extreme relative to the rest), and dropping values. Investigate first; automatic removal can hide real effects.

### 27. How do you handle missing values, including variables with more than 30% missing?

Start with the **mechanism** (MCAR, MAR, MNAR; see [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md)), then choose:
- small fraction missing and MCAR: complete-case analysis may be acceptable;
- numeric: median imputation, or model-based imputation (regression, k-NN, multiple imputation);
- categorical: a separate "missing" category;
- always consider a **missingness indicator**, since missingness itself can be informative.

There is no universal 30% cutoff. Dropping a column depends on how predictive it is, whether the missingness is informative, and whether it can be recovered from the source.

**Correction:** the compilation says that for a large dataset you can "simply remove the rows with missing data" and use the rest to predict the values, and that for small datasets you impute with "the mean, median, or average". Dropping rows is only safe under MCAR, whatever the dataset size, and "mean, median, or average" repeats itself.

*Related puzzle from the compilation's later list:* "Missing values are spread within 1 standard deviation of the median. What percentage of data remains unaffected?" Assuming a normal distribution, about 68% lies within one SD of the centre, so about **32%** is unaffected. But the assumption drives the answer: for an Exponential distribution, about 81.6% of values lie within one SD of the **median**, so only about 18.4% would be unaffected (code/30). Also, "missing values spread along" a range is ambiguous.

---

## G. Experiments and time series (28-29)

### 28. Website visitors randomly receive coupon A, coupon B, or no coupon. Which analysis tells you whether coupons affect purchases?

It depends on the outcome:
- **Purchase yes/no (binary):** compare the three purchase **proportions** with a **chi-square test of independence** (or logistic regression with the coupon group as a predictor). To see which coupons differ, follow up with pairwise proportion tests and adjust for multiple comparisons.
- **Amount spent (numeric):** one-way ANOVA compares mean spend across the three groups, followed by post-hoc tests.

**Correction:** the compilation answers "one-way ANOVA" without asking what the outcome is. ANOVA assumes a numeric response; for a purchase decision, a chi-square test on proportions is the natural choice. Because visitors are **randomly** assigned, a difference can be read as a causal effect of offering the coupon, which is the key design point to mention.

### 29. How can time-series data be declared stationary?

A series is weakly stationary if its mean, variance and autocovariance depend only on the lag, not on time. Checks:
- plot the series and look for trend or changing variance;
- compare summary statistics across time windows;
- **ADF test:** null hypothesis = unit root (non-stationary); a small p-value supports stationarity;
- **KPSS test:** null hypothesis = stationary; a small p-value suggests non-stationarity.

The compilation's answer to this question is blank in the extracted text. Details are in [time_series_fundamentals.md](time_series_fundamentals.md).

---

## H. Coverage map of the compilation's statistics questions

| Compilation question | Where it is handled |
|---|---|
| Statistics Q1 CLT | Q20 (corrections) and [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md) |
| Statistics Q2 sampling methods | Q5 |
| Statistics Q3 Type I vs Type II | Q12 |
| Statistics Q4 regression coefficient, p-value, $R^2$ | Q15 |
| Statistics Q5 regression assumptions | Q16 |
| Statistics Q6 interaction | Q17 |
| Statistics Q7 selection bias | Q7 |
| Statistics Q8 non-Gaussian examples | Q22 |
| Data Science Q2, Q22–Q24 selection, sampling, survivorship, undercoverage bias | Q7–Q9 |
| Data Science Q5 long vs wide | Q25 |
| Data Science Q6, Q7 normal distribution, correlation and covariance | already covered in [distributions.md](distributions.md) and [descriptive_statistics_extras.md](descriptive_statistics_extras.md) |
| Data Science Q8 point estimate vs confidence interval | Q11 |
| Data Science Q9, Q10 A/B testing goal, p-value | Q10 and [ab_testing.md](ab_testing.md) |
| Data Science Q11–Q14 probability puzzles | Q1–Q4 (Q13 corrected) |
| Data Science Q15 power | Q13 |
| Data Science Q16 resampling | Q23 |
| Data Science Q20, Q21 LLN, confounding | Q21 and [causal_inference_practical.md](causal_inference_practical.md) |
| Data Analysis Q3 univariate/bivariate/multivariate; Miscellaneous Q3 | Q24 |
| Data Analysis Q5, Q6 cluster and systematic sampling | Q5, Q6 |
| Data Analysis Q8–Q10 false positives vs false negatives | Q14 |
| Machine Learning Q15, Q16 linear regression and its drawbacks | Q18 |
| Machine Learning Q20, Q22 outliers, missing values; Miscellaneous Q6 | Q26, Q27 |
| Machine Learning Q29 Box-Cox | already covered in [Round 9, Q16](interview_qa_distributions_and_applied_round9.md) |
| Miscellaneous Q11 stationarity | Q29 |
| Miscellaneous Q19 coupon experiment | Q28 |
| Top 100 ML: Type I/II, VIF, missing within 1 SD, sampling, outliers | Q12, Q19, Q27, Q5, Q26 |
