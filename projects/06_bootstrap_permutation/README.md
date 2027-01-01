# Project 6: Bootstrap and Permutation Analysis

**Question.** Do smokers and non-smokers tip differently, as a share of the bill? And if the averages look similar, is anything else different?

**Data.** seaborn's `tips` dataset: 244 restaurant bills with tip, party size, smoker flag, day and time. The outcome is `tip_pct` = 100 × tip / total bill. Script: [analysis.py](analysis.py). Recorded output: [output.txt](output.txt).

## 1. EDA

- Tip %: mean 16.08, median 15.48, skewness 3.329. The tip amount itself has skewness 1.456. The largest tip % is 71.03, from a bill of 7.25.
- Smokers: 93 tables, mean tip % 16.320, median 15.385, SD 8.512.
- Non-smokers: 151 tables, mean 15.933, median 15.562, SD 3.991.

## 2. Method choice and justification

- Tip % is strongly skewed with outliers, so resampling methods are a good fit: the **bootstrap** gives confidence intervals for means, medians and spread without a normality assumption, and **permutation tests** give p-values under the assumption that the group labels are exchangeable.
- **Welch's t-test** and **Mann–Whitney** are included as standard comparisons.
- Both means and medians are compared, because the mean is sensitive to the extreme tip percentages.

## 3. Assumption checks

- **Independence:** treated as one row per table; repeated visits by the same party are not recorded.
- **Spread:** Levene's test p = 0.0002; SD 8.512 vs 3.991. The groups differ in variability, which matters for interpreting a test of centers.
- **Outliers:** the three largest tip percentages (71.03, 41.67, 32.57) all come from smoking tables with small bills.

## 4. Analysis

Overall median tip % = 15.477. Bootstrap percentile 95% CI [14.959, 16.110]; BCa CI [14.961, 16.138]; bootstrap SE 0.291. Overall mean = 16.080, t-interval [15.310, 16.850], BCa CI [15.406, 16.990].

Smokers minus non-smokers:

| Comparison | Estimate | 95% CI | p |
|---|---|---|---|
| Mean difference, bootstrap percentile | 0.387 pp | [−1.320, 2.337] | — |
| Mean difference, Welch t | 0.387 pp | [−1.476, 2.249] | 0.682 |
| Median difference, bootstrap percentile | −0.178 pp | [−1.508, 1.920] | — |
| Permutation test, means | — | — | 0.618 |
| Permutation test, medians | — | — | 0.827 |
| Mann–Whitney U | — | — | 0.561 |

Effect size: Cohen's d = 0.063, very small.

Spread:

- SD ratio (smokers / non-smokers) = 2.133, bootstrap percentile 95% CI [1.307, 3.144].
- Permutation test on the SD difference: p = 0.0004.

Outlier sensitivity: removing the single largest tip % changes the mean difference from 0.387 to −0.208 pp, bootstrap 95% CI [−1.587, 1.261].

Confounding check: lunch share is 24.7% for smoking tables and 29.8% for non-smoking tables; mean party size 2.409 vs 2.669. Median tip % by time is similar across groups (for example dinner: 14.933 vs 15.625).

## 5. Interpretation

There is no evidence that smokers and non-smokers differ in typical tip percentage: every interval for the difference includes zero, and the estimate is sensitive to one extreme value. The clearer difference is in variability: smoking tables have about twice the spread of tip percentages, and the bootstrap CI for the SD ratio excludes 1. A stakeholder who only hears "no difference" would miss that. This is observational data, so neither result says that smoking causes anything.

## 6. Stakeholder write-up template

> **Question:** [comparison of interest].
> **Data:** [rows, groups, outcome definition].
> **Typical values:** [group A] [median/mean] vs [group B] [median/mean]; difference [x], 95% CI [low, high].
> **Test result:** [p-value and method]; [what the interval rules out].
> **Other differences:** [spread, outliers].
> **Caveats:** [observational, confounders, sample size].
> **Recommendation:** [action or "no action needed"].

## 7. Extensions

- Compare bootstrap and permutation results for the tip amount instead of tip percentage.
- Use a bootstrap CI for the ratio of IQRs as a robust spread comparison.
- Stratify by day or time and pool with a stratified bootstrap.
- Check how many bootstrap resamples are needed for stable interval endpoints.

Related notes: [sampling, bootstrap, CLT](../../sampling_bootstrap_clt.md), [permutation tests](../../anova_chi_square_nonparametric.md#permutation-tests).
