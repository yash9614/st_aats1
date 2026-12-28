"""From-scratch statistics interview implementations (stdlib + numpy only, no scipy.stats).

Covers the coding problems in interview_coding_from_scratch.md:
  1. Two-sample permutation test (mean difference, exact and Monte Carlo)
  2. Two-sample permutation test (proportion difference)
  3. Bootstrap percentile confidence intervals (mean, median, difference in means)
  4. Simple and multiple OLS from scratch (normal equations / lstsq, R^2, adjusted R^2, SEs)
  5. Welch's two-sample t-test and the two-proportion z-test from scratch
  6. Confusion matrix, precision, recall, F1 and ROC-AUC (rank-based and trapezoidal)
  7. Weighted mean and variance, IQR outlier flags, SRM chi-square goodness-of-fit

Every result is checked with assertions against closed-form values, exhaustive
enumeration, or reference values computed independently. Deterministic (fixed seeds).

Run from the repository root:
    python code/32_from_scratch_interview_checks.py
"""
import itertools
import math

import numpy as np

FAILS = []


def check(name, got, want, tol=1e-9):
    got_a = np.asarray(got, dtype=float)
    want_a = np.asarray(want, dtype=float)
    ok = got_a.shape == want_a.shape and np.allclose(got_a, want_a, atol=tol, rtol=1e-7)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: {np.round(got_a, 6)} (expected {np.round(want_a, 6)})")
    if not ok:
        FAILS.append(name)


def ok(name, cond, detail=""):
    print(f"{'OK  ' if cond else 'FAIL'} {name}{': ' + detail if detail else ''}")
    if not cond:
        FAILS.append(name)


