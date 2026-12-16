# Worked Numerical Examples from the Book (Round 4)

> **Round 4 addition.** Step-by-step calculations for ideas in *Practical Statistics for Data Scientists*, 2nd ed. (PSDS), chapters 1–7. Every number was computed by me, and the three scripts reproduce them:
> - [code/20_worked_examples_descriptive.py](code/20_worked_examples_descriptive.py)
> - [code/21_worked_examples_inference.py](code/21_worked_examples_inference.py)
> - [code/22_worked_examples_ml_unsupervised.py](code/22_worked_examples_ml_unsupervised.py)
>
> The datasets are small and illustrative, so you can redo each example by hand. They don't repeat the examples in [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md) or [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md).

## Contents

**Chapters 1–2 (code/20)**
1. [Location estimates, including the weighted median](#1-location-estimates)
2. [Variability: SD vs robust measures](#2-variability)
3. [Frequency tables and bin width](#3-frequency-tables)
4. [Correlation caveats](#4-correlation-caveats)
5. [Expected value](#5-expected-value)
6. [Contingency table and Cramér's V](#6-contingency-table)
7. [Bootstrap CI for a median](#7-bootstrap-ci-for-a-median)
8. [SE and sample size](#8-standard-error-and-sample-size)
9. [Binomial, Poisson, exponential, Weibull](#9-distributions)
10. [Long tails](#10-long-tails)
11. [Non-response bias](#11-non-response-bias)
12. [CLT in action](#12-clt-in-action)

**Chapters 3–4 (code/21)**
13. [A/B test on proportions](#13-ab-test-on-proportions)
14. [Sample size and power](#14-sample-size-and-power)
15. [Exhaustive permutation test](#15-exhaustive-permutation-test)
16. [Multiple-testing corrections](#16-multiple-testing-corrections)
17. [ANOVA with effect size and Tukey](#17-anova)
18. [Chi-square: resampling vs theory vs Fisher](#18-chi-square-three-ways)
19. [Why degrees of freedom are $n-1$](#19-degrees-of-freedom)
20. [Regression by hand, CI vs prediction interval, extrapolation](#20-regression-by-hand)
21. [Correlated predictors: a sign flip](#21-correlated-predictors)
22. [Confounding by an omitted variable](#22-confounding)
23. [Weighted regression](#23-weighted-regression)
24. [Heteroskedasticity and robust SEs](#24-heteroskedasticity)

**Chapters 5–7 (code/22)**
25. [Confusion-matrix metrics](#25-confusion-matrix-metrics)
26. [Naive Bayes posterior by hand; classifier comparison](#26-naive-bayes)
27. [Logistic odds ratios](#27-logistic-odds-ratios)
28. [AUC by hand, gains and lift](#28-auc-and-lift)
29. [Imbalance, cutoffs and costs](#29-imbalance-and-cutoffs)
30. [KNN: scaling, K and distances](#30-knn)
31. [Trees, forests and variable importance](#31-trees-and-forests)
32. [PCA and scaling](#32-pca)
33. [Clustering: K, linkage and scaling](#33-clustering)
34. [Gower's distance](#34-gowers-distance)
35. [Correspondence analysis input](#35-correspondence-analysis)

---

## 1. Location estimates

Daily sales: 120, 135, 128, 140, 132, 125, 138, 130, 145, **900**.

- **Mean:** $\bar x = 2093/10 = 209.3$. The one huge day pulls it far above every normal day.
- **Median:** the sorted middle values are 132 and 135, so $(132+135)/2 = 133.5$.
- **10% trimmed mean:** drop the smallest (120) and largest (900), then average the other 8: $1073/8 = 134.125$.

**Weighted estimates.** Illustrative state murder rates 3.1, 2.0, 4.4, 5.7, 3.6, 5.3, 6.8, 4.0, 7.1, 5.6, with populations 0.7, 2.1, 3.0, 5.8, 6.4, 9.7, 12.9, 19.4, 29.0, 39.5 million.

| Estimate | Value |
|---|---|
| Mean | 4.76 |
| Weighted mean $\sum w_ix_i/\sum w_i$ | **5.60** |
| Median | 4.85 |
| Weighted median | **5.6** |

For the weighted median, sort the rates and add up the population weights. The cumulative shares are 0.016, 0.022, 0.072, 0.223, 0.246, 0.321, **0.629**, … The share first passes 0.5 at rate 5.6. The big states pull both weighted estimates up.

**Takeaway:** report the median or a trimmed mean alongside the mean when outliers exist. Use weights when rows stand for different numbers of people.

## 2. Variability

Values: 23, 25, 27, 24, 26, 25, 28, 22, 24, **60**.

| Measure | Value | Robust? |
|---|---|---|
| SD $s=\sqrt{\sum(x_i-\bar x)^2/(n-1)}$ | 11.25 | no |
| Range | 38 | no |
| MAD $=\operatorname{median}\lvert x_i-\tilde x\rvert$ | 1.5 | yes |
| $1.4826\times$ MAD (SD-equivalent for normal data) | 2.22 | yes |
| IQR $=Q_3-Q_1$ | 2.75 | yes |

The SD says "typical spread ≈ 11", but nine of the ten values lie within 22–28. The robust measures describe the bulk of the data. The single outlier inflates the SD by a factor of about 5.

## 3. Frequency tables

Ages of 20 customers: 19, 22, 23, 25, 27, 28, 29, 31, 33, 34, 35, 36, 38, 41, 43, 45, 48, 52, 57, 63.

| Bins | Counts |
|---|---|
| (0,25], (25,35], (35,45], (45,70] | 3, 7, 5, 5 |
| (0,20], (20,30], (30,40], (40,50], (50,60], (60,70] | 1, 6, 6, 4, 2, 1 |

The same data looks like a single peak on the left or a gentle decline, depending on the bin width. Try several bin widths, and use a density plot (KDE) as a smoothed alternative (PSDS Ch. 1).

## 4. Correlation caveats

- **Curved relationship.** For the parabola $y=x^2$ on 13 evenly spaced points in $[-3,3]$, Pearson $r=0.000$ and Spearman $\rho=0.000$. There is a perfect relationship, yet both coefficients say "none". Always plot.
- **One outlier.** Ten points on a line give $r=0.993$. Move the last point down to $-15$ and $r$ drops to $0.026$. Spearman only drops to $0.445$, because ranks limit how far one point can move.

## 5. Expected value

A promotion gives a \$300 prize with probability 0.05, a \$50 prize with probability 0.15, and nothing otherwise.

$$EV = 300(0.05)+50(0.15)+0(0.80)=\$22.50$$

This is the average cost per signup, and the basis for deciding whether the promotion pays off.

## 6. Contingency table

| Channel | No buy | Buy | Buy rate |
|---|---|---|---|
| Web | 120 | 30 | 20% |
| App | 60 | 90 | 60% |

Row percentages make the comparison easy. The association is strong: $\chi^2=50.0$ and Cramér's $V=\sqrt{\chi^2/(n\cdot\min(r-1,c-1))}=\sqrt{50/300}=0.408$.

## 7. Bootstrap CI for a median

200 values were drawn from a log-normal distribution. The sample median is 49.90.

1. Draw 200 values **with replacement** from the sample and compute the median.
2. Repeat 5,000 times.
3. The bootstrap SE is the SD of those medians: 2.14.
4. The 95% percentile interval runs from the 2.5th to the 97.5th percentile: **(46.92, 55.35)**.

There is no simple formula for the SE of a median, which is why the book recommends the bootstrap for "any statistic".

## 8. Standard error and sample size

$SE=s/\sqrt n$, so the SE shrinks with the square root of $n$:

| $n$ | $1/\sqrt n$ |
|---|---|
| 100 | 0.100 |
| 400 | 0.050 |
| 1,600 | 0.025 |

Halving the SE needs **4×** the data. Cutting it to a tenth needs **100×**. This is the "size versus quality" trade-off: once the sample is reasonably large, improving the sampling design usually beats collecting more data.

## 9. Distributions

- **Binomial** ($n=20$, $p=0.3$):
  - $P(X=6)=\binom{20}{6}0.3^6\,0.7^{14}=0.192$
  - $P(X\ge10)=0.048$
  - mean $np=6$, SD $\sqrt{np(1-p)}=2.05$
- **Poisson** ($\lambda=4$ per hour): $P(X=0)=e^{-4}=0.018$, $P(X\le2)=0.238$, $P(X\ge8)=0.051$.
- **Exponential** (mean wait $1/\lambda=15$ min): $P(T>30\text{ min})=e^{-2}=0.135$. After already waiting an hour, the chance of waiting another 30 minutes is still 0.135. This is the **memoryless** property.
- **Weibull:** the survival beyond 1 and 2 characteristic lifetimes depends on the shape $\beta$.

| $\beta$ | $P(T>1)$ | $P(T>2)$ | Meaning |
|---|---|---|---|
| 0.8 | 0.368 | 0.175 | risk falls with age |
| 1.0 | 0.368 | 0.135 | constant risk (exponential) |
| 2.5 | 0.368 | 0.003 | wear-out: risk rises with age |

## 10. Long tails

Compare the chance of being more than 4 SD from the mean:

| Distribution | $P(\lvert X\rvert>4\text{ SD})$ |
|---|---|
| Normal | 0.00006 |
| $t_3$ scaled to SD 1 | **0.00617** |

That is about 100 times more likely. If returns or losses follow a heavy-tailed distribution, a normal model badly underestimates extreme events ("black swans").

## 11. Non-response bias

In a simulation of 100,000 customers, the true mean satisfaction is 5.98. Customers who are more satisfied are more likely to answer the survey, and the response rate is 50%. The mean among respondents is **7.18**.

Sending the survey to ten times as many customers would estimate 7.18 more precisely, but still wrongly. **Bias is not cured by size** (PSDS Ch. 2).

## 12. CLT in action

Sample means of exponential (strongly skewed) data:

| $n$ | Skewness of means | SD of means | Theory $1/\sqrt n$ |
|---|---|---|---|
| 1 | 1.96 | 0.996 | 1.000 |
| 5 | 0.88 | 0.446 | 0.447 |
| 30 | 0.38 | 0.182 | 0.183 |
| 100 | 0.20 | 0.100 | 0.100 |

The means become more symmetric as $n$ grows, while the data itself stays skewed. The SD of the means follows $1/\sqrt n$.

---

## 13. A/B test on proportions

Control: 210 conversions out of 5,000 (4.2%). Treatment: 260 out of 5,000 (5.2%).

1. Pooled proportion: $\hat p=(210+260)/10000=0.047$.
2. Test statistic:

$$z=\frac{0.052-0.042}{\sqrt{0.047\cdot0.953\,(1/5000+1/5000)}}=\frac{0.010}{0.00423}=2.36$$

3. Two-sided $p=0.018$.
4. The relative lift is $0.052/0.042-1=23.8\%$.
5. The 95% CI for the absolute difference (unpooled SE) is **(0.0017, 0.0183)**. That is +0.17 to +1.83 percentage points, a wide range for planning.

**Interpret:** the result is significant, but the plausible lift ranges from tiny to large. Report the CI, not only the p-value.

## 14. Sample size and power

To detect a rise from 4.2% to 5.2% with 80% power at $\alpha=0.05$ (two-sided) you need **7,012 users per arm**. Detecting a smaller rise, from 4.2% to 4.7%, needs **26,679 per arm**.

Halving the minimum detectable effect roughly quadruples the sample size. The four linked quantities are effect size, sample size, power and alpha; fixing any three determines the fourth.

## 15. Exhaustive permutation test

Group A: 12, 15, 14, 18 (mean 14.75). Group B: 9, 11, 13, 10 (mean 10.75). Observed difference: 4.0.

- There are $\binom{8}{4}=70$ ways to split the 8 values into two groups of 4.
- Count the splits whose absolute difference is at least 4.0. There are 4 of them, so the two-sided $p=4/70=0.057$.
- A random permutation test with 5,000 shuffles gives $p\approx0.054$.

With tiny samples, the exhaustive version is cheap and exact. With larger samples, random shuffling approximates it. At $\alpha=0.05$ this result is "not significant", but the samples are tiny.

## 16. Multiple-testing corrections

The chance of at least one false positive in $m$ independent true-null tests is $1-0.95^m$:

| $m$ | P(≥1 false positive) | Bonferroni $\alpha/m$ |
|---|---|---|
| 1 | 0.050 | 0.050 |
| 5 | 0.226 | 0.010 |
| 20 | 0.642 | 0.0025 |
| 100 | 0.994 | 0.0005 |

Eight p-values, adjusted:

| Raw p | Bonferroni | Holm | BH (FDR) |
|---|---|---|---|
| 0.001 | 0.008 | 0.008 | 0.008 |
| 0.008 | 0.064 | 0.056 | 0.032 |
| 0.020 | 0.160 | 0.120 | 0.053 |
| 0.041 | 0.328 | 0.205 | 0.072 |
| 0.045 | 0.360 | 0.205 | 0.072 |
| 0.090 | 0.720 | 0.270 | 0.120 |
| 0.300 | 1.000 | 0.600 | 0.343 |
| 0.550 | 1.000 | 0.600 | 0.550 |

- At 0.05, Bonferroni and Holm keep only the first result.
- BH keeps the first two. It controls the expected *share* of false discoveries, so it is less strict and suits screening many hypotheses.

## 17. ANOVA

Three groups of 5: A 23, 25, 21, 24, 22 · B 28, 30, 27, 29, 26 · C 24, 26, 25, 23, 27.

- $F=12.67$, $p=0.0011$.
- Effect size $\eta^2=SS_B/SS_T=0.679$: about 68% of the total variation is between groups.
- Tukey HSD: A–B $p=0.0008$, B–C $p=0.028$, A–C $p=0.155$. So B differs from both, and A and C are not distinguishable.

## 18. Chi-square three ways

| | Yes | No |
|---|---|---|
| Group 1 | 14 | 6 |
| Group 2 | 5 | 15 |

- Every expected count is 9.5 or 10.5.
- $\chi^2=8.12$ with $df=1$, and the theory p-value is 0.0044.
- Resampling p-value (shuffle the column labels 10,000 times): 0.0114.
- Fisher exact p-value: 0.0104.

The resampling and exact answers agree closely. The chi-square approximation is a bit anti-conservative here, so with small counts prefer the exact or resampling result.

## 19. Degrees of freedom

Draw 200,000 samples of $n=5$ from $N(0,1)$. The average of $\sum(x_i-\bar x)^2$ is **4.006**, which is $n-1$, not $n$.

Deviations are measured from the sample mean, which is fitted to the same data, so one degree of freedom is "used up". That is why the variance divides by $n-1$, and why a factor with $P$ levels gets $P-1$ dummies.

## 20. Regression by hand

$x = 1..8$, $y = 2.1, 3.9, 6.2, 7.8, 10.1, 11.9, 14.2, 15.8$.

$$\hat b_1=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}=1.986,\qquad \hat b_0=\bar y-\hat b_1\bar x=0.064$$

$R^2=0.9988$ and RMSE $=0.155$.

| $x$ | Predicted | 95% CI for the mean | 95% prediction interval |
|---|---|---|---|
| 4.5 | 9.00 | (8.85, 9.15) | (8.54, 9.46) |
| 12 | 23.89 | (23.36, 24.42) | (23.21, 24.58) |

- The prediction interval is about 3 times wider than the CI for the mean, because it includes individual variation.
- At $x=12$ both intervals are narrow only because the line is *assumed* to continue. $x=12$ is outside the data range (1–8), so this is **extrapolation**.

## 21. Correlated predictors

Simulated house data: 300 houses, with $\operatorname{corr}(\text{size},\text{bedrooms})=0.89$.

| Model | Bedrooms coefficient |
|---|---|
| price ~ bedrooms | **+59.5** |
| price ~ size + bedrooms | **−13.2** (size +0.20 per sq ft) |

Once size is held fixed, an extra bedroom means smaller rooms, so the coefficient turns negative. The VIF of both predictors is about 5, a warning that the individual coefficients are unstable. Interpret coefficients *given the other variables in the model*.

## 22. Confounding

Price depends on size *and* neighbourhood.

| Model | Size coefficient (per sq ft) |
|---|---|
| Without neighbourhood | 0.211 |
| With neighbourhood | **0.101** (true value 0.10) |

Leaving out the neighbourhood roughly doubles the apparent effect of size, because bigger houses also sit in expensive areas.

## 23. Weighted regression

Six group averages, with group sizes 50, 40, 30, 10, 5 and 2:

| Method | Slope |
|---|---|
| OLS (every row counts equally) | 1.994 |
| WLS (weight = group size) | 2.038 |

WLS lets the well-measured large groups count more. The book also uses inverse-variance weights when observations differ in precision, for example older sales being less reliable.

## 24. Heteroskedasticity

Errors grow with $x$ (SD $=0.6x$).

- Breusch–Pagan $p\approx4\times10^{-9}$.
- The classical slope SE is 0.097, but the HC3 robust SE is **0.118**.

Classical SEs, and the p-values and intervals built from them, are too optimistic here. Use robust SEs, WLS or a transformation.

---

## 25. Confusion-matrix metrics

$TP=40$, $FN=10$, $FP=30$, $TN=920$ (1,000 cases, 5% positive).

| Metric | Formula | Value |
|---|---|---|
| Accuracy | $(TP+TN)/n$ | 0.960 |
| Baseline (always negative) | | 0.930 |
| Recall / sensitivity | $TP/(TP+FN)$ | 0.800 |
| Specificity | $TN/(TN+FP)$ | 0.968 |
| Precision | $TP/(TP+FP)$ | 0.571 |
| F1 | $2PR/(P+R)$ | 0.667 |

96% accuracy is only 3 points above doing nothing. Precision shows that 43% of the alarms are false.

## 26. Naive Bayes

Prior $P(\text{default})=0.3$. Given default, $P(\text{late})=0.6$ and $P(\text{high utilisation})=0.7$. Given paid, they are 0.1 and 0.3.

$$P(D\mid L,H)=\frac{0.3\cdot(0.6\cdot0.7)}{0.3\cdot0.42+0.7\cdot0.03}=\frac{0.126}{0.147}=0.857$$

The "naive" step is multiplying the likelihoods as if the features were independent given the class.

Breast-cancer data, 30% test split:

| Model | Accuracy | AUC | Log loss |
|---|---|---|---|
| Gaussian NB | 0.924 | 0.977 | **1.090** |
| LDA | 0.953 | 0.986 | 0.157 |
| Logistic regression | 0.959 | 0.996 | 0.085 |

Naive Bayes ranks well (AUC 0.977), but its probabilities are overconfident (high log loss). Don't read them as calibrated risks.

## 27. Logistic odds ratios

Logistic regression on standardized breast-cancer features. The largest coefficients:

| Feature | Coefficient | Odds ratio per SD $=e^{b}$ |
|---|---|---|
| radius error | −1.078 | 0.340 |
| worst texture | −1.075 | 0.341 |
| mean concave points | −1.012 | 0.364 |
| worst radius | −0.997 | 0.369 |

(In sklearn's coding, class 1 is "benign".) A one-SD rise in "radius error" multiplies the odds of the positive class by about 0.34, i.e. lowers them by about 66%.

## 28. AUC and lift

Eight records, ordered by score: labels 1, 1, 0, 1, 0, 1, 0, 0. Of the $4\times4=16$ positive–negative pairs, the positive ranks higher in 13, so $\text{AUC}=13/16=0.812$, matching sklearn. AUC is the probability that a random positive is scored above a random negative.

Model on 10%-positive data (base rate 0.103):

| Top share contacted | Share of all positives captured | Lift |
|---|---|---|
| 10% | 66.7% | **6.67** |
| 20% | 80.7% | 4.03 |
| 50% | 96.1% | 1.92 |

Lift = response rate in the top slice ÷ overall rate. AUC is 0.920 and PR-AUC is 0.716.

## 29. Imbalance and cutoffs

| Cutoff | Recall | Precision | Share flagged |
|---|---|---|---|
| 0.5 | 0.560 | 0.784 | 0.074 |
| 0.3 | 0.676 | 0.667 | 0.105 |
| 0.2 | 0.749 | 0.542 | 0.143 |
| 0.1 | 0.826 | 0.373 | 0.229 |
| balanced class weights, cutoff 0.5 | 0.826 | 0.386 | |

If a missed positive costs 10 times a false alarm, the cost-minimizing cutoff is **0.17**, not 0.5. Choose the cutoff from costs and capacity, for example the audit budget in the book's tax example.

## 30. KNN

Iris data with the first feature multiplied by 100:

| Setting | Accuracy |
|---|---|
| $k=5$, no scaling | 0.733 |
| $k=1$, scaled | 0.933 |
| $k=3$, scaled | 0.956 |
| $k=5$, scaled | 0.933 |
| $k=11$ or 21, scaled | 0.956 |

Scaling changes the result far more than $K$ does.

Distances between the same two records: Euclidean 1.873, Manhattan 2.150, Mahalanobis 2.117. Mahalanobis adjusts for correlation and scale through the covariance matrix.

## 31. Trees and forests

Impurity of a node with $P(\text{class }1)=p$:

| $p$ | Gini $1-\sum p_k^2$ | Entropy $-\sum p_k\log_2p_k$ |
|---|---|---|
| 0 | 0 | 0 |
| 0.25 | 0.375 | 0.811 |
| 0.5 | 0.500 | 1.000 |

Tree depth against overfitting:

| Max depth | Train AUC | Test AUC |
|---|---|---|
| 2 | 0.884 | 0.871 |
| 4 | 0.922 | **0.895** |
| 8 | 0.972 | 0.865 |
| none | 1.000 | 0.771 |

Ensembles: the random forest has OOB accuracy 0.943 and test AUC 0.918. Gradient boosting has test AUC 0.923.

Variable importance for the forest, top features:

| Measure | Top features (index: value) |
|---|---|
| Permutation importance (drop in test AUC) | 8: 0.097, 4: 0.075, 3: 0.037 |
| Impurity importance | 8: 0.286, 4: 0.157, 0: 0.154 |

The two measures agree on the top two features but not on the third. Impurity importance favours features with many possible splits. Permutation importance, measured on held-out data, is closer to "how much does the model rely on this feature".

## 32. PCA

Breast-cancer data, 30 features:

- **Unscaled:** PC1 explains **98.2%** of the variance, because the largest-scale feature dominates.
- **Scaled:** PC1–PC5 explain 44.3%, 19.0%, 9.4%, 6.6% and 5.5%.
- **Scaled:** 7 components reach 90% of the variance.
- PC1 loads most on the "concave points" and "concavity" measures, so it acts as a shape-irregularity score.

## 33. Clustering

Scaled iris:

| $k$ | Inertia | Silhouette | ARI vs species |
|---|---|---|---|
| 2 | 222.4 | **0.582** | 0.568 |
| 3 | 139.8 | 0.460 | **0.620** |
| 4 | 114.1 | 0.387 | 0.473 |
| 5 | 90.8 | 0.346 | 0.420 |
| 6 | 80.0 | 0.326 | 0.356 |

The silhouette prefers $k=2$, because setosa separates cleanly while versicolor and virginica overlap. The known species suggest 3. Internal scores and domain knowledge can disagree.

Hierarchical clustering with $k=3$ (ARI vs species):

| Linkage | ARI |
|---|---|
| Single | 0.558 |
| Complete | 0.573 |
| Average | 0.562 |
| Ward | 0.615 |

On **unscaled** iris, K-means gets ARI 0.730. Scaling is not automatically better when features are already in the same units and the larger-spread features carry the signal. Decide on domain grounds and check the result.

## 34. Gower's distance

| Person | Age | Income | City |
|---|---|---|---|
| 1 | 25 | 30,000 | A |
| 2 | 40 | 80,000 | B |
| 3 | 30 | 35,000 | A |

Divide each numeric difference by that variable's range (age 15, income 50,000). A city mismatch counts as 1. Average the three parts.

- $d(1,2)=(15/15+50000/50000+1)/3=1.000$
- $d(1,3)=(5/15+5000/50000+0)/3=0.144$
- $d(2,3)=(10/15+45000/50000+1)/3=0.856$

Person 3 is close to person 1 and far from person 2, as expected.

## 35. Correspondence analysis

Correspondence analysis starts from a contingency table. The table here is household tasks by who does them, with the same structure as the book's example:

| Task | Wife | Alternating | Husband | Jointly |
|---|---|---|---|---|
| Laundry | 156 | 14 | 2 | 4 |
| Main meal | 124 | 20 | 5 | 4 |
| Dinner | 77 | 11 | 7 | 13 |
| Breakfast | 82 | 36 | 15 | 7 |

The overall association is strong: $\chi^2=60.8$, $df=9$, $p\approx10^{-9}$.

Standardized residuals $(O-E)/\sqrt E$ show *where* the association lies:

| Task | Wife | Alternating | Husband | Jointly |
|---|---|---|---|---|
| Laundry | +1.91 | −2.15 | −2.30 | −1.55 |
| Main meal | +0.70 | −0.32 | −0.97 | −1.26 |
| Dinner | −0.57 | −1.07 | +0.67 | **+3.39** |
| Breakfast | −2.38 | **+3.69** | **+3.00** | +0.08 |

Laundry is done by the wife more than independence predicts. Dinner is done jointly more often. Breakfast is shared alternately or done by the husband more often. Correspondence analysis turns this residual matrix (via an SVD) into a biplot, where categories that co-occur sit close together. See [book_sections_round4.md](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md).
