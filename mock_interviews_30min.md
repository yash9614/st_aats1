# 30-Minute Mock Interviews

Four timed mock interviews. Each mixes conceptual, numerical or case, coding or SQL, and stakeholder communication questions, with the answer key hidden in a toggle. Try to answer out loud or on paper before opening the key.

**Suggested timing for every mock (30 minutes)**

| Block | Time | What to do |
|-------|------|------------|
| Conceptual | 8 min | Two short "explain" questions, about 4 minutes each |
| Numerical / case | 8 min | Work the numbers or reason through the scenario |
| Coding / SQL | 10 min | Write code or a query, then state edge cases |
| Stakeholder communication | 4 min | Give a 30–60 second plain-English answer |

Score yourself: 2 points for a complete, correct answer, 1 for partially correct, 0 for missing. 13–16 is strong; below 10 means revisit the linked notes.

## Contents

- [Mock 1: Product analytics and A/B testing](#mock-1-product-analytics-and-ab-testing)
- [Mock 2: Core data science, inference and regression](#mock-2-core-data-science-inference-and-regression)
- [Mock 3: SQL + statistics and data quality traps](#mock-3-sql--statistics-and-data-quality-traps)
- [Mock 4: ML metrics, time series and stakeholder communication](#mock-4-ml-metrics-time-series-and-stakeholder-communication)

## Mock 1: Product analytics and A/B testing

**Conceptual (8 min)**
1. What is sample ratio mismatch, and why must you check it before reading results?
2. Why does peeking at an A/B test inflate the false-positive rate?

**Numerical / case (8 min)**
3. Baseline conversion is 10%. You want to detect an absolute lift of 2 percentage points (to 12%) with $\alpha = 0.05$ (two-sided) and 80% power. Estimate the sample size per arm.
4. After the test, control has 500 conversions out of 5,000 users and treatment has 560 out of 5,000. Compute the rates, the pooled z statistic and say whether the result is significant at 5%.

**Coding / SQL (10 min)**
5. Write SQL to compute day-7 retention by signup cohort from `users(user_id, signup_date)` and `activity(user_id, activity_date)`, avoiding denominator bias.

**Stakeholder communication (4 min)**
6. A PM asks why the test cannot stop today, when the dashboard shows p = 0.04 after three days.

<details><summary>Answer key</summary>

1. SRM means the observed split differs from the planned split more than chance allows. It signals assignment, logging or filtering bugs that can bias the metric comparison, so results are not trustworthy until the cause is found. Check with a chi-square goodness-of-fit test; many teams flag $p < 0.001$. See [SRM](experiment_design_edge_cases.md#4-sample-ratio-mismatch).
2. Each look is another chance to cross the threshold by luck. Stopping at the first $p < 0.05$ across many looks makes the overall Type I error larger than 5%. Use a fixed horizon or a sequential method. See [peeking](experiment_design_edge_cases.md#5-peeking-vs-sequential-testing).
3. Using
$$n \approx \frac{\left(1.96\sqrt{2\bar p(1-\bar p)} + 0.8416\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2}$$
with $\bar p = 0.11$: $n \approx 3{,}841$ users per arm (about 7,700 total).
4. Rates: 10.0% vs 11.2%. Pooled $\hat p = 1060/10000 = 0.106$. $z = 0.012 / \sqrt{0.106 \cdot 0.894 \cdot (2/5000)} \approx 1.95$, $p \approx 0.051$. Not significant at 5%, though very close. The 95% CI for the difference is about [−0.006, 2.41] percentage points. Report the interval, not just "not significant".
5. See [SQL Problem 1](sql_stats_interview_qa.md#problem-1-cohort-retention-without-denominator-bias). Key points: denominator is all signups in the cohort, `COUNT(DISTINCT user_id)` for retained users, `LEFT JOIN` to keep cohorts with zero retention, and exclude cohorts younger than 7 days.
6. Explain that early results are noisy and stopping at the first good-looking moment often catches a lucky spike. The planned sample size protects the false-positive rate. Offer a sequential method if early decisions are needed. See [communication script 8](stakeholder_communication_qa.md#8-why-cant-we-stop-the-ab-test-early).

</details>

## Mock 2: Core data science, inference and regression

**Conceptual (8 min)**
1. State the Central Limit Theorem and one situation where it does not rescue you.
2. Explain the difference between a paired and a two-sample t-test, and when to use Welch's version.

**Numerical / case (8 min)**
3. Group A: $[52, 55, 49, 60, 58, 54]$. Group B: $[50, 48, 53, 47, 51, 49]$. The groups are independent. Compute the means and run Welch's t-test (you may use the reported statistic).
4. For $x = [1, 2, 3, 4, 5]$ and $y = [2, 3, 5, 4, 6]$, compute the OLS slope, intercept and $R^2$.

**Coding / SQL (10 min)**
5. Write a Python function that returns a 95% percentile bootstrap confidence interval for the median, without `scipy`, with reproducible results.

**Stakeholder communication (4 min)**
6. An executive says: "p = 0.03, so there is a 97% chance our hypothesis is true." Correct this politely.

<details><summary>Answer key</summary>

1. For i.i.d. data with finite variance, the sample mean is approximately normal for large $n$, with SE $\sigma/\sqrt n$, whatever the population shape. It does not fix biased sampling, does not apply to the raw data distribution, and converges slowly for heavy-tailed data. See [CLT canonical answer](INTERVIEW_QA_MASTER_INDEX.md#3-central-limit-theorem).
2. Paired: same subjects measured twice or matched pairs; test the differences. Two-sample: independent groups. Welch's test does not assume equal variances and is a safe default. See [paired vs two-sample](INTERVIEW_GOTCHAS.md#2-paired-vs-two-sample-tests-and-the-user-vs-event-grain).
3. Means: $\bar A = 54.667$, $\bar B = 49.667$. Sample variances: 15.867 and 4.667. $t \approx 2.703$, df $\approx 7.71$, two-sided $p \approx 0.0279$. Significant at 5%: A is higher.
4. Slope $\hat b_1 = 0.9$, intercept $\hat b_0 = 1.3$, $R^2 = 0.81$. Check: $\bar x = 3$, $\bar y = 4$; numerator $= (-2)(-2)+(-1)(-1)+0+1\cdot0+2\cdot2 = 9$; denominator $= 4+1+0+1+4 = 10$.
5. 
```python
import numpy as np

def bootstrap_median_ci(x, n_boot=10000, alpha=0.05, seed=42):
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    samples = x[rng.integers(0, len(x), size=(n_boot, len(x)))]
    meds = np.median(samples, axis=1)
    lo, hi = np.percentile(meds, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(np.median(x)), float(lo), float(hi)
```
Mention resampling with replacement, the seed, and that bootstrap intervals are unreliable for very small samples. See [Problem 3](interview_coding_from_scratch.md#problem-3-bootstrap-percentile-confidence-intervals).
6. "A p-value is the probability of data at least this extreme *if* there were no effect. It isn't the probability that our hypothesis is true. What we can say is that the data would be unusual if nothing changed, and the estimated effect with its range tells us whether it matters." See [script 1](stakeholder_communication_qa.md#1-what-is-a-p-value).

</details>

## Mock 3: SQL + statistics and data quality traps

**Conceptual (8 min)**
1. How do `COUNT(*)`, `COUNT(column)` and `AVG(column)` treat NULLs, and why does it matter statistically?
2. Why can averaging session-level click-through rates across users give a misleading comparison between variants?

**Numerical / case (8 min)**
3. Variant A converts 9/20 overall and variant B 7/20. By device: mobile A 2/10, B 3/15; desktop A 7/10, B 4/5. What is going on?
4. An experiment planned 50/50 but got 1,080 control and 920 treatment users out of 2,000. Compute the SRM chi-square statistic and interpret it.

**Coding / SQL (10 min)**
5. Write SQL that computes a rolling 7-day revenue total including days with no sales.
6. Write SQL that flags IQR outliers in `orders.amount`.

**Stakeholder communication (4 min)**
7. Explain to a PM why overall conversion favours A while every device favours B.

<details><summary>Answer key</summary>

1. `COUNT(*)` counts rows; `COUNT(column)` and `AVG` skip NULLs. If NULL means "unknown", ignoring it may be fine; if it means zero, the average is too high. Example: amounts 100, NULL, 50, NULL, 150 give `AVG` = 100 but 60 if NULLs count as zero. See [NULL traps](sql_stats_interview_qa.md#problem-5-null-traps-in-avg-and-count).
2. Users contribute different numbers of sessions, and sessions from one user are correlated. Heavy users dominate, and treating sessions as independent understates uncertainty. Aggregate to the randomization unit. See [grain](sql_stats_interview_qa.md#problem-4-user-level-vs-event-level-aggregation-grain).
3. Simpson's paradox. A is ahead overall (45% vs 35%) because half of A's users are desktop users, while only a quarter of B's are. Within device, B is equal on mobile (20% vs 20%) and better on desktop (80% vs 70%). See [SQL Problem 2](sql_stats_interview_qa.md#problem-2-expose-simpsons-paradox-overall-vs-stratified).
4. Expected 1,000 each. $\chi^2 = 80^2/1000 + 80^2/1000 = 12.8$, df 1, $p \approx 0.00035$. Below 0.001, so SRM is flagged: investigate before trusting the results.
5. Build a date spine, left join daily revenue, fill missing days with 0, then `SUM(revenue) OVER (ORDER BY d ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)`. See [rolling metric](sql_stats_interview_qa.md#problem-7-rolling-7-day-metric-with-a-date-spine).
6. Compute `PERCENTILE_CONT(0.25)` and `PERCENTILE_CONT(0.75)`, then flag values outside $[Q_1 - 1.5\,IQR,\ Q_3 + 1.5\,IQR]$. See [percentiles](sql_stats_interview_qa.md#problem-6-percentiles-and-iqr-outlier-flags).
7. Use [script 4](stakeholder_communication_qa.md#4-what-is-simpsons-paradox): the overall number mixes audiences with different device splits; the like-for-like comparison is the fair one.

</details>

## Mock 4: ML metrics, time series and stakeholder communication

**Conceptual (8 min)**
1. When is the precision-recall curve more informative than the ROC curve?
2. What is stationarity, and why do many forecasting methods need it?

**Numerical / case (8 min)**
3. A fraud model flags 50 transactions: 40 are fraud and 10 are not. There are 60 fraud cases in total out of 1,000 transactions. Compute precision, recall and accuracy, and explain why accuracy is misleading.
4. Quarterly sales in the last year of training were $[112, 124, 118, 156]$, and the next four quarters were $[126, 138, 131, 172]$. Compute the MAE of the seasonal-naive forecast and of the naive forecast.

**Coding / SQL (10 min)**
5. Implement ROC-AUC from scratch using ranks, handling ties.

**Stakeholder communication (4 min)**
6. A stakeholder says the fraud model is "97% accurate, so it's excellent". Respond.

<details><summary>Answer key</summary>

1. When positives are rare. ROC's false-positive rate can stay low because negatives are plentiful, while precision shows how many alerts are correct. See [ROC vs PR](VISUAL_DIAGRAMS_GUIDE.md#3-roc-vs-precision-recall-curves-and-threshold-movement).
2. Weak stationarity: constant mean and variance, and autocovariance depending only on lag. Many models assume stable statistical behaviour; trends and seasonality are removed by differencing or seasonal differencing. See [stationarity](time_series_basics.md#2-stationarity).
3. $TP = 40$, $FP = 10$, $FN = 20$, $TN = 930$. Precision $= 40/50 = 0.80$. Recall $= 40/60 \approx 0.667$. Accuracy $= 970/1000 = 0.97$. Accuracy is high mostly because non-fraud is common; the model still misses a third of fraud.
4. Seasonal naive repeats $[112, 124, 118, 156]$: errors $14, 14, 13, 16$, MAE $= 14.25$. Naive repeats 156: errors $30, 18, 25, 16$, MAE $= 22.25$. See [baselines](time_series_basics.md#6-simple-production-baselines).
5. 
```python
import numpy as np

def roc_auc(y_true, scores):
    y_true = np.asarray(y_true).astype(int)
    scores = np.asarray(scores, float)
    order = np.argsort(scores, kind="mergesort")
    ranks = np.empty(len(scores))
    s = scores[order]
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    n_pos = y_true.sum()
    n_neg = len(y_true) - n_pos
    return (ranks[y_true == 1].sum() - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg)
```
Mention that AUC is the probability a random positive scores above a random negative, and that ties get average ranks. See [Problem 6](interview_coding_from_scratch.md#problem-6-confusion-matrix-precision-recall-f1-and-roc-auc-from-scratch).
6. Use [script 9](stakeholder_communication_qa.md#9-why-is-95-accuracy-misleading): with rare fraud, always predicting "not fraud" is already highly accurate. Report recall and precision instead.

</details>

---

Related: [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md) · [INTERVIEW_GOTCHAS.md](INTERVIEW_GOTCHAS.md) · [ROADMAP.md](ROADMAP.md)