# ---------------------------------------------------------------------------
# Distribution tails without scipy
# ---------------------------------------------------------------------------
def normal_sf(z):
    """Upper tail of the standard normal, P(Z > z)."""
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def _betacf(a, b, x, max_iter=300, eps=3e-14):
    """Continued fraction for the incomplete beta function (modified Lentz)."""
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / (c if abs(c) > tiny else tiny)
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / (c if abs(c) > tiny else tiny)
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def reg_inc_beta(a, b, x):
    """Regularized incomplete beta I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    ln_front = (math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                + a * math.log(x) + b * math.log1p(-x))
    front = math.exp(ln_front)
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - front * _betacf(b, a, 1.0 - x) / b


def student_t_two_sided_p(t, df):
    """Two-sided p-value P(|T_df| >= |t|)."""
    t = abs(float(t))
    x = df / (df + t * t)
    return reg_inc_beta(df / 2.0, 0.5, x)


def chi2_sf_df1(x):
    """Upper tail of chi-square with 1 df: P(chi2_1 > x) = 2 * P(Z > sqrt(x))."""
    if x <= 0:
        return 1.0
    return math.erfc(math.sqrt(x / 2.0))


def chi2_sf_df2(x):
    """Upper tail of chi-square with 2 df: exp(-x / 2)."""
    return math.exp(-x / 2.0) if x > 0 else 1.0


# ---------------------------------------------------------------------------
# 1-2. Permutation tests
# ---------------------------------------------------------------------------
def permutation_test_mean(a, b, n_perm=10000, seed=0, exact_limit=200000):
    """Two-sided permutation test for mean(a) - mean(b).

    Enumerates all splits when C(n+m, n) <= exact_limit, otherwise samples
    random permutations. Returns (observed difference, p-value, method).
    """
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    obs = a.mean() - b.mean()
    pooled = np.concatenate([a, b])
    n, total = len(a), len(pooled)
    n_splits = math.comb(total, n)
    extreme = 0
    if n_splits <= exact_limit:
        for idx in itertools.combinations(range(total), n):
            mask = np.zeros(total, dtype=bool)
            mask[list(idx)] = True
            d = pooled[mask].mean() - pooled[~mask].mean()
            extreme += abs(d) >= abs(obs) - 1e-12
        return obs, extreme / n_splits, f"exact ({n_splits} splits)"
    rng = np.random.default_rng(seed)
    for _ in range(n_perm):
        perm = rng.permutation(pooled)
        d = perm[:n].mean() - perm[n:].mean()
        extreme += abs(d) >= abs(obs) - 1e-12
    # add-one correction keeps Monte Carlo p-values from being exactly zero
    return obs, (extreme + 1) / (n_perm + 1), f"Monte Carlo ({n_perm} permutations)"


def permutation_test_proportion(success_a, n_a, success_b, n_b):
    """Exact two-sided permutation test for a difference in proportions.

    Permuting binary labels is equivalent to the hypergeometric distribution,
    so the exact p-value is a finite sum (no sampling needed).
    """
    total_success = success_a + success_b
    total = n_a + n_b
    obs = success_a / n_a - success_b / n_b
    denom = math.comb(total, n_a)
    p = 0.0
    lo = max(0, n_a - (total - total_success))
    hi = min(n_a, total_success)
    for k in range(lo, hi + 1):
        prob = math.comb(total_success, k) * math.comb(total - total_success, n_a - k) / denom
        d = k / n_a - (total_success - k) / n_b
        if abs(d) >= abs(obs) - 1e-12:
            p += prob
    return obs, p


# ---------------------------------------------------------------------------
# 3. Bootstrap
# ---------------------------------------------------------------------------
def bootstrap_percentile_ci(x, stat=np.mean, n_boot=10000, alpha=0.05, seed=42):
    """Percentile bootstrap CI for a one-sample statistic."""
    x = np.asarray(x, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), size=(n_boot, len(x)))
    samples = x[idx]
    if stat is np.mean:
        boots = samples.mean(axis=1)
    elif stat is np.median:
        boots = np.median(samples, axis=1)
    else:
        boots = np.array([stat(row) for row in samples])
    lo, hi = np.percentile(boots, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(stat(x)), float(lo), float(hi)


def bootstrap_diff_means_ci(a, b, n_boot=10000, alpha=0.05, seed=42):
    """Percentile bootstrap CI for mean(a) - mean(b), resampling each group separately."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    rng = np.random.default_rng(seed)
    ba = a[rng.integers(0, len(a), size=(n_boot, len(a)))].mean(axis=1)
    bb = b[rng.integers(0, len(b), size=(n_boot, len(b)))].mean(axis=1)
    diffs = ba - bb
    lo, hi = np.percentile(diffs, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(a.mean() - b.mean()), float(lo), float(hi)


# ---------------------------------------------------------------------------
# 4. OLS
# ---------------------------------------------------------------------------
def ols_fit(X, y, add_intercept=True):
    """OLS via least squares. X is (n, p) without the intercept column.

    Returns dict with coefficients, fitted values, residuals, R^2, adjusted R^2,
    residual standard error and coefficient standard errors.
    """
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X[:, None]
    y = np.asarray(y, dtype=float)
    n = len(y)
    design = np.column_stack([np.ones(n), X]) if add_intercept else X
    beta, *_ = np.linalg.lstsq(design, y, rcond=None)
    fitted = design @ beta
    resid = y - fitted
    k = design.shape[1]            # parameters including intercept
    p = k - 1 if add_intercept else k
    sse = float(resid @ resid)
    sst = float(((y - y.mean()) ** 2).sum()) if add_intercept else float(y @ y)
    r2 = 1.0 - sse / sst
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / (n - p - 1)
    dof = n - k
    sigma2 = sse / dof
    cov = sigma2 * np.linalg.inv(design.T @ design)
    se = np.sqrt(np.diag(cov))
    return {
        "beta": beta, "fitted": fitted, "resid": resid, "r2": r2, "adj_r2": adj_r2,
        "sigma": math.sqrt(sigma2), "se": se, "dof": dof,
    }


def simple_ols_closed_form(x, y):
    """Simple OLS from the textbook formulas."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    b1 = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    b0 = y.mean() - b1 * x.mean()
    return b0, b1


# ---------------------------------------------------------------------------
# 5. Welch t-test and two-proportion z-test
# ---------------------------------------------------------------------------
def welch_t_test(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    n1, n2 = len(a), len(b)
    v1, v2 = a.var(ddof=1), b.var(ddof=1)
    se2 = v1 / n1 + v2 / n2
    t = (a.mean() - b.mean()) / math.sqrt(se2)
    df = se2 ** 2 / ((v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1))
    return t, df, student_t_two_sided_p(t, df)


def two_proportion_z_test(success_a, n_a, success_b, n_b):
    """Pooled two-proportion z-test (two-sided), H0: p_a = p_b."""
    p1, p2 = success_a / n_a, success_b / n_b
    pooled = (success_a + success_b) / (n_a + n_b)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    z = (p1 - p2) / se
    return p1, p2, z, 2 * normal_sf(abs(z))


# ---------------------------------------------------------------------------
# 6. Classification metrics
# ---------------------------------------------------------------------------
def confusion_counts(y_true, y_pred):
    y_true = np.asarray(y_true).astype(int)
    y_pred = np.asarray(y_pred).astype(int)
    tp = int(((y_true == 1) & (y_pred == 1)).sum())
    fp = int(((y_true == 0) & (y_pred == 1)).sum())
    fn = int(((y_true == 1) & (y_pred == 0)).sum())
    tn = int(((y_true == 0) & (y_pred == 0)).sum())
    return tp, fp, fn, tn


def precision_recall_f1(y_true, y_pred):
    tp, fp, fn, tn = confusion_counts(y_true, y_pred)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    accuracy = (tp + tn) / (tp + fp + fn + tn)
    return precision, recall, f1, accuracy


def _average_ranks(scores):
    """Ranks starting at 1, ties get the average rank."""
    scores = np.asarray(scores, dtype=float)
    order = np.argsort(scores, kind="mergesort")
    ranks = np.empty(len(scores), dtype=float)
    sorted_scores = scores[order]
    i = 0
    while i < len(scores):
        j = i
        while j + 1 < len(scores) and sorted_scores[j + 1] == sorted_scores[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks


def roc_auc_rank(y_true, scores):
    """AUC = (sum of positive ranks - n_pos (n_pos + 1) / 2) / (n_pos * n_neg)."""
    y_true = np.asarray(y_true).astype(int)
    ranks = _average_ranks(scores)
    n_pos = int(y_true.sum())
    n_neg = len(y_true) - n_pos
    return float((ranks[y_true == 1].sum() - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg))


def roc_curve_points(y_true, scores):
    """ROC points (fpr, tpr) as the threshold moves from +inf downward."""
    y_true = np.asarray(y_true).astype(int)
    scores = np.asarray(scores, dtype=float)
    thresholds = np.unique(scores)[::-1]
    n_pos, n_neg = y_true.sum(), (y_true == 0).sum()
    fpr, tpr = [0.0], [0.0]
    for t in thresholds:
        pred = scores >= t
        tpr.append(((pred) & (y_true == 1)).sum() / n_pos)
        fpr.append(((pred) & (y_true == 0)).sum() / n_neg)
    return np.array(fpr), np.array(tpr)


def roc_auc_trapezoid(y_true, scores):
    fpr, tpr = roc_curve_points(y_true, scores)
    return float(np.sum((fpr[1:] - fpr[:-1]) * (tpr[1:] + tpr[:-1]) / 2.0))


# ---------------------------------------------------------------------------
# 7. Weighted statistics, IQR flags, SRM
# ---------------------------------------------------------------------------
def weighted_mean(x, w):
    x = np.asarray(x, dtype=float)
    w = np.asarray(w, dtype=float)
    return float((w * x).sum() / w.sum())


def weighted_variance(x, w, unbiased=True):
    """Frequency-weight variance. unbiased uses denominator sum(w) - 1."""
    x = np.asarray(x, dtype=float)
    w = np.asarray(w, dtype=float)
    mu = weighted_mean(x, w)
    denom = w.sum() - 1.0 if unbiased else w.sum()
    return float((w * (x - mu) ** 2).sum() / denom)


def iqr_outlier_flags(x, k=1.5):
    x = np.asarray(x, dtype=float)
    q1, q3 = np.percentile(x, [25, 75])  # linear interpolation, like numpy default
    iqr = q3 - q1
    lo, hi = q1 - k * iqr, q3 + k * iqr
    return (x < lo) | (x > hi), float(q1), float(q3), float(lo), float(hi)


def srm_chi_square(observed, expected_shares=None):
    """Chi-square goodness-of-fit for sample ratio mismatch. Returns (chi2, df)."""
    observed = np.asarray(observed, dtype=float)
    k = len(observed)
    shares = np.full(k, 1.0 / k) if expected_shares is None else np.asarray(expected_shares, dtype=float)
    expected = shares * observed.sum()
    chi2 = float(((observed - expected) ** 2 / expected).sum())
    return chi2, k - 1


def main():
    print("== Distribution helpers ==")
    check("normal two-sided tail at 1.959964", 2 * normal_sf(1.959963984540054), 0.05, tol=1e-9)
    # Reference t tail values (two-sided), from standard t tables
    check("t two-sided p, t=2.228, df=10", student_t_two_sided_p(2.228, 10), 0.0500, tol=5e-5)
    check("t two-sided p, t=2.086, df=20", student_t_two_sided_p(2.086, 20), 0.0500, tol=5e-5)
    check("t cdf symmetry at 0", student_t_two_sided_p(0.0, 7), 1.0)
    check("chi-square df=1 tail at 3.841459", chi2_sf_df1(3.841458820694124), 0.05, tol=1e-9)
    check("chi-square df=2 tail at 5.991465", chi2_sf_df2(5.991464547107979), 0.05, tol=1e-9)

    print("\n== 1. Permutation test, mean difference ==")
    a = [23, 25, 28, 30, 22, 27]
    b = [20, 21, 24, 19, 23, 22]
    obs, p, method = permutation_test_mean(a, b)
    print(f"   method: {method}")
    check("observed mean difference", obs, 4.3333333333, tol=1e-9)
    check("exact two-sided permutation p", p, 22 / 924, tol=1e-12)
    obs_mc, p_mc, method_mc = permutation_test_mean(a, b, n_perm=20000, seed=1, exact_limit=0)
    print(f"   method: {method_mc}")
    ok("Monte Carlo p close to exact p", abs(p_mc - p) < 0.01, f"mc={p_mc:.4f}, exact={p:.4f}")
    _, p_mc2, _ = permutation_test_mean(a, b, n_perm=20000, seed=1, exact_limit=0)
    ok("Monte Carlo is reproducible with the same seed", p_mc == p_mc2)

    print("\n== 2. Permutation test, proportion difference ==")
    # A: 60/200 conversions, B: 45/200
    d, p_prop = permutation_test_proportion(60, 200, 45, 200)
    # brute force over label assignments for cross-check
    labels = np.array([1] * 105 + [0] * 295)
    brute = 0.0
    # use the same hypergeometric but computed through enumeration of k is exact already;
    # cross-check with the pooled z-test, which should be close for n = 200 per arm.
    _, _, z_prop, p_z = two_proportion_z_test(60, 200, 45, 200)
    print(f"   diff={d:.4f}, exact permutation p={p_prop:.5f}, pooled z={z_prop:.4f}, z p={p_z:.5f}")
    check("proportion difference", d, 0.075)
    ok("exact permutation p is a probability", 0 < p_prop < 1)
    ok("exact permutation p is in the same range as the pooled z-test p", abs(p_prop - p_z) < 0.05,
       f"{p_prop:.5f} vs {p_z:.5f}")
    # tiny case checkable by hand: A successes 2/2, B successes 0/2. Splits of 2 successes among 4: C(4,2)=6
    # extreme allocations: both successes in A (1 way) or both in B (1 way) -> p = 2/6
    d_small, p_small = permutation_test_proportion(2, 2, 0, 2)
    check("tiny proportion permutation p", p_small, 2 / 6)

    print("\n== 3. Bootstrap percentile CIs ==")
    x = [12, 15, 14, 10, 18, 21, 13, 16, 11, 30, 17, 14]
    est, lo, hi = bootstrap_percentile_ci(x, np.mean, seed=42)
    est_m, lo_m, hi_m = bootstrap_percentile_ci(x, np.median, seed=42)
    print(f"   mean {est:.4f}, 95% CI [{lo:.4f}, {hi:.4f}]")
    print(f"   median {est_m:.4f}, 95% CI [{lo_m:.4f}, {hi_m:.4f}]")
    check("sample mean", est, np.mean(x))
    check("sample median", est_m, np.median(x))
    ok("mean CI contains the sample mean", lo < est < hi)
    ok("median CI contains the sample median", lo_m <= est_m <= hi_m)
    again = bootstrap_percentile_ci(x, np.mean, seed=42)
    other = bootstrap_percentile_ci(x, np.mean, seed=7)
    ok("same seed reproduces the CI exactly", again == (est, lo, hi))
    ok("different seed gives a (slightly) different CI", other != (est, lo, hi),
       f"seed 7 CI [{other[1]:.4f}, {other[2]:.4f}]")
    # normal-theory CI for the mean as a sanity band
    se = np.std(x, ddof=1) / math.sqrt(len(x))
    normal_ci = (est - 1.96 * se, est + 1.96 * se)
    print(f"   normal-theory 95% CI [{normal_ci[0]:.4f}, {normal_ci[1]:.4f}]")
    ok("bootstrap mean CI is in the same ballpark as the normal CI",
       abs(lo - normal_ci[0]) < 2.0 and abs(hi - normal_ci[1]) < 2.5)
    d_est, d_lo, d_hi = bootstrap_diff_means_ci(a, b, seed=42)
    print(f"   diff in means {d_est:.4f}, 95% CI [{d_lo:.4f}, {d_hi:.4f}]")
    check("difference in means", d_est, 4.3333333333, tol=1e-9)
    ok("difference CI excludes 0 (consistent with the permutation test)", d_lo > 0)

    print("\n== 4. OLS from scratch ==")
    xs = np.array([1, 2, 3, 4, 5, 6, 7, 8], dtype=float)
    ys = np.array([2.1, 3.9, 6.2, 7.8, 10.1, 11.8, 14.2, 15.9])
    b0, b1 = simple_ols_closed_form(xs, ys)
    fit = ols_fit(xs, ys)
    print(f"   simple OLS: intercept {b0:.4f}, slope {b1:.4f}, R^2 {fit['r2']:.4f}, "
          f"adj R^2 {fit['adj_r2']:.4f}, sigma {fit['sigma']:.4f}, SE {np.round(fit['se'], 4)}")
    check("lstsq coefficients match closed form", fit["beta"], [b0, b1])
    # closed-form checks
    sxx = ((xs - xs.mean()) ** 2).sum()
    resid = ys - (b0 + b1 * xs)
    sigma2 = (resid @ resid) / (len(xs) - 2)
    se_slope = math.sqrt(sigma2 / sxx)
    se_intercept = math.sqrt(sigma2 * (1 / len(xs) + xs.mean() ** 2 / sxx))
    check("slope SE", fit["se"][1], se_slope)
    check("intercept SE", fit["se"][0], se_intercept)
    check("residuals sum to ~0 with intercept", fit["resid"].sum(), 0.0, tol=1e-9)
    r_pearson = np.corrcoef(xs, ys)[0, 1]
    check("simple-regression R^2 equals squared correlation", fit["r2"], r_pearson ** 2)

    rng = np.random.default_rng(3)
    X = rng.normal(size=(60, 3))
    y = 1.5 + X @ np.array([2.0, -1.0, 0.5]) + rng.normal(scale=0.7, size=60)
    mfit = ols_fit(X, y)
    # normal equations solved explicitly
    design = np.column_stack([np.ones(len(y)), X])
    beta_ne = np.linalg.solve(design.T @ design, design.T @ y)
    print(f"   multiple OLS coefficients {np.round(mfit['beta'], 4)}, R^2 {mfit['r2']:.4f}, "
          f"adj R^2 {mfit['adj_r2']:.4f}")
    check("lstsq matches normal equations", mfit["beta"], beta_ne, tol=1e-9)
    check("multiple R^2 definition", mfit["r2"], 1 - (mfit["resid"] @ mfit["resid"]) / ((y - y.mean()) ** 2).sum())
    ok("adjusted R^2 is below R^2", mfit["adj_r2"] < mfit["r2"])
    ok("residuals orthogonal to every design column", np.allclose(design.T @ mfit["resid"], 0, atol=1e-9))

    print("\n== 5. Welch t-test and two-proportion z-test ==")
    t, df, p_t = welch_t_test(a, b)
    print(f"   Welch t={t:.4f}, df={df:.4f}, two-sided p={p_t:.5f}")
    check("Welch t statistic", t, 2.9591344484, tol=1e-8)
    check("Welch-Satterthwaite df", df, 8.2788433756, tol=1e-8)
    check("Welch two-sided p", p_t, 0.01749588086, tol=1e-8)
    p1, p2, z, p_z2 = two_proportion_z_test(120, 1000, 150, 1000)
    print(f"   proportions {p1:.3f} vs {p2:.3f}, z={z:.4f}, two-sided p={p_z2:.5f}")
    pooled = 270 / 2000
    z_hand = (0.12 - 0.15) / math.sqrt(pooled * (1 - pooled) * (2 / 1000))
    check("two-proportion z", z, z_hand)
    ok("two-proportion p matches normal tail", abs(p_z2 - 2 * normal_sf(abs(z_hand))) < 1e-12)

    print("\n== 6. Confusion matrix and ROC-AUC ==")
    y_true = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]
    y_pred = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
    tp, fp, fn, tn = confusion_counts(y_true, y_pred)
    precision, recall, f1, acc = precision_recall_f1(y_true, y_pred)
    print(f"   TP={tp} FP={fp} FN={fn} TN={tn}; precision={precision:.4f} recall={recall:.4f} "
          f"F1={f1:.4f} accuracy={acc:.4f}")
    check("confusion counts", [tp, fp, fn, tn], [4, 1, 1, 4])
    check("precision", precision, 0.8)
    check("recall", recall, 0.8)
    check("F1", f1, 0.8)
    scores = [0.9, 0.8, 0.7, 0.6, 0.55, 0.54, 0.53, 0.52, 0.51, 0.505,
              0.4, 0.39, 0.38, 0.37, 0.36, 0.35, 0.34, 0.33, 0.3, 0.1]
    labels_auc = [1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0]
    auc_rank = roc_auc_rank(labels_auc, scores)
    auc_trap = roc_auc_trapezoid(labels_auc, scores)
    # pairwise definition with tie = 0.5
    pos = [s for s, l in zip(scores, labels_auc) if l == 1]
    neg = [s for s, l in zip(scores, labels_auc) if l == 0]
    pair = sum((1.0 if p > q else 0.5 if p == q else 0.0) for p in pos for q in neg) / (len(pos) * len(neg))
    print(f"   AUC rank={auc_rank:.4f}, trapezoid={auc_trap:.4f}, pairwise={pair:.4f}")
    check("rank AUC equals pairwise AUC", auc_rank, pair)
    check("trapezoidal AUC equals rank AUC", auc_trap, auc_rank)
    tied_scores = [0.9, 0.8, 0.8, 0.5, 0.5, 0.2]
    tied_labels = [1, 1, 0, 1, 0, 0]
    check("AUC with ties: rank vs trapezoid", roc_auc_rank(tied_labels, tied_scores),
          roc_auc_trapezoid(tied_labels, tied_scores))
    check("perfect ranking AUC", roc_auc_rank([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9]), 1.0)
    check("reversed ranking AUC", roc_auc_rank([1, 1, 0, 0], [0.1, 0.2, 0.8, 0.9]), 0.0)

    print("\n== 7. Weighted stats, IQR flags, SRM ==")
    vals = [10, 20, 30]
    wts = [1, 1, 2]
    check("weighted mean", weighted_mean(vals, wts), 22.5)
    expanded = [10, 20, 30, 30]
    check("weighted variance (unbiased) equals variance of expanded data",
          weighted_variance(vals, wts, unbiased=True), np.var(expanded, ddof=1))
    data = [10, 12, 11, 13, 12, 14, 11, 12, 13, 40, 9]
    flags, q1, q3, lo_f, hi_f = iqr_outlier_flags(data)
    print(f"   Q1={q1}, Q3={q3}, fences=[{lo_f}, {hi_f}], flagged={np.array(data)[flags].tolist()}")
    ok("IQR rule flags the 40", np.array(data)[flags].tolist() == [40])
    chi2, dof = srm_chi_square([10200, 9800])
    print(f"   SRM chi2={chi2:.4f}, df={dof}, p={chi2_sf_df1(chi2):.5f}")
    check("SRM chi-square", chi2, 8.0)
    check("SRM p-value df=1", chi2_sf_df1(chi2), 0.004677734981047266, tol=1e-12)
    chi2_3, dof_3 = srm_chi_square([3400, 3300, 3300], [1 / 3, 1 / 3, 1 / 3])
    print(f"   3-arm SRM chi2={chi2_3:.4f}, df={dof_3}")
    check("3-arm SRM chi-square", chi2_3, 2.0, tol=1e-9)
    ok("3-arm df is 2", dof_3 == 2)

    print()
    if FAILS:
        print(f"{len(FAILS)} check(s) failed: {FAILS}")
        raise SystemExit(1)
    print("All from-scratch checks passed.")


if __name__ == "__main__":
    main()
