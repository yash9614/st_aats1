"""Project 6: bootstrap confidence intervals and a permutation test.

Question: do smokers and non-smokers tip differently, as a share of the bill?
Tips are skewed, so we compare means and medians with resampling methods and
check the result against a formula-based test.

Data: seaborn's "tips" dataset (244 restaurant bills with tip, party size,
smoker flag, day and time). Downloaded by seaborn on first use and cached.

Run from the repo root:  python projects/06_bootstrap_permutation/analysis.py
"""
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

SEED = 2027
B = 10_000


def boot_stat(x, stat, rng, b=B):
    idx = rng.integers(0, len(x), size=(b, len(x)))
    return stat(x[idx], axis=1)


def boot_diff(x, y, stat, rng, b=B):
    ix = rng.integers(0, len(x), size=(b, len(x)))
    iy = rng.integers(0, len(y), size=(b, len(y)))
    return stat(x[ix], axis=1) - stat(y[iy], axis=1)


def pct_ci(draws, level=0.95):
    a = (1 - level) / 2
    return np.quantile(draws, [a, 1 - a])


def main():
    tips = sns.load_dataset("tips")
    tips["tip_pct"] = 100 * tips["tip"] / tips["total_bill"]
    rng = np.random.default_rng(SEED)
    print("=== Project 6: bootstrap and permutation (seaborn tips) ===")
    print(f"rows = {len(tips)}")

    # 1. EDA
    print("\n--- EDA ---")
    print(tips[["total_bill", "tip", "tip_pct", "size"]].describe().round(2).to_string())
    print(f"skewness: tip = {stats.skew(tips.tip):.3f}, tip_pct = {stats.skew(tips.tip_pct):.3f}")
    g = tips.groupby("smoker", observed=True)["tip_pct"]
    print(g.agg(["count", "mean", "median", "std"]).round(3).to_string())

    # 2. Bootstrap CI for the overall median tip percentage, percentile and BCa
    print("\n--- Bootstrap CI for the median tip % (all tables) ---")
    x = tips["tip_pct"].to_numpy()
    med = np.median(x)
    draws = boot_stat(x, np.median, rng)
    lo, hi = pct_ci(draws)
    print(f"median tip % = {med:.3f}; percentile 95% CI [{lo:.3f}, {hi:.3f}]; bootstrap SE = {draws.std(ddof=1):.3f}")
    bca = stats.bootstrap((x,), np.median, n_resamples=B, method="BCa", rng=np.random.default_rng(SEED))
    print(f"BCa 95% CI [{bca.confidence_interval.low:.3f}, {bca.confidence_interval.high:.3f}]")
    mean_b = stats.bootstrap((x,), np.mean, n_resamples=B, method="BCa", rng=np.random.default_rng(SEED))
    t_ci = stats.t.interval(0.95, len(x) - 1, loc=x.mean(), scale=stats.sem(x))
    print(f"mean tip % = {x.mean():.3f}; t-interval [{t_ci[0]:.3f}, {t_ci[1]:.3f}]; "
          f"BCa bootstrap [{mean_b.confidence_interval.low:.3f}, {mean_b.confidence_interval.high:.3f}]")

    # 3. Difference between smokers and non-smokers
    s = tips.loc[tips.smoker == "Yes", "tip_pct"].to_numpy()
    ns = tips.loc[tips.smoker == "No", "tip_pct"].to_numpy()
    print("\n--- Smokers minus non-smokers: tip % ---")
    d_mean = boot_diff(s, ns, np.mean, rng)
    d_med = boot_diff(s, ns, np.median, rng)
    obs_mean = s.mean() - ns.mean()
    obs_med = np.median(s) - np.median(ns)
    lm, hm = pct_ci(d_mean)
    ld, hd = pct_ci(d_med)
    print(f"mean difference = {obs_mean:.3f} pp, bootstrap percentile 95% CI [{lm:.3f}, {hm:.3f}]")
    print(f"median difference = {obs_med:.3f} pp, bootstrap percentile 95% CI [{ld:.3f}, {hd:.3f}]")
    welch = stats.ttest_ind(s, ns, equal_var=False)
    wci = welch.confidence_interval()
    print(f"Welch t-test on means: t = {welch.statistic:.3f}, df = {welch.df:.1f}, p = {welch.pvalue:.4f}, "
          f"95% CI [{wci.low:.3f}, {wci.high:.3f}]")
    pooled = np.sqrt(((len(s) - 1) * s.var(ddof=1) + (len(ns) - 1) * ns.var(ddof=1)) / (len(s) + len(ns) - 2))
    print(f"Cohen's d = {obs_mean / pooled:.3f}")
    lev = stats.levene(s, ns, center="median")
    print(f"Levene test (spread): stat = {lev.statistic:.3f}, p = {lev.pvalue:.4f}; "
          f"SD smokers = {s.std(ddof=1):.3f}, SD non-smokers = {ns.std(ddof=1):.3f}")

    # 4. Permutation tests
    print("\n--- Permutation tests (difference of means and of medians) ---")
    perm_mean = stats.permutation_test((s, ns), lambda a, b: np.mean(a) - np.mean(b),
                                       permutation_type="independent", n_resamples=B,
                                       alternative="two-sided", rng=np.random.default_rng(SEED))
    perm_med = stats.permutation_test((s, ns), lambda a, b: np.median(a) - np.median(b),
                                      permutation_type="independent", n_resamples=B,
                                      alternative="two-sided", rng=np.random.default_rng(SEED))
    print(f"difference of means: p = {perm_mean.pvalue:.4f}")
    print(f"difference of medians: p = {perm_med.pvalue:.4f}")
    mw = stats.mannwhitneyu(s, ns, alternative="two-sided")
    print(f"Mann-Whitney U: p = {mw.pvalue:.4f}")

    # 5. Is the spread different? bootstrap CI for the SD ratio + permutation test
    print("\n--- Spread: SD ratio smokers / non-smokers ---")
    ix = rng.integers(0, len(s), size=(B, len(s)))
    iy = rng.integers(0, len(ns), size=(B, len(ns)))
    sd_ratio = s[ix].std(axis=1, ddof=1) / ns[iy].std(axis=1, ddof=1)
    lr, hr = pct_ci(sd_ratio)
    print(f"SD ratio = {s.std(ddof=1) / ns.std(ddof=1):.3f}, bootstrap percentile 95% CI [{lr:.3f}, {hr:.3f}]")
    perm_sd = stats.permutation_test((s, ns), lambda a, b: np.std(a, ddof=1) - np.std(b, ddof=1),
                                     permutation_type="independent", n_resamples=B,
                                     alternative="two-sided", rng=np.random.default_rng(SEED))
    print(f"permutation test on SD difference: p = {perm_sd.pvalue:.4f}")

    # 6. Outlier sensitivity: largest tip percentages
    print("\n--- Outlier sensitivity ---")
    top = tips.nlargest(3, "tip_pct")[["total_bill", "tip", "tip_pct", "smoker"]]
    print(top.round(2).to_string(index=False))
    trimmed = tips[tips.tip_pct < tips.tip_pct.max()]
    s2 = trimmed.loc[trimmed.smoker == "Yes", "tip_pct"].to_numpy()
    ns2 = trimmed.loc[trimmed.smoker == "No", "tip_pct"].to_numpy()
    d2 = boot_diff(s2, ns2, np.mean, rng)
    l2, h2 = pct_ci(d2)
    print(f"without the single largest tip %: mean difference = {s2.mean() - ns2.mean():.3f} pp, "
          f"bootstrap 95% CI [{l2:.3f}, {h2:.3f}]")

    # 7. Confounding check: party size and time of day
    print("\n--- Confounding check ---")
    print(pd.crosstab(tips.smoker, tips.time, normalize="index").round(3).to_string())
    print("mean party size by smoker:", tips.groupby("smoker", observed=True)["size"].mean().round(3).to_dict())
    print("median tip % by smoker and time:")
    print(tips.pivot_table(index="smoker", columns="time", values="tip_pct", aggfunc=["median", "count"], observed=True).round(3).to_string())


if __name__ == "__main__":
    main()
