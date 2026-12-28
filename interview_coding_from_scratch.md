# From-Scratch Statistics Coding Interview Problems

Nine "implement it yourself" problems. Each asks for pure Python or NumPy, **without** `scipy.stats`, `sklearn` or `statsmodels`. Every solution is included in the runnable, self-checking script [code/32_from_scratch_interview_checks.py](code/32_from_scratch_interview_checks.py), which uses only the standard library and NumPy and asserts each result against a closed form, exhaustive enumeration or a known reference value.

Run it from the repository root:

```bash
python code/32_from_scratch_interview_checks.py
```

These complement the earlier coding-style bank, [practical_interview_questions.md](practical_interview_questions.md) with [solutions](practical_interview_solutions.md), and the resampling notes in [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md) and [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md#permutation-tests).

## Contents

- [Problems](#problems)
- [Problem 1: Two-sample permutation test for a mean difference](#problem-1-two-sample-permutation-test-for-a-mean-difference)
- [Problem 2: Permutation test for a difference in proportions](#problem-2-permutation-test-for-a-difference-in-proportions)
- [Problem 3: Bootstrap percentile confidence intervals](#problem-3-bootstrap-percentile-confidence-intervals)
- [Problem 4: Simple and multiple OLS from scratch](#problem-4-simple-and-multiple-ols-from-scratch)
- [Problem 5: Welch's two-sample t-test and the two-proportion z-test](#problem-5-welchs-two-sample-t-test-and-the-two-proportion-z-test)
- [Problem 6: Confusion matrix, precision, recall, F1 and ROC-AUC from scratch](#problem-6-confusion-matrix-precision-recall-f1-and-roc-auc-from-scratch)
- [Problem 7: Weighted mean and variance](#problem-7-weighted-mean-and-variance)
- [Problem 8: IQR outlier detector](#problem-8-iqr-outlier-detector)
- [Problem 9: Sample ratio mismatch chi-square check](#problem-9-sample-ratio-mismatch-chi-square-check)
- [What interviewers look for](#what-interviewers-look-for)

## Problems

## Problem 1: Two-sample permutation test for a mean difference

**Problem.** Given two independent samples, test whether their means differ, without assuming normality. Pool the observations, reassign them to groups of the original sizes, and see how often the shuffled difference is at least as large as the observed one.

**Worked data.** $A = [23, 25, 28, 30, 22, 27]$, $B = [20, 21, 24, 19, 23, 22]$.

**Solution idea.**

1. Observed statistic $d = \bar A - \bar B$.
2. If the number of splits $\binom{n_A+n_B}{n_A}$ is small, enumerate every split (exact test). Otherwise shuffle many times with a seeded generator.
3. Two-sided p-value = share of splits with $|d^*| \ge |d|$.

```python
import itertools, math
import numpy as np

def permutation_test_mean(a, b, n_perm=10000, seed=0, exact_limit=200000):
    a, b = np.asarray(a, float), np.asarray(b, float)
    obs = a.mean() - b.mean()
    pooled = np.concatenate([a, b])
    n, total = len(a), len(pooled)
    n_splits = math.comb(total, n)
    extreme = 0
    if n_splits <= exact_limit:
        for idx in itertools.combinations(range(total), n):
            mask = np.zeros(total, bool)
            mask[list(idx)] = True
            d = pooled[mask].mean() - pooled[~mask].mean()
            extreme += abs(d) >= abs(obs) - 1e-12
        return obs, extreme / n_splits
    rng = np.random.default_rng(seed)
    for _ in range(n_perm):
        perm = rng.permutation(pooled)
        extreme += abs(perm[:n].mean() - perm[n:].mean()) >= abs(obs) - 1e-12
    return obs, (extreme + 1) / (n_perm + 1)   # add-one correction
```

**Result.** $d = 4.333$, and 22 of the $\binom{12}{6} = 924$ splits are at least as extreme, so the exact two-sided p-value is $22/924 \approx 0.0238$. Welch's t-test on the same data gives $p \approx 0.0175$ (Problem 5).

**Edge cases and pitfalls.**
- Use a tolerance when comparing floats (`>= abs(obs) - 1e-12`), otherwise ties caused by rounding can be missed.
- Monte Carlo p-values should use the add-one correction $(k+1)/(B+1)$ so they are never exactly 0.
- The permutation test assumes exchangeability under the null. If the null is "equal means" but the groups have very different spreads, a permutation test on means can have the wrong Type I error rate.
- Complexity: exact enumeration grows combinatorially; Monte Carlo is $O(B \cdot n)$.

## Problem 2: Permutation test for a difference in proportions

**Problem.** Group A has 60 conversions out of 200, group B has 45 out of 200. Test the difference in conversion rates with an exact permutation test.

**Solution idea.** Permuting binary labels is the same as drawing the successes for group A from a hypergeometric distribution, so the exact p-value is a finite sum over possible success counts. No simulation is needed.

```python
def permutation_test_proportion(success_a, n_a, success_b, n_b):
    total_success = success_a + success_b
    total = n_a + n_b
    obs = success_a / n_a - success_b / n_b
    denom = math.comb(total, n_a)
    p = 0.0
    for k in range(max(0, n_a - (total - total_success)), min(n_a, total_success) + 1):
        prob = math.comb(total_success, k) * math.comb(total - total_success, n_a - k) / denom
        d = k / n_a - (total_success - k) / n_b
        if abs(d) >= abs(obs) - 1e-12:
            p += prob
    return obs, p
```

**Result.** Difference $= 0.075$. Exact permutation p-value $\approx 0.1114$, which equals Fisher's exact test. The pooled two-proportion z-test gives $z \approx 1.70$, $p \approx 0.0883$. The exact test is a little more conservative here.

**Edge cases and pitfalls.**
- Guard the range of $k$ so binomial coefficients are defined.
- For tiny samples, check by hand: 2/2 vs 0/2 gives $p = 2/\binom{4}{2} = 1/3$.
- Large counts make `math.comb` produce huge integers; that is fine in Python but slower.

## Problem 3: Bootstrap percentile confidence intervals

**Problem.** Compute a 95% percentile bootstrap confidence interval for the mean, the median, and the difference in means of two groups. Results must be reproducible.

**Worked data.** $[12, 15, 14, 10, 18, 21, 13, 16, 11, 30, 17, 14]$.

**Solution idea.** Resample $n$ observations *with replacement* many times, compute the statistic each time, and take the 2.5th and 97.5th percentiles of the bootstrap statistics. For a difference in means, resample each group separately. Use `np.random.default_rng(seed)` for reproducibility.

```python
def bootstrap_percentile_ci(x, stat=np.mean, n_boot=10000, alpha=0.05, seed=42):
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    samples = x[rng.integers(0, len(x), size=(n_boot, len(x)))]
    boots = np.median(samples, axis=1) if stat is np.median else samples.mean(axis=1)
    lo, hi = np.percentile(boots, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(stat(x)), float(lo), float(hi)
```

**Result (seed 42, 10,000 resamples).**

| Statistic | Estimate | 95% percentile CI |
|-----------|----------|-------------------|
| Mean | 15.9167 | [13.3333, 19.0833] |
| Median | 14.5 | [12.5, 17.5] |
| Difference in means (A − B from Problem 1) | 4.3333 | [1.8333, 7.0000] |

The normal-theory 95% CI for the mean is [12.86, 18.97], close to the bootstrap interval. Seed 7 gives [13.3333, 19.1667] for the mean, so always report the seed.

**Edge cases and pitfalls.**
- The bootstrap cannot fix a biased sample; it only describes sampling variability.
- With very small $n$, bootstrap distributions are grainy, and percentile intervals for the median can be jumpy because the median takes few distinct values.
- Time series and clustered data need block or cluster resampling, not row resampling.
- Vectorize with index matrices; Python loops over 10,000 resamples are slow but acceptable.

## Problem 4: Simple and multiple OLS from scratch

**Problem.** Fit simple linear regression with the closed-form formulas and multiple regression with the normal equations or `np.linalg.lstsq`. Return coefficients, $R^2$, adjusted $R^2$, residuals and coefficient standard errors.

**Worked data (simple).** $x = [1, \dots, 8]$, $y = [2.1, 3.9, 6.2, 7.8, 10.1, 11.8, 14.2, 15.9]$.

**Key formulas.**
$$
\hat b_1 = \frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sum (x_i-\bar x)^2}, \qquad \hat b_0 = \bar y - \hat b_1 \bar x, \qquad \hat{\boldsymbol\beta} = (X^\top X)^{-1} X^\top y
$$
$$
R^2 = 1 - \frac{SSE}{SST}, \qquad \bar R^2 = 1 - (1-R^2)\frac{n-1}{n-p-1}, \qquad \widehat{\text{Var}}(\hat{\boldsymbol\beta}) = \hat\sigma^2 (X^\top X)^{-1}, \quad \hat\sigma^2 = \frac{SSE}{n-k}
$$

```python
def ols_fit(X, y, add_intercept=True):
    X = np.asarray(X, float)
    if X.ndim == 1:
        X = X[:, None]
    y = np.asarray(y, float)
    n = len(y)
    design = np.column_stack([np.ones(n), X]) if add_intercept else X
    beta, *_ = np.linalg.lstsq(design, y, rcond=None)
    resid = y - design @ beta
    k = design.shape[1]
    p = k - 1 if add_intercept else k
    sse = float(resid @ resid)
    sst = float(((y - y.mean()) ** 2).sum())
    r2 = 1 - sse / sst
    adj = 1 - (1 - r2) * (n - 1) / (n - p - 1)
    sigma2 = sse / (n - k)
    se = np.sqrt(np.diag(sigma2 * np.linalg.inv(design.T @ design)))
    return beta, resid, r2, adj, se
```

**Result (simple).** Intercept $0.0429$, slope $1.9905$, $R^2 = 0.9988$, adjusted $R^2 = 0.9986$, residual SE $0.1808$, SE(intercept) $= 0.1409$, SE(slope) $= 0.0279$. `lstsq` matches the closed form, and $R^2$ equals the squared Pearson correlation.

**Result (multiple).** 60 simulated rows, 3 predictors. Coefficients $[1.4273, 1.9825, -0.8676, 0.4766]$, $R^2 = 0.9448$, adjusted $R^2 = 0.9419$. `lstsq` matches solving the normal equations, and residuals are orthogonal to every column of the design matrix.

**Edge cases and pitfalls.**
- Prefer `lstsq` over explicitly inverting $X^\top X$: forming $X^\top X$ squares the condition number.
- Perfectly collinear columns make $X^\top X$ singular.
- Forgetting the intercept column changes the meaning of $R^2$.
- Standard errors above assume homoscedastic, independent errors.

## Problem 5: Welch's two-sample t-test and the two-proportion z-test

**Problem.** Implement Welch's t-test and the pooled two-proportion z-test, including p-values, without `scipy.stats`.

**Key formulas.**
$$
t = \frac{\bar x_1 - \bar x_2}{\sqrt{s_1^2/n_1 + s_2^2/n_2}}, \qquad
\nu = \frac{(s_1^2/n_1 + s_2^2/n_2)^2}{\frac{(s_1^2/n_1)^2}{n_1-1} + \frac{(s_2^2/n_2)^2}{n_2-1}}
$$
$$
z = \frac{\hat p_1 - \hat p_2}{\sqrt{\hat p(1-\hat p)(1/n_1 + 1/n_2)}}, \qquad \hat p = \frac{x_1 + x_2}{n_1 + n_2}
$$

The normal tail uses `math.erfc`. The t tail uses the regularized incomplete beta function, $P(|T_\nu| \ge |t|) = I_{\nu/(\nu+t^2)}(\nu/2, 1/2)$, evaluated with a continued fraction (implemented in the script).

**Result (Welch, data from Problem 1).** $t = 2.9591$, $\nu = 8.2788$, two-sided $p = 0.01750$.

**Result (proportions).** 120/1000 vs 150/1000: $z = -1.9630$, two-sided $p = 0.04964$.

**Edge cases and pitfalls.**
- Use sample variances with `ddof=1`.
- Welch's test does not assume equal variances; it is a safe default over the pooled t-test.
- The z-test needs reasonably large expected counts (rule of thumb: at least 5 successes and 5 failures per group).
- Check the t tail implementation against table values: $t = 2.228$ with 10 df gives two-sided $p \approx 0.05$.

## Problem 6: Confusion matrix, precision, recall, F1 and ROC-AUC from scratch

**Problem.** From true labels and predictions, compute the confusion matrix, precision, recall, F1 and accuracy. From true labels and scores, compute ROC-AUC two ways: with ranks and with the trapezoidal rule.

**Key formulas.**
$$
\text{Precision} = \frac{TP}{TP+FP}, \quad \text{Recall} = \frac{TP}{TP+FN}, \quad F_1 = \frac{2PR}{P+R}
$$
$$
\text{AUC} = \frac{\sum_{i \in \text{positives}} \text{rank}_i - n_+(n_+ + 1)/2}{n_+ n_-}
$$
with average ranks for ties. This is the Mann–Whitney form.

**Result.** Labels `[1,0,1,1,0,1,0,0,1,0]`, predictions `[1,0,1,0,0,1,1,0,1,0]`: $TP=4$, $FP=1$, $FN=1$, $TN=4$, so precision = recall = F1 = accuracy = 0.8.

**Result (AUC).** On the 20-row example in the script, rank AUC = trapezoidal AUC = pairwise AUC = 0.69. With tied scores the two methods still agree (0.7778). A perfect ranking gives 1.0 and a reversed ranking gives 0.0.

**Edge cases and pitfalls.**
- Define precision or recall as 0 when the denominator is 0, and say so.
- Ties must get average ranks, otherwise AUC depends on sort order.
- AUC ignores calibration and the chosen threshold.

## Problem 7: Weighted mean and variance

**Problem.** Compute a weighted mean and a weighted variance with frequency weights.

**Key formulas.**
$$
\bar x_w = \frac{\sum w_i x_i}{\sum w_i}, \qquad s_w^2 = \frac{\sum w_i (x_i - \bar x_w)^2}{\sum w_i - 1}
$$

**Result.** Values $[10, 20, 30]$ with weights $[1, 1, 2]$: weighted mean $22.5$. The unbiased weighted variance is $91.6667$, equal to the sample variance of the expanded list $[10, 20, 30, 30]$.

**Edge cases and pitfalls.**
- Reliability (analytic) weights use a different denominator correction than frequency weights; state which one you mean.
- Weights must be non-negative and sum to more than 1 for the unbiased version.

## Problem 8: IQR outlier detector

**Problem.** Flag outliers with the $1.5 \times IQR$ rule.

**Key formula.** Flag $x$ if $x < Q_1 - 1.5\,IQR$ or $x > Q_3 + 1.5\,IQR$, where $IQR = Q_3 - Q_1$.

**Result.** Data $[10, 12, 11, 13, 12, 14, 11, 12, 13, 40, 9]$: $Q_1 = 11$, $Q_3 = 13$, fences $[8, 16]$, so only 40 is flagged.

**Edge cases and pitfalls.**
- Quantile definitions differ slightly between libraries (linear interpolation vs nearest rank). Say which you use; the script uses NumPy's default linear method.
- On skewed data the symmetric IQR rule flags many legitimate large values; consider a log scale or the modified z-score.

## Problem 9: Sample ratio mismatch chi-square check

**Problem.** An experiment planned a 50/50 split but observed 10,200 control and 9,800 treatment users. Check for sample ratio mismatch (SRM).

**Key formula.**
$$
\chi^2 = \sum_j \frac{(O_j - E_j)^2}{E_j}, \qquad df = k - 1
$$
For $df = 1$, $p = \text{erfc}(\sqrt{\chi^2/2})$. For $df = 2$, $p = e^{-\chi^2/2}$.

**Result.** $\chi^2 = 8.0$, $p \approx 0.0047$. Many teams flag SRM at $p < 0.001$, so this is a warning worth investigating but not an automatic failure. A three-arm example, $[3400, 3300, 3300]$ against equal thirds, gives $\chi^2 = 2.0$ with $df = 2$.

**Edge cases and pitfalls.**
- Expected counts must follow the *planned* allocation, which may not be 50/50.
- SRM is a data-quality alarm: investigate bucketing, logging, filtering and bot traffic before reading the metric.

## What interviewers look for

- Stating assumptions before coding (independence, exchangeability, equal variance or not).
- Handling ties, zero denominators and seeds explicitly.
- Checking the result against a known value or a brute-force enumeration.
- Explaining complexity and when the exact method should switch to Monte Carlo.

---

Related: [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md#coding) · [time_series_basics.md](time_series_basics.md) · [sql_stats_interview_qa.md](sql_stats_interview_qa.md)
