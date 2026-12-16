# Interview Questions from the Book, Round 4

> **Round 4 addition.** New questions drawn from *Practical Statistics for Data Scientists*, 2nd ed., in four styles: **conceptual**, **scenario**, **"interpret this result"** and **short calculation**. Answers are my own wording. Questions were checked against the existing banks ([PSDS 50](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md), [extended 45](interview_qa_extended.md), [Complete Statistics 38](interview_qa_complete_statistics.md), [conceptual](statistics_interview_questions.md), [Codebasics](codebasics_statistics_interview_questions.md)) to avoid repeats. Worked numbers come from [worked_examples_book_round4.md](worked_examples_book_round4.md).
>
> Flashcards for rapid revision are at the end: [Flashcards](#flashcards).

## Conceptual (1–30)

1. **Why does the book's taxonomy separate discrete from continuous numeric data, and why does it matter in software?** Because the type tells software which summaries, plots and encodings make sense. Counts are often modelled with Poisson or binomial models and plotted with bar-like histograms. Declaring a column categorical stops it being averaged or treated as ordered by accident.
2. **What is a trimmed mean, and how do you choose the trimming fraction?** Sort the data, drop a fixed fraction (for example 5–10%) from each end, and average the rest. Heavier trimming gives more robustness but uses less data. A 0% trim is the mean, and trimming towards 50% approaches the median.
3. **Why is the mean absolute deviation less robust than the MAD, even though both use absolute deviations?** The mean absolute deviation averages the absolute deviations, and an average is still pulled by extremes. The MAD takes the *median* of absolute deviations from the median, so up to half the data can be extreme before it breaks down.
4. **What does a density plot add over a histogram?** It estimates a smooth curve of the distribution, so the shape is less sensitive to bin edges. Its y-axis is density, meaning probability per unit, and the area under the curve is 1. The smoothing bandwidth plays the role of bin width.
5. **How do you read a boxplot's whiskers and outliers?** The box runs from Q1 to Q3 with the median inside. By the usual convention, whiskers extend to the most extreme point within 1.5 IQR of the box, and points beyond are plotted individually as potential outliers.
6. **Boxplot vs violin plot for comparing groups?** Both compare distributions across categories. A boxplot shows quartiles and outliers compactly. A violin adds the density shape on each side, which reveals bimodality or skew that quartiles hide.
7. **When is a weighted mean the right 'typical value'?** When observations have different importance: rows representing groups of different sizes (state rates weighted by population), measurements with different precision, or survey respondents with sampling weights.
8. **What is expected value used for with categorical or factor data?** To turn outcomes with probabilities into a single average payoff: $EV=\sum v_ip_i$. For example, an offer worth \$300 with probability 0.05 and \$50 with probability 0.15 is worth \$22.50 per customer on average.
9. **Why does the book say most data is not normally distributed, and when does normality still hold?** Real measurements are often skewed, bounded or heavy-tailed. Normality shows up mainly for *errors* and for *averages or totals* of many independent values (CLT), which is why inference about means can still use normal or t reference distributions.
10. **What does a QQ-plot show, and how do you read departures?** It plots the sorted data against the quantiles expected from a reference distribution, usually the normal. Points on a straight line mean a good fit. A curve bending up at the right means a heavy right tail, an S-shape means heavy or light tails on both sides.
11. **What is the difference between the t-distribution and the normal, and how does it change with degrees of freedom?** The t is bell-shaped and symmetric like the normal but has heavier tails, reflecting uncertainty in estimating $s$. With more degrees of freedom it approaches the normal. With few, its critical values are noticeably larger (for example $t_{0.975,5}=2.571$ vs 1.96).
12. **Poisson vs binomial for counts: how do you choose?** Use binomial for the number of successes in a fixed number of trials, such as clicks out of 1,000 impressions. Use Poisson for events in a time or space interval with no fixed upper limit, such as calls per hour. A binomial with large $n$ and small $p$ is approximately Poisson with $\lambda=np$.
13. **What does 'memoryless' mean for the exponential distribution?** The chance of waiting at least $t$ more units doesn't depend on how long you have already waited: $P(T>s+t\mid T>s)=P(T>t)$. It follows from a constant event rate.
14. **When would you use the Weibull instead of the exponential distribution?** When the event (hazard) rate changes with time, as with ageing equipment. The shape $\beta>1$ means increasing risk (wear-out), $\beta<1$ decreasing risk, and $\beta=1$ reduces to the exponential.
15. **What is the standard error of a statistic, in words?** The standard deviation of that statistic's sampling distribution: how much the statistic would typically vary if you repeated the sampling. For the mean it is $s/\sqrt n$.
16. **Bootstrap vs permutation: what is each designed for?** The bootstrap resamples *with replacement* from the observed data to estimate the sampling variability of a statistic (SE, CI). A permutation test pools groups and shuffles labels *without replacement* to build the null distribution of a difference for hypothesis testing.
17. **What is a bootstrap permutation test?** A variant of the permutation test where the reshuffled samples are drawn with replacement, as in the bootstrap. The book lists it alongside exhaustive and random permutation tests.
18. **Why does a permutation test not need a normality assumption?** Its null distribution is built from the data itself by reshuffling labels, which is valid whenever the group labels are exchangeable under the null. No formula for the sampling distribution is needed.
19. **What is alpha, and who chooses it?** Alpha is the threshold for calling a result statistically significant: the acceptable probability of a Type I error. The analyst chooses it before testing, commonly 0.05, or lower when false positives are costly.
20. **Why did the book say significance testing matters less for data science than for research publishing?** Data science usually aims at prediction or decisions on large data, where resampling, holdout evaluation and effect sizes are more useful than formal p-values. Recognising chance variation still matters, for example in A/B tests.
21. **What are degrees of freedom, intuitively?** The number of independent pieces of information left after estimating parameters. With $n$ observations and one estimated mean, deviations from that mean must sum to zero, leaving $n-1$ free values. They index the t, chi-square and F distributions.
22. **What does an ANOVA 'variance decomposition' tell you?** It splits total variation into parts attributable to the treatment groups, interaction effects (for multi-factor designs) and residual error, so you can see how much of the variation each source explains.
23. **Why does the book present a resampling approach to the chi-square test?** Shuffling the category labels and recomputing the chi-square statistic builds its null distribution directly. It avoids relying on the chi-square approximation, which is weak with small expected counts, and matches the data-science preference for resampling.
24. **Why can multi-arm bandits be preferable to A/B tests?** They shift traffic towards better-performing variants while the experiment runs, so fewer users see inferior treatments. They also handle many variants efficiently. The trade-off is less clean inference about effect sizes.
25. **What does 'prediction vs explanation' change about how you judge a regression?** For prediction, judge out-of-sample accuracy, and proxies are fine. For explanation, judge the coefficients, their uncertainty and whether confounders are controlled. The same fitted model can be good for one goal and poor for the other.
26. **Why is stepwise regression considered unreliable for inference?** It selects variables using the same data later used to test them. The selected model's p-values and $R^2$ are too optimistic, and small data changes can swap which variables are chosen.
27. **Why can polynomial regression behave badly, and what do splines fix?** A single high-degree polynomial is global, so fitting one region can cause wild oscillations elsewhere, especially near the edges. Splines fit low-degree pieces between knots and join them smoothly, giving local flexibility without global instability.
28. **What does a partial residual plot show?** The relationship between the response and one predictor after accounting for the other predictors. It helps spot nonlinearity in that predictor that a residuals-vs-fitted plot might hide.
29. **Why is naive Bayes often a good classifier even though its independence assumption is false?** Classification only needs the correct class to get the highest score, not accurate probabilities. Even with distorted probability estimates, the ranking of classes is often right, especially with many predictors or small data.
30. **What is Fisher's linear discriminant trying to maximize?** The separation between class means relative to the spread within classes, along a linear combination of the predictors. LDA assumes classes share a covariance structure and are roughly normal.

## Scenario questions (31–50)

31. **A product manager says the average session length rose from 4 to 6 minutes after a redesign, comparing this month with last month. What do you ask?** Was there a control group? Seasonality, marketing campaigns or traffic-mix changes could explain the rise. Ask for the distribution (mean vs median, outliers), the sample sizes and a CI, and ideally a randomized comparison.
32. **Your A/B test shows p = 0.048 after you checked results every day for two weeks. What is the concern?** Peeking. Repeated looks inflate the false-positive rate well above 5%. Use a fixed sample size from a power calculation, or a sequential testing method designed for continuous monitoring.
33. **A fraud model has 99.2% accuracy. Fraud is 0.5% of transactions. Is it good?** Not necessarily. Always predicting 'not fraud' gives 99.5% accuracy. Look at recall and precision on fraud, PR-AUC, and the cost of missed fraud vs false alarms.
34. **A survey of app users finds 85% are satisfied. Can you report this as customer satisfaction?** Only for respondents. Non-response and self-selection often favour strong opinions or happy users, and a larger sample won't remove that bias. Check response rates and who is missing.
35. **A data scientist tests 50 features against churn and finds 4 significant at 0.05. How do you assess this?** About 2.5 false positives are expected by chance if none matter. Apply FDR or Bonferroni corrections, validate on holdout data, or use target shuffling.
36. **After a training programme, the lowest-scoring employees improved the most. Is the programme effective?** Not proven. Selecting the lowest scorers guarantees improvement from regression to the mean. Compare with a control group of similarly low scorers who weren't trained.
37. **A linear regression predicts negative house prices for very small houses. What happened?** Possibly extrapolation below the training range, or a nonlinear relationship. Check the data range and residual or partial residual plots, and consider a transformation or splines.
38. **Two predictors are each insignificant in a multiple regression, but the model F-test is highly significant. Why?** The predictors are strongly correlated. Together they explain the outcome, but neither adds much *given* the other, so their individual SEs are large. Check VIF and test them jointly.
39. **Your KNN classifier does worse than logistic regression on raw data. What would you check first?** Scaling. KNN distances are dominated by large-scale features. Also check K, irrelevant features and the distance metric.
40. **A random forest's impurity importance ranks a customer-ID-like feature highly. Why might that be?** Impurity importance favours features with many distinct values, because they offer many possible split points. Use permutation importance on held-out data, and remove identifier columns.
41. **You need to target 5% of customers for a costly offer. Which evaluation chart helps, and how?** A gains or lift chart. Read off the share of responders captured in the top 5% and the lift over random targeting, then compare the expected revenue with the cost.
42. **Marketing wants to know which customers to send a discount to. Is a response model enough?** Not quite. A response model finds likely buyers, including those who would buy anyway. An uplift model, trained on A/B test data, targets people whose purchase depends on receiving the discount.
43. **You want to cluster customers using age, spend and 'plan type' (categorical). What distance do you use?** Gower's distance, which scales numeric differences to [0, 1], scores category mismatches as 0/1 and averages them. Then use hierarchical clustering or PAM.
44. **PCA on raw sensor data gives a first component explaining 99% of variance. Should you trust it?** Check units. If one sensor is measured on a much larger scale, it dominates PC1. Standardize the features and rerun.
45. **A logistic regression coefficient for 'days since last purchase' is −0.03. Explain it to a stakeholder.** Each extra day multiplies the odds of the outcome by $e^{-0.03}\approx0.97$, about a 3% decrease in odds per day, holding other variables fixed. It is an association, not necessarily a causal effect.
46. **An experiment compares four website layouts. Which analysis do you start with?** One-way ANOVA (or a permutation version) as an omnibus test, followed by Tukey HSD to find which pairs differ. If traffic is costly, a multi-arm bandit can reduce exposure to weak layouts.
47. **You have 12 observations in a 2×2 table, with expected counts around 3. Which test?** Fisher's exact test, or a resampling chi-square test. The chi-square approximation is unreliable with expected counts below about 5.
48. **A colleague removes every point with a large residual before refitting. What is the risk?** Influential or unusual points may be genuine and informative, and removing them biases the fit and understates uncertainty. Investigate each one (error, anomaly, real) and report sensitivity.
49. **A regression has a funnel-shaped residual plot. What does it mean, and what can you do?** Heteroskedasticity: error variance changes with the fitted value. Coefficients stay unbiased, but SEs, p-values and intervals are wrong. Use robust SEs, weighted least squares, or a transformation such as log.
50. **You want the uncertainty of the 90th percentile of delivery times. No formula is handy. What do you do?** Bootstrap: resample the delivery times with replacement many times, compute the 90th percentile each time, and take the SD of those values as the SE, or the 2.5th and 97.5th percentiles as a 95% CI.

## Interpret this result (51–65)

51. **An A/B test reports 'lift 5%, 95% CI −1% to 11%'. What do you conclude?** The interval includes zero (and negative values), so the data are consistent with no effect. It is also consistent with a lift as large as 11%. The test is inconclusive, probably underpowered; don't call it 'no difference'.
52. **A regression output shows $R^2=0.12$ but the slope p-value is $10^{-20}$. Is that contradictory?** No. With very large $n$, even a weak relationship is estimated precisely, so it is highly significant. $R^2$ measures strength, p measures evidence against zero. For prediction, 12% explained may still be useful or not, depending on the context.
53. **A coefficient's 95% CI is (0.8, 12.5). What does it say?** The effect is positive and significant at 5%, but its size is poorly pinned down: it could be small or large. Collect more data if the magnitude matters.
54. **A chi-square test on 2 million rows gives p < 0.001 with Cramér's V = 0.02. What does that mean?** There is strong evidence of *some* association, but it is tiny in size. With huge samples, trivially small associations become significant. Report the effect size.
55. **The residuals-vs-fitted plot shows a U-shaped pattern. What does it suggest?** Nonlinearity: the linear model misses curvature. Try transforming a predictor, adding polynomial or spline terms, or a nonlinear model.
56. **A model's ROC AUC is 0.5. What does that mean?** Its ranking is no better than random: a random positive is scored above a random negative half the time. AUC below 0.5 means the ranking is reversed.
57. **A classifier's top decile has lift 1.0. What does that tell you?** The top 10% scored by the model contains no more positives than a random 10%. The model adds nothing for targeting at that depth.
58. **A Shapiro–Wilk test on 100,000 residuals gives p < 0.001. Must you abandon linear regression?** Not necessarily. With large $n$, trivial departures from normality are significant. Look at the QQ-plot; for prediction, normality barely matters, and for inference the CLT protects coefficient estimates when $n$ is large.
59. **A bootstrap distribution of the median is noticeably skewed. Which interval would you think about?** Percentile intervals can be off when the bootstrap distribution is skewed or biased. Consider a BCa interval, which adjusts for bias and skewness, or report the skewness.
60. **PCA output: explained variance ratios 0.45, 0.30, 0.20, 0.05. How many components would you keep for visualization? For 95% variance?** Two or three for visualization (75% or 95%). Three components reach exactly 95%, so keep three.
61. **A K-means silhouette score is 0.15. What does it suggest?** Weak, overlapping clusters. The structure may be weak, K may be wrong, or the clusters may not be spherical. Try other K, other methods, and check stability.
62. **A logistic model's predicted probabilities are all between 0.45 and 0.55, yet AUC is 0.80. Is that possible?** Yes. AUC depends only on ranking. Probabilities can be compressed into a narrow range (poor calibration) while still ordering cases well.
63. **A paired t-test gives p = 0.20, but the unpaired test on the same before/after data gives p = 0.01. Which do you trust?** The paired test. The unpaired test ignores that measurements come from the same subjects and is not valid here. Pairing is part of the design.
64. **Two groups have means 10.0 and 10.2 with p = 0.04. The business cares about differences above 1. What do you report?** The difference is statistically significant but practically negligible. Report the effect size (0.2) and its CI against the business threshold.
65. **A dendrogram shows two large branches that merge only at a very high distance. What does it suggest?** Two well-separated groups, with smaller sub-groups inside them. Cutting the tree just below that merge gives two clusters.

## Short calculations (66–80)

66. **Ten daily sales values are 120, 135, 128, 140, 132, 125, 138, 130, 145 and 900. Give the mean, median and 10% trimmed mean.** Mean 209.3, median 133.5, 10% trimmed mean 134.125. The outlier dominates the mean only.
67. **For values 23, 25, 27, 24, 26, 25, 28, 22, 24, 60, compare the SD with $1.4826\times$ MAD.** SD = 11.25; MAD = 1.5, so $1.4826\times1.5=2.22$. The robust spread is about five times smaller.
68. **An offer gives \$300 with probability 0.05, \$50 with probability 0.15 and \$0 otherwise. What is its expected value?** $300\times0.05+50\times0.15=\$22.50$.
69. **If $n=100$ gives a certain SE, what $n$ halves it? What $n$ cuts it to a tenth?** 400 (4×) and 10,000 (100×), because SE scales with $1/\sqrt n$.
70. **In 20 trials with success probability 0.3, what are the mean and SD of the number of successes?** Mean $np=6$; SD $\sqrt{np(1-p)}=\sqrt{4.2}\approx2.05$.
71. **Events arrive at 4 per hour (Poisson). What is the probability of no events in an hour?** $e^{-4}\approx0.0183$.
72. **Control converts 210 of 5,000 users and treatment 260 of 5,000. Compute the relative lift and say whether it is significant.** Lift $=5.2\%/4.2\%-1=23.8\%$. Two-proportion $z\approx2.36$, $p\approx0.018$, so yes at 5%. The 95% CI for the absolute difference is about 0.17 to 1.83 percentage points.
73. **How many users per arm are needed to detect a conversion change from 4.2% to 5.2% with 80% power at $\alpha=0.05$?** About 7,012 per arm.
74. **You run 20 independent tests at $\alpha=0.05$, all nulls true. What is the chance of at least one false positive?** $1-0.95^{20}\approx0.64$.
75. **Group A: 12, 15, 14, 18. Group B: 9, 11, 13, 10. How many exhaustive permutations are there, and what is the exact two-sided p?** $\binom{8}{4}=70$ splits; $p=4/70\approx0.057$.
76. **A confusion matrix has TP 40, FN 10, FP 30, TN 920. Compute accuracy, precision and recall.** Accuracy 0.96, precision $40/70\approx0.571$, recall $40/50=0.80$.
77. **Naive Bayes: prior $P(D)=0.3$; $P(\text{late}\mid D)=0.6$, $P(\text{high}\mid D)=0.7$; $P(\text{late}\mid\text{paid})=0.1$, $P(\text{high}\mid\text{paid})=0.3$. Find $P(D\mid\text{late},\text{high})$.** $0.3\times0.42=0.126$; $0.7\times0.03=0.021$; $0.126/(0.126+0.021)\approx0.857$.
78. **Eight records ranked by score have labels 1, 1, 0, 1, 0, 1, 0, 0. Compute the AUC.** Of 16 positive–negative pairs, the positive ranks higher in 13, so AUC $=13/16=0.8125$.
79. **A node contains 25% class-1 cases. Compute its Gini impurity and entropy.** Gini $=1-0.25^2-0.75^2=0.375$; entropy $=-(0.25\log_2 0.25+0.75\log_2 0.75)\approx0.811$ bits.
80. **Three people: (25, 30k, A), (40, 80k, B), (30, 35k, A). Ranges are 15 years and 50k. Compute the Gower distance between persons 1 and 3.** $(5/15+5000/50000+0)/3=(0.333+0.1)/3\approx0.144$.

## Flashcards

92 cards with one-line answers. Cover the right column and test yourself.

| # | Front | Back |
|---|---|---|
| 1 | Robust location estimates? | Median, trimmed mean, weighted median |
| 2 | Robust spread estimates? | MAD, IQR, percentiles |
| 3 | SD-equivalent of MAD for normal data? | $1.4826\times$ MAD |
| 4 | Plot for millions of (x, y) points? | Hexagonal binning or contour plot |
| 5 | Numeric vs categorical plot? | Side-by-side boxplots or violin plots |
| 6 | Two categorical variables? | Contingency table |
| 7 | Pearson r = 0 means? | No *linear* association; nonlinear links possible |
| 8 | Correlation robust to outliers? | Spearman or Kendall rank correlation |
| 9 | Expected value? | $\sum v_ip_i$ |
| 10 | Big biased sample? | Precisely wrong; size doesn't fix bias |
| 11 | Sampling distribution? | Distribution of a statistic over repeated samples |
| 12 | SE of the mean? | $s/\sqrt n$ |
| 13 | Halve the SE? | Four times the sample size |
| 14 | CLT applies to? | Sample means and sums, not the raw data |
| 15 | Bootstrap resampling? | With replacement, same size as the sample |
| 16 | Bootstrap fails to? | Fix bias or small-sample lack of information |
| 17 | Percentile bootstrap CI? | Middle part of bootstrap statistics, e.g. 2.5th–97.5th percentiles |
| 18 | 95% CI meaning? | 95% of intervals built this way cover the parameter |
| 19 | Long tails risk? | Normal model underestimates extreme events |
| 20 | t vs normal? | Heavier tails; approaches normal as df grows |
| 21 | Binomial mean and variance? | $np$ and $np(1-p)$ |
| 22 | Poisson mean and variance? | Both $\lambda$ |
| 23 | Time between Poisson events? | Exponential, mean $1/\lambda$ |
| 24 | Changing failure rate? | Weibull distribution |
| 25 | Memoryless distribution? | Exponential |
| 26 | Null hypothesis? | No effect; differences are due to chance |
| 27 | p-value? | P(result at least as extreme as observed given H0 true) |
| 28 | Alpha? | Pre-set significance threshold, often 0.05 |
| 29 | Type I error? | Rejecting a true null (false positive) |
| 30 | Type II error? | Failing to reject a false null (missed effect) |
| 31 | Power? | $1-\beta$: probability of detecting a true effect |
| 32 | Power analysis inputs? | Effect size, sample size, alpha, power |
| 33 | Permutation test? | Shuffle pooled labels, recompute statistic, compare |
| 34 | Exhaustive permutation? | All possible label assignments; exact p |
| 35 | One-tailed vs two-tailed? | One direction vs either direction; decide in advance |
| 36 | Alpha inflation? | More tests → higher chance of false positives |
| 37 | Bonferroni? | Test each at $\alpha/m$ |
| 38 | FDR? | Control expected share of false discoveries (e.g. BH) |
| 39 | df for sample variance? | $n-1$ |
| 40 | Dummies for P levels? | $P-1$ with an intercept |
| 41 | ANOVA statistic? | $F=$ between-group variance / within-group variance |
| 42 | After significant ANOVA? | Post-hoc test such as Tukey HSD |
| 43 | Chi-square statistic? | $\sum(O-E)^2/E$ |
| 44 | Small expected counts? | Fisher's exact or resampling test |
| 45 | Bandit advantage? | Shifts traffic to better arms during the test |
| 46 | Control group purpose? | Separate treatment effect from other changes |
| 47 | Regression fitted by? | Least squares (minimize squared residuals) |
| 48 | Residual? | Observed − fitted |
| 49 | Prediction vs explanation? | Accuracy of fitted values vs meaning of coefficients |
| 50 | RMSE? | Root mean squared error |
| 51 | Adjusted $R^2$? | $R^2$ penalized for number of predictors |
| 52 | AIC? | $2P+n\log(RSS/n)$; lower is better |
| 53 | Cross-validation? | Rotate held-out folds to estimate out-of-sample error |
| 54 | Extrapolation danger? | Predictions outside the data range may be wrong |
| 55 | CI vs prediction interval? | Mean/coefficient vs a single new observation; PI wider |
| 56 | Weighted regression use? | Different precision, or rows representing many cases |
| 57 | High-cardinality factor? | Group levels, e.g. by median residual |
| 58 | VIF? | $1/(1-R_j^2)$; multicollinearity measure |
| 59 | Confounder? | Omitted variable affecting predictor and outcome |
| 60 | Interaction? | Effect of one predictor depends on another |
| 61 | Heteroskedasticity? | Non-constant error variance |
| 62 | Leverage? | How extreme a point's predictor values are (hat value) |
| 63 | Spline? | Piecewise polynomials joined smoothly at knots |
| 64 | GAM? | Additive smooth functions with automatic smoothness |
| 65 | Naive Bayes assumption? | Predictors independent given the class |
| 66 | Logistic link? | Logit: $\log(p/(1-p))$ |
| 67 | Odds ratio from coefficient? | $e^{b}$ |
| 68 | Precision? | $TP/(TP+FP)$ |
| 69 | Recall? | $TP/(TP+FN)$ |
| 70 | Specificity? | $TN/(TN+FP)$ |
| 71 | AUC? | P(random positive ranked above random negative) |
| 72 | Lift? | Response rate in top slice / overall response rate |
| 73 | Uplift? | Predicted response difference between treatment and control per person |
| 74 | Imbalanced data fixes? | Undersampling, oversampling, weights, SMOTE, cost-based cutoff |
| 75 | KNN needs? | Scaling, distance metric, choice of K |
| 76 | Mahalanobis distance? | Distance accounting for correlation via covariance matrix |
| 77 | Gini impurity? | $1-\sum p_k^2$ |
| 78 | Tree overfitting control? | Limit depth, prune, minimum leaf size |
| 79 | Bagging? | Average models on bootstrap samples |
| 80 | Random forest extra randomness? | Random subset of predictors at each split |
| 81 | OOB error? | Error on rows left out of each tree's bootstrap sample |
| 82 | Boosting? | Sequential models correcting earlier errors |
| 83 | Permutation importance? | Performance drop after shuffling a feature |
| 84 | PCA components? | Uncorrelated directions of maximum variance |
| 85 | Scale before PCA? | Yes, unless units are already comparable |
| 86 | Correspondence analysis? | PCA-like biplot for categorical contingency tables |
| 87 | K-means step? | Assign to nearest centre, recompute centres, repeat |
| 88 | Elbow method? | Pick K where inertia stops dropping sharply |
| 89 | Dendrogram? | Tree showing hierarchical merges |
| 90 | Ward linkage? | Merge that minimizes within-cluster variance increase |
| 91 | Model-based clustering? | Mixture of distributions; choose clusters by BIC |
| 92 | Gower distance? | Mixed-type distance scaled to [0, 1] per variable |

---

[ROADMAP](ROADMAP.md) · [Must-know concepts](MUST_KNOW_CONCEPTS.md) · [Decision guide](which_test_or_method.md) · [Pitfalls](statistics_pitfalls.md)
