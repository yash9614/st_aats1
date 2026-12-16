# Practical Concepts and Worked Numbers (Round 6)

> **Round 6 addition.** Short, applied explanations of practical statistics topics that earlier rounds only mentioned or did not cover, each with a worked numerical example that shows the arithmetic and the interpretation. The topics were chosen after checking [worked examples from the book](worked_examples_book_round4.md), the [statistics casebook](stats_casebook_worked_problems.md), the [formula cheatsheet](formulas_cheatsheet.md), [must-know concepts](MUST_KNOW_CONCEPTS.md), the [decision guide](which_test_or_method.md) and the [pitfalls list](statistics_pitfalls.md). Explanations are in my own words, based on *Practical Statistics for Data Scientists*, 2nd ed., and standard applied practice.
>
> Practice questions on these topics: [practical questions, round 6](interview_qa_round6_practical.md). All numbers below are reproduced by [code/24_round6_answer_checks.py](code/24_round6_answer_checks.py).

## Contents

- [1. Growth rates, indexes and weighted averages](#1-growth-rates-indexes-and-weighted-averages)
- [2. Winsorizing](#2-winsorizing)
- [3. Survey design: finite population correction, design effect and allocation](#3-survey-design-finite-population-correction-design-effect-and-allocation)
- [4. Weighting a survey to the population](#4-weighting-a-survey-to-the-population)
- [5. Ratio metrics](#5-ratio-metrics)
- [6. Small-sample effect sizes: Hedges' g](#6-small-sample-effect-sizes-hedges-g)
- [7. Detectable effect and traffic split](#7-detectable-effect-and-traffic-split)
- [8. Multiple metrics: Holm and Benjamini–Hochberg](#8-multiple-metrics-holm-and-benjaminihochberg)
- [9. Paired binary data: McNemar's test](#9-paired-binary-data-mcnemars-test)
- [10. Rank-based tests in practice](#10-rank-based-tests-in-practice)
- [11. Absolute risk, relative risk and number needed to treat](#11-absolute-risk-relative-risk-and-number-needed-to-treat)
- [12. Balance checks with the standardized mean difference](#12-balance-checks-with-the-standardized-mean-difference)
- [13. Difference-in-differences](#13-difference-in-differences)
- [14. Agreement and imbalance-aware metrics: kappa and MCC](#14-agreement-and-imbalance-aware-metrics-kappa-and-mcc)
- [15. Probability quality: log loss and calibration error](#15-probability-quality-log-loss-and-calibration-error)
- [16. Cost-based thresholds](#16-cost-based-thresholds)
- [17. Forecast accuracy: MAE, RMSE and MAPE](#17-forecast-accuracy-mae-rmse-and-mape)
- [18. Smoothing and moving averages](#18-smoothing-and-moving-averages)
- [19. Retention with Kaplan–Meier](#19-retention-with-kaplanmeier)
- [20. Expected value for decisions](#20-expected-value-for-decisions)

## 1. Growth rates, indexes and weighted averages

**CAGR.** Growth compounds, so the average yearly rate over $n$ years is

$$
\text{CAGR}=\left(\frac{\text{end}}{\text{start}}\right)^{1/n}-1 .
$$

Revenue from 100 to 150 in 3 years: $(1.5)^{1/3}-1\approx0.1447$, or 14.5% per year. Dividing the total 50% by 3 gives 16.7%, which is too high.

**Indexes.** Percentage changes multiply. An index starting at 100 that rises 5%, rises 3% and falls 2% ends at $100\times1.05\times1.03\times0.98\approx105.99$.

**Weighted average.** When groups have different sizes, weight by size: store A sold 200 units rated 4.2 and store B sold 50 rated 4.6, so the overall rating is $(200\times4.2+50\times4.6)/250=4.28$, not the simple average 4.4.

**Percentage points.** A share moving from 40% to 60% rose by 20 percentage points, which is a 50% relative increase.

## 2. Winsorizing

Winsorizing replaces values beyond chosen percentiles with the percentile values, instead of deleting them. For session lengths 11, 12, 13, 14, 14, 15, 15, 15, 16, 90:

| Summary | Value |
|---|---|
| Mean | 21.5 |
| Median | 14.5 |
| 10th and 90th percentiles (linear) | 11.9 and 23.4 |
| Mean winsorized at those percentiles | 14.93 |

The 11 becomes 11.9 and the 90 becomes 23.4. Unlike a trimmed mean, winsorizing keeps the sample size unchanged.

## 3. Survey design: finite population correction, design effect and allocation

**Finite population correction.** When a sample is a large fraction of a finite population of size $N$, the SE is multiplied by $\sqrt{(N-n)/(N-1)}$. For $N=1000$: $n=100$ gives 0.949; $n=800$ gives 0.447.

**Design effect.** For clusters of average size $m$ with intra-cluster correlation $\rho$,

$$
\text{deff}=1+(m-1)\rho, \qquad n_{\text{eff}}=\frac{n}{\text{deff}} .
$$

With $m=25$ and $\rho=0.05$, deff $=1+24\times0.05=2.2$. A cluster sample of 500 carries the information of about $500/2.2\approx227$ independent respondents.

**Allocation.** For a total sample of 600 and strata of sizes 5,000, 3,000, 2,000 with SDs 10, 20, 30:

| Allocation | Rule | Result |
|---|---|---|
| Proportional | $n_h=n\,N_h/N$ | 300, 180, 120 |
| Neyman | $n_h\propto N_hS_h$ | about 176.5, 211.8, 211.8 |

Neyman allocation puts more sample where the stratum is larger or more variable.

## 4. Weighting a survey to the population

If 60% of respondents are under 30 but only 40% of customers are, and the two groups rate satisfaction 4.4 and 3.8, the unweighted mean is $0.6\times4.4+0.4\times3.8=4.16$. Reweighting to the population gives $0.4\times4.4+0.6\times3.8=4.04$. Each respondent's weight is the population share of their group divided by the sample share.

## 5. Ratio metrics

Revenue per session is a ratio of totals, $\sum r_i/\sum s_i$, not the average of per-user ratios $r_i/s_i$. In the seeded simulation in code 24, the ratio of totals is about 4.65 while the average of per-user ratios is about 5.71. Because the randomization unit is the user, estimate uncertainty by bootstrapping users (keeping each user's numerator and denominator together) or with the delta method.

## 6. Small-sample effect sizes: Hedges' g

Cohen's $d$ is the mean difference divided by the pooled SD. With groups of 10, a difference of 3 and SDs 4 and 5:

$$
s_p=\sqrt{\frac{9\times16+9\times25}{18}}\approx4.528, \qquad d=\frac{3}{4.528}\approx0.663 .
$$

$$
g=d\left(1-\frac{3}{4(n_1+n_2)-9}\right)=0.663\times\left(1-\frac{3}{63}\right)\approx0.631 .
$$

The correction matters most for small samples.

## 7. Detectable effect and traffic split

**Minimum detectable effect.** With 5,000 users per arm and baseline conversion 10%, the approximate absolute lift detectable with 80% power at two-sided 5% is

$$
\text{MDE}\approx(1.96+0.8416)\sqrt{2\times0.1\times0.9/5000}\approx0.0168 ,
$$

about 1.7 percentage points.

**Unequal split.** With 20,000 users and rates near 10% and 12%, the SE of the difference is about 0.00442 for a 50/50 split and about 0.00760 for a 90/10 split (18,000 vs 2,000), about 72% larger. Even splits are most efficient when both arms cost the same.

## 8. Multiple metrics: Holm and Benjamini–Hochberg

Sorted p-values: 0.005, 0.011, 0.02, 0.04, 0.13, with $m=5$ and level 0.05.

| Step | p-value | Holm threshold | Holm decision | BH threshold |
|---|---|---|---|---|
| 1 | 0.005 | 0.0100 | reject | 0.01 |
| 2 | 0.011 | 0.0125 | reject | 0.02 |
| 3 | 0.020 | 0.0167 | stop | 0.03 |
| 4 | 0.040 | — | not rejected | 0.04 |
| 5 | 0.130 | — | not rejected | 0.05 |

Holm stops at the first failure and rejects 2. Benjamini–Hochberg finds the largest $i$ with $p_{(i)}\le (i/m)\times0.05$: step 4 passes ($0.04\le0.04$), so it rejects 4. Holm controls the chance of any false rejection; BH controls the expected share of false discoveries.

## 9. Paired binary data: McNemar's test

Before and after a redesign, 20 users changed from hard to easy and 8 from easy to hard. Only these 28 discordant pairs matter.

$$
\chi^2=\frac{(20-8)^2}{20+8}=\frac{144}{28}\approx5.14, \qquad p\approx0.023 .
$$

The exact binomial test of 8 out of 28 gives $p\approx0.036$. Both reject at 5%.

## 10. Rank-based tests in practice

- **Sign test:** 16 of 22 improved. Under the null the count is Binomial(22, 0.5), and the two-sided $p\approx0.052$.
- **Wilcoxon signed-rank:** for paired differences 3, 5, −1, 4, 2, 6, −2, 1, 7, 3, the negative differences have rank sum 5 and the two-sided exact $p\approx0.020$.
- **Kruskal–Wallis:** groups A = 5, 7, 6, 8, 9; B = 3, 4, 5, 6, 4; C = 8, 9, 10, 7, 11 give $H\approx9.66$, $df=2$, $p\approx0.008$.

Rank tests are useful when outcomes are skewed or ordinal, but they test stochastic ordering rather than means.

## 11. Absolute risk, relative risk and number needed to treat

An event rate falls from 20% to 10%.

| Measure | Calculation | Result |
|---|---|---|
| Absolute risk reduction | $0.20-0.10$ | 0.10 |
| Relative risk reduction | $0.10/0.20$ | 50% |
| Number needed to treat | $1/0.10$ | 10 |

Relative changes can sound large when absolute changes are tiny: rates of 0.02% and 0.04% mean "double the risk" but only 2 extra cases per 10,000.

## 12. Balance checks with the standardized mean difference

$$
\text{SMD}=\frac{\bar x_T-\bar x_C}{\sqrt{(s_T^2+s_C^2)/2}} .
$$

Tenure means 5.2 and 4.8 with SDs 1.0 and 1.2: $\text{SMD}=0.4/\sqrt{1.22}\approx0.36$. Values above about 0.1 are often treated as a sign of imbalance. Unlike a p-value, the SMD does not grow just because the sample is large.

## 13. Difference-in-differences

| Region | Before | After | Change |
|---|---|---|---|
| South (campaign) | 100 | 120 | 20 |
| North (no campaign) | 100 | 110 | 10 |

Estimate $=20-10=10$. The method removes changes that would have happened anyway, provided the two regions would have followed parallel trends without the campaign.

## 14. Agreement and imbalance-aware metrics: kappa and MCC

**Cohen's kappa.** Two raters label 100 items: both positive 45, both negative 35, first only positive 5, second only positive 15.

$$
p_o=0.80, \qquad p_e=0.5\times0.6+0.5\times0.4=0.50, \qquad \kappa=\frac{0.80-0.50}{1-0.50}=0.60 .
$$

**Matthews correlation coefficient.** For TP 30, FP 10, FN 20, TN 40:

$$
\text{MCC}=\frac{30\times40-10\times20}{\sqrt{40\times50\times60\times50}}\approx0.408 .
$$

Both adjust for agreement or accuracy that would arise by chance or class imbalance.

## 15. Probability quality: log loss and calibration error

**Log loss.** For outcomes 1, 0, 1, 1 and probabilities 0.9, 0.2, 0.6, 0.3, the terms are 0.1054, 0.2231, 0.5108 and 1.2040, and the mean is about 0.511. Always predicting 0.5 gives $\log 2\approx0.693$.

**Expected calibration error.** Four equal bins have mean predictions 0.10, 0.30, 0.50, 0.80 and observed rates 0.12, 0.35, 0.62, 0.85. The gaps are 0.02, 0.05, 0.12, 0.05, so ECE $=0.06$.

## 16. Cost-based thresholds

A false alarm costs 5 and a missed case costs 50. A cutoff with FP 30 and FN 10 costs $30\times5+10\times50=650$; one with FP 10 and FN 25 costs $10\times5+25\times50=1{,}300$. If the model is calibrated, the cost-optimal threshold is $C_{FP}/(C_{FP}+C_{FN})=5/55\approx0.091$.

## 17. Forecast accuracy: MAE, RMSE and MAPE

Actuals 100, 150, 200, 50; forecasts 110, 140, 210, 60. Every absolute error is 10, so MAE = RMSE = 10. The percentage errors are 10%, 6.67%, 5% and 20%, so MAPE $\approx10.42\%$. MAPE is easy to explain but is dominated by small actuals and undefined at zero.

## 18. Smoothing and moving averages

Simple exponential smoothing: $s_t=\alpha y_t+(1-\alpha)s_{t-1}$. For 10, 12, 11, 15, 14 with $\alpha=0.5$ and $s_1=10$: 10, 11, 11, 13, 13.5.

The 3-week moving averages of 100, 110, 105, 120, 130, 125, 140 are 105, 111.67, 118.33, 125, 131.67.

## 19. Retention with Kaplan–Meier

Start with 10 customers. One leaves in month 1, two of the remaining nine leave in month 2, and one of the remaining seven leaves in month 3.

$$
\hat S(3)=0.9\times\frac{7}{9}\times\frac{6}{7}=0.60 .
$$

About 60% are retained. Customers still active when tracking stops are censored and remain in the risk set until then.

## 20. Expected value for decisions

A promotion costs 20,000 and brings 100,000 with probability 0.3 or 10,000 otherwise. Expected extra margin $=0.3\times100{,}000+0.7\times10{,}000=37{,}000$, so the expected net value is 17,000. The expected value is positive even though the most likely outcome is a net loss of 10,000; also look at the downside.

---

[Practical questions, round 6](interview_qa_round6_practical.md) · [Index](statistics_materials_index.md) · [ROADMAP](ROADMAP.md)
