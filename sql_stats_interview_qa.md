# SQL + Statistics Interview Problems

Ten interview problems that combine a SQL query with statistical reasoning. The SQL is written in portable ANSI style; `PERCENTILE_CONT` is standard SQL and is available in PostgreSQL, Snowflake, BigQuery and DuckDB. All example tables are **illustrative**. The queries that SQLite supports were run in SQLite 3.46 to confirm the outputs shown; the percentile example was checked with NumPy's linear percentile, which matches `PERCENTILE_CONT`.

For SQL practice itself, see the SQL question tracker in [yash9614/makan_m](https://github.com/yash9614/makan_m/blob/main/question_tracker.md).

## Contents

- [Problems](#problems)
- [Problem 1: Cohort retention without denominator bias](#problem-1-cohort-retention-without-denominator-bias)
- [Problem 2: Expose Simpson's paradox (overall vs stratified)](#problem-2-expose-simpsons-paradox-overall-vs-stratified)
- [Problem 3: A/B conversion rate and SRM ingredients](#problem-3-ab-conversion-rate-and-srm-ingredients)
- [Problem 4: User-level vs event-level aggregation grain](#problem-4-user-level-vs-event-level-aggregation-grain)
- [Problem 5: NULL traps in AVG and COUNT](#problem-5-null-traps-in-avg-and-count)
- [Problem 6: Percentiles and IQR outlier flags](#problem-6-percentiles-and-iqr-outlier-flags)
- [Problem 7: Rolling 7-day metric with a date spine](#problem-7-rolling-7-day-metric-with-a-date-spine)
- [Problem 8: Funnel conversion with deduplication](#problem-8-funnel-conversion-with-deduplication)
- [Problem 9: Weighted average vs average of averages](#problem-9-weighted-average-vs-average-of-averages)
- [Problem 10: Latest record per user without duplicates](#problem-10-latest-record-per-user-without-duplicates)

## Problems

## Problem 1: Cohort retention without denominator bias

**Question.** Compute day-7 retention by signup cohort.

**Tables.** `users(user_id, signup_date)`, `activity(user_id, activity_date)`.

```sql
WITH cohort AS (
    SELECT signup_date, COUNT(*) AS cohort_size
    FROM users
    GROUP BY signup_date
),
retained AS (
    SELECT u.signup_date, COUNT(DISTINCT u.user_id) AS retained_d7
    FROM users u
    JOIN activity a
      ON a.user_id = u.user_id
     AND a.activity_date = u.signup_date + INTERVAL '7 days'
    GROUP BY u.signup_date
)
SELECT c.signup_date,
       c.cohort_size,
       COALESCE(r.retained_d7, 0) AS retained_d7,
       1.0 * COALESCE(r.retained_d7, 0) / c.cohort_size AS d7_retention
FROM cohort c
LEFT JOIN retained r ON r.signup_date = c.signup_date
ORDER BY c.signup_date;
```

**Output (illustrative).**

| signup_date | cohort_size | retained_d7 | d7_retention |
|-------------|-------------|-------------|--------------|
| 2026-01-01 | 2 | 1 | 0.500 |
| 2026-01-02 | 2 | 1 | 0.500 |
| 2026-01-03 | 1 | 1 | 1.000 |

**Statistical pitfalls.**
- **Denominator:** it must be *all* users who signed up in the cohort, not only users who appear in `activity`. Starting from the activity table drops users who never returned and inflates retention (survivorship).
- **Duplicates:** a user active twice on day 7 must count once, hence `COUNT(DISTINCT u.user_id)`.
- **LEFT JOIN** keeps cohorts with zero retained users.
- **Immature cohorts:** cohorts that have not yet had 7 days must be excluded, otherwise recent cohorts look artificially bad.
- Say whether "day 7" means exactly day 7 or "within 7 days"; the two definitions give different rates.

## Problem 2: Expose Simpson's paradox (overall vs stratified)

**Question.** An A/B test shows A ahead overall. Check whether that holds within device.

**Table.** `ab(user_id, device, variant, converted)`.

```sql
-- Overall
SELECT variant,
       COUNT(*) AS users,
       SUM(converted) AS conversions,
       1.0 * SUM(converted) / COUNT(*) AS conversion_rate
FROM ab
GROUP BY variant;

-- Stratified by the lurking variable
SELECT device, variant,
       COUNT(*) AS users,
       SUM(converted) AS conversions,
       1.0 * SUM(converted) / COUNT(*) AS conversion_rate
FROM ab
GROUP BY device, variant
ORDER BY device, variant;

-- Traffic mix: does each variant have the same device split?
SELECT variant, device, COUNT(*) AS users,
       1.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY variant) AS share_within_variant
FROM ab
GROUP BY variant, device;
```

**Output.**

| variant | users | conversions | rate |
|---------|-------|-------------|------|
| A | 20 | 9 | 0.45 |
| B | 20 | 7 | 0.35 |

| device | variant | users | conversions | rate |
|--------|---------|-------|-------------|------|
| desktop | A | 10 | 7 | 0.70 |
| desktop | B | 5 | 4 | 0.80 |
| mobile | A | 10 | 2 | 0.20 |
| mobile | B | 15 | 3 | 0.20 |

**Statistical explanation.** A wins overall only because 50% of its users are on desktop, compared with 25% for B. Within device, B is equal or better. To compare fairly, compute a mix-adjusted rate using a common device mix, or check why the mix differs (it may be an assignment bug). See [gotchas: Simpson's paradox](INTERVIEW_GOTCHAS.md#1-simpsons-paradox).

## Problem 3: A/B conversion rate and SRM ingredients

**Question.** Compute conversion by variant and the ingredients of the sample ratio mismatch (SRM) chi-square check.

**Table.** `expo(user_id, variant, converted)`, one row per randomized user, planned 50/50.

```sql
SELECT variant,
       COUNT(DISTINCT user_id) AS users,
       SUM(converted) AS conversions,
       1.0 * SUM(converted) / COUNT(DISTINCT user_id) AS conversion_rate
FROM expo
GROUP BY variant;

WITH counts AS (
    SELECT variant, COUNT(DISTINCT user_id) AS observed
    FROM expo
    GROUP BY variant
),
tot AS (
    SELECT SUM(observed) AS total FROM counts
)
SELECT c.variant,
       c.observed,
       t.total * 0.5 AS expected,
       (c.observed - t.total * 0.5) * (c.observed - t.total * 0.5) / (t.total * 0.5) AS chi_square_component
FROM counts c
CROSS JOIN tot t;
```

**Output.**

| variant | users | conversions | rate |
|---------|-------|-------------|------|
| control | 1080 | 108 | 0.1000 |
| treatment | 920 | 115 | 0.1250 |

| variant | observed | expected | chi_square_component |
|---------|----------|----------|----------------------|
| control | 1080 | 1000 | 6.4 |
| treatment | 920 | 1000 | 6.4 |

**Statistical explanation.**
- SRM: $\chi^2 = 6.4 + 6.4 = 12.8$ with 1 df, $p \approx 0.00035$. That is below the common 0.001 alarm level, so the split is broken and the conversion comparison should not be trusted until the cause is found.
- If there were no SRM, the pooled two-proportion z-test would give $z \approx 1.77$, $p \approx 0.077$: not significant at 5%. Quoting that p-value while ignoring SRM would be a mistake.
- Count distinct randomized users, not events, and include users with zero conversions.

## Problem 4: User-level vs event-level aggregation grain

**Question.** Compare click-through between variants when users have different numbers of sessions.

**Table.** `sessions(user_id, variant, clicked)`.

```sql
-- Event (session) grain
SELECT variant,
       COUNT(*) AS sessions,
       SUM(clicked) AS clicks,
       1.0 * SUM(clicked) / COUNT(*) AS session_ctr
FROM sessions
GROUP BY variant;

-- User grain: one row per randomized user
WITH per_user AS (
    SELECT variant, user_id, MAX(clicked) AS clicked_any
    FROM sessions
    GROUP BY variant, user_id
)
SELECT variant,
       COUNT(*) AS users,
       SUM(clicked_any) AS users_with_click,
       1.0 * SUM(clicked_any) / COUNT(*) AS user_click_rate
FROM per_user
GROUP BY variant;
```

**Output.**

| variant | sessions | clicks | session_ctr |
|---------|----------|--------|-------------|
| A | 6 | 2 | 0.333 |
| B | 5 | 3 | 0.600 |

| variant | users | users_with_click | user_click_rate |
|---------|-------|------------------|-----------------|
| A | 3 | 2 | 0.667 |
| B | 3 | 2 | 0.667 |

**Statistical explanation.** Sessions from the same user are correlated. Treating them as independent inflates the effective sample size, so standard errors are too small and p-values too optimistic (pseudo-replication). If users were randomized, analyse at the user level, or use a ratio-metric variance or cluster-robust standard errors if the metric must stay at session level. See [ratio metrics](practical_concepts_and_numbers_round6.md#5-ratio-metrics).

## Problem 5: NULL traps in AVG and COUNT

**Question.** What is the average order amount?

**Table.** `orders(order_id, amount)` with values 100, NULL, 50, NULL, 150.

```sql
SELECT COUNT(*) AS rows_total,
       COUNT(amount) AS non_null_amounts,
       AVG(amount) AS avg_ignoring_null,
       1.0 * SUM(amount) / COUNT(*) AS avg_treating_null_as_zero,
       SUM(CASE WHEN amount IS NULL THEN 1 ELSE 0 END) AS null_amounts
FROM orders;
```

**Output.**

| rows_total | non_null_amounts | avg_ignoring_null | avg_treating_null_as_zero | null_amounts |
|------------|------------------|-------------------|---------------------------|--------------|
| 5 | 3 | 100.0 | 60.0 | 2 |

**Statistical explanation.**
- `AVG`, `SUM`, `COUNT(column)` ignore NULLs; `COUNT(*)` counts rows.
- Whether NULL means "unknown" or "zero" changes the answer from 100 to 60. Decide from the data definition.
- If NULLs are missing values, the right treatment depends on the missingness mechanism (MCAR, MAR, MNAR). See [missing data](data_types_sampling_missing_data.md#5-missing-data).
- `NULL = NULL` is unknown, and `NOT IN` with a NULL in the list returns no rows.

## Problem 6: Percentiles and IQR outlier flags

**Question.** Flag unusually large or small order values with the IQR rule.

```sql
WITH q AS (
    SELECT PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY amount) AS q1,
           PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY amount) AS q3
    FROM orders
    WHERE amount IS NOT NULL
)
SELECT o.order_id,
       o.amount,
       q.q1,
       q.q3,
       q.q3 - q.q1 AS iqr,
       CASE WHEN o.amount < q.q1 - 1.5 * (q.q3 - q.q1)
              OR o.amount > q.q3 + 1.5 * (q.q3 - q.q1)
            THEN 1 ELSE 0 END AS is_outlier
FROM orders o
CROSS JOIN q;
```

**Worked values.** Amounts $[9, 10, 11, 12, 13, 14, 14, 15, 16, 17, 18, 21, 30, 45]$: $Q_1 = 12.25$, $Q_3 = 17.75$, $IQR = 5.5$, fences $[4.0, 26.0]$. So 30 and 45 are flagged.

**Statistical pitfalls.**
- Percentile definitions differ: `PERCENTILE_CONT` interpolates, `PERCENTILE_DISC` returns an actual value.
- Compute fences on the right population (for example per segment), otherwise segment differences look like outliers.
- Flagging is not the same as deleting; investigate outliers first. See [IQR method](descriptive_statistics_outliers.md#iqr-method).

## Problem 7: Rolling 7-day metric with a date spine

**Question.** Compute a rolling 7-day revenue total, including days with no sales.

**Table.** `daily(d, revenue)` has rows for 2026-03-01, 02, 04, 05, 07 and 08 only.

```sql
WITH RECURSIVE spine(d) AS (
    SELECT DATE '2026-03-01'
    UNION ALL
    SELECT d + INTERVAL '1 day' FROM spine WHERE d < DATE '2026-03-08'
),
filled AS (
    SELECT s.d, COALESCE(daily.revenue, 0) AS revenue
    FROM spine s
    LEFT JOIN daily ON daily.d = s.d
)
SELECT d,
       revenue,
       SUM(revenue) OVER (ORDER BY d ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS rolling_7d,
       COUNT(*) OVER (ORDER BY d ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS days_in_window
FROM filled
ORDER BY d;
```

**Output.**

| d | revenue | rolling_7d | days_in_window |
|---|---------|------------|----------------|
| 2026-03-01 | 10 | 10 | 1 |
| 2026-03-02 | 20 | 30 | 2 |
| 2026-03-03 | 0 | 30 | 3 |
| 2026-03-04 | 40 | 70 | 4 |
| 2026-03-05 | 50 | 120 | 5 |
| 2026-03-06 | 0 | 120 | 6 |
| 2026-03-07 | 70 | 190 | 7 |
| 2026-03-08 | 80 | 260 | 7 |

**Statistical pitfalls.**
- Without the spine, `ROWS BETWEEN 6 PRECEDING` counts 7 *rows*, not 7 *days*. On this data the last window would sum to 270 instead of 260.
- `RANGE BETWEEN INTERVAL '6 days' PRECEDING` is an alternative in engines that support it.
- The first 6 rows are partial windows; label them or exclude them from trend comparisons.
- Rolling windows smooth noise but lag turning points. See [time_series_basics.md](time_series_basics.md).

## Problem 8: Funnel conversion with deduplication

**Question.** Compute view → cart → purchase conversion.

**Table.** `events(user_id, step)`.

```sql
-- Raw event counts vs distinct users
SELECT step, COUNT(*) AS raw_events, COUNT(DISTINCT user_id) AS users
FROM events
GROUP BY step;

-- Ordered funnel at user grain
WITH per_user AS (
    SELECT user_id,
           MAX(CASE WHEN step = 'view' THEN 1 ELSE 0 END) AS viewed,
           MAX(CASE WHEN step = 'cart' THEN 1 ELSE 0 END) AS carted,
           MAX(CASE WHEN step = 'purchase' THEN 1 ELSE 0 END) AS purchased
    FROM events
    GROUP BY user_id
)
SELECT SUM(viewed) AS viewers,
       SUM(CASE WHEN viewed = 1 AND carted = 1 THEN 1 ELSE 0 END) AS viewed_and_carted,
       SUM(CASE WHEN viewed = 1 AND carted = 1 AND purchased = 1 THEN 1 ELSE 0 END) AS completed_funnel
FROM per_user;
```

**Output.**

| step | raw_events | users |
|------|------------|-------|
| cart | 4 | 3 |
| purchase | 2 | 2 |
| view | 5 | 4 |

| viewers | viewed_and_carted | completed_funnel |
|---------|-------------------|------------------|
| 4 | 2 | 1 |

**Statistical pitfalls.**
- Raw events double count users who repeat a step.
- A user can reach a later step without the earlier one (user 4 purchased with no cart event; user 5 carted with no view). Dividing distinct purchasers by distinct viewers can exceed the true ordered conversion, so require the earlier steps.
- For strict funnels, also require timestamps in order.
- Funnel rates are proportions; compare them with confidence intervals when sample sizes are small.

## Problem 9: Weighted average vs average of averages

**Question.** Find the overall average order value across stores.

```sql
SELECT SUM(revenue) / SUM(orders) AS overall_aov,
       AVG(revenue / orders) AS average_of_store_aovs
FROM store_daily;
```

**Illustrative numbers.** Store 1: revenue 1,000 from 100 orders (AOV 10). Store 2: revenue 3,000 from 100 orders (AOV 30). Store 3: revenue 400 from 10 orders (AOV 40).
- Overall AOV $= 4400 / 210 \approx 20.95$.
- Average of store AOVs $= (10 + 30 + 40)/3 \approx 26.67$.

**Statistical explanation.** The average of averages weights each group equally, while the overall average weights by group size. Use `SUM(numerator) / SUM(denominator)` for rates and ratios unless you deliberately want equal group weights. See [growth rates, indexes and weighted averages](practical_concepts_and_numbers_round6.md#1-growth-rates-indexes-and-weighted-averages).

## Problem 10: Latest record per user without duplicates

**Question.** Build a user table with each user's most recent status, for a churn or retention analysis.

```sql
WITH ranked AS (
    SELECT user_id, status, updated_at,
           ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY updated_at DESC, status) AS rn
    FROM user_status_history
)
SELECT user_id, status, updated_at
FROM ranked
WHERE rn = 1;
```

**Statistical pitfalls.**
- Joining a history table without deduplicating multiplies rows and inflates counts and sums (join fan-out).
- Ties on `updated_at` need a deterministic tie-breaker, otherwise results change between runs.
- For point-in-time analysis, take the latest record *as of the analysis date*, not the latest record overall, to avoid leaking future information.

---

Related: [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md#sql--statistics) · [INTERVIEW_GOTCHAS.md](INTERVIEW_GOTCHAS.md) · [mock_interviews_30min.md](mock_interviews_30min.md#mock-3-sql--statistics-and-data-quality-traps)
