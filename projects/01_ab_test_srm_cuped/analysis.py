"""Project 1: A/B test readout with an SRM check and CUPED variance reduction.

Data: SIMULATED with a fixed seed (no download). Each row is one user in a
two-week experiment on a checkout page. Columns:
  user_id, variant ('control'/'treatment'), pre_sessions (sessions in the two
  weeks BEFORE the experiment), sessions (sessions during the experiment),
  converted (1 if the user purchased during the experiment).
A second simulated log shows what a broken assignment looks like (SRM).

Run from the repo root:  python projects/01_ab_test_srm_cuped/analysis.py
"""
import numpy as np
import pandas as pd
from scipy import stats

SEED = 20270101
N_USERS = 20_000


def simulate(seed=SEED, n=N_USERS, true_lift=0.15, broken=False):
    rng = np.random.default_rng(seed)
    # Broken variant: treatment users who bounce quickly are under-logged.
    p_treat = 0.5
    variant = np.where(rng.random(n) < p_treat, "treatment", "control")
    # Pre-period activity: skewed count, drives later activity.
    pre = rng.poisson(3.0, n) + rng.poisson(1.0, n)
    base = 3.0 + 0.6 * pre + rng.normal(0, 1.8, n)
    sessions = np.clip(base + true_lift * (variant == "treatment"), 0, None)
    p_conv = 1 / (1 + np.exp(-(-2.6 + 0.12 * sessions)))
    converted = (rng.random(n) < p_conv).astype(int)
    df = pd.DataFrame({
        "user_id": np.arange(n),
        "variant": variant,
        "pre_sessions": pre,
        "sessions": sessions.round(2),
        "converted": converted,
    })
    if broken:
        drop = (df["variant"] == "treatment") & (df["sessions"] < 2.5) & (rng.random(n) < 0.6)
        df = df.loc[~drop].reset_index(drop=True)
    return df


def srm_check(df, planned=(0.5, 0.5)):
    counts = df["variant"].value_counts().reindex(["control", "treatment"]).to_numpy()
    expected = np.array(planned) * counts.sum()
    chi2 = float(((counts - expected) ** 2 / expected).sum())
    p = float(stats.chi2.sf(chi2, df=1))
    return counts, chi2, p


def welch_diff(a, b):
    """Mean(b) - Mean(a) with Welch CI and p-value (b = treatment, a = control)."""
    res = stats.ttest_ind(b, a, equal_var=False)
    ci = res.confidence_interval(confidence_level=0.95)
    diff = b.mean() - a.mean()
    return diff, float(ci.low), float(ci.high), float(res.pvalue), float(res.df)


def cuped(df, y="sessions", x="pre_sessions"):
    theta = np.cov(df[y], df[x], ddof=1)[0, 1] / np.var(df[x], ddof=1)
    adj = df[y] - theta * (df[x] - df[x].mean())
    return theta, adj


def main():
    pd.set_option("display.width", 120)
    df = simulate()
    print("=== Project 1: A/B test readout (SIMULATED data, seed", SEED, ") ===")
    print(f"rows: {len(df)}")

    # 1. EDA
    print("\n--- EDA: per-variant summary ---")
    summary = df.groupby("variant")[["pre_sessions", "sessions", "converted"]].agg(["count", "mean", "std", "median"])
    print(summary.round(3).to_string())
    skew = stats.skew(df["sessions"])
    print(f"sessions skewness (all users): {skew:.3f}")
    rho = df[["pre_sessions", "sessions"]].corr().iloc[0, 1]
    print(f"corr(pre_sessions, sessions): {rho:.3f}")
    pre_balance = welch_diff(df.loc[df.variant == "control", "pre_sessions"].to_numpy(float),
                             df.loc[df.variant == "treatment", "pre_sessions"].to_numpy(float))
    print(f"pre-period balance (treatment - control pre_sessions): {pre_balance[0]:.4f} "
          f"95% CI [{pre_balance[1]:.4f}, {pre_balance[2]:.4f}], p = {pre_balance[3]:.3f}")

    # 2. SRM
    print("\n--- SRM check (chi-square goodness of fit vs planned 50/50) ---")
    counts, chi2, p = srm_check(df)
    print(f"control = {counts[0]}, treatment = {counts[1]}, chi2 = {chi2:.3f}, p = {p:.4f}")
    bad = simulate(seed=SEED + 1, broken=True)
    counts_b, chi2_b, p_b = srm_check(bad)
    print(f"broken log: control = {counts_b[0]}, treatment = {counts_b[1]}, chi2 = {chi2_b:.3f}, p = {p_b:.3g}")

    # 3. Primary metric: sessions per user
    c = df.loc[df.variant == "control", "sessions"].to_numpy(float)
    t = df.loc[df.variant == "treatment", "sessions"].to_numpy(float)
    diff, lo, hi, pval, dof = welch_diff(c, t)
    pooled_sd = np.sqrt(((len(c) - 1) * c.var(ddof=1) + (len(t) - 1) * t.var(ddof=1)) / (len(c) + len(t) - 2))
    print("\n--- Primary metric: sessions per user (Welch t-test) ---")
    print(f"control mean = {c.mean():.4f}, treatment mean = {t.mean():.4f}")
    print(f"difference = {diff:.4f} ({100 * diff / c.mean():.2f}% relative), 95% CI [{lo:.4f}, {hi:.4f}], "
          f"p = {pval:.4g}, df = {dof:.1f}")
    print(f"Cohen's d = {diff / pooled_sd:.4f}")
    mw = stats.mannwhitneyu(t, c, alternative="two-sided")
    print(f"Mann-Whitney U (robustness check) p = {mw.pvalue:.4g}")

    # 4. CUPED
    theta, adj = cuped(df)
    df = df.assign(sessions_cuped=adj)
    ca = df.loc[df.variant == "control", "sessions_cuped"].to_numpy(float)
    ta = df.loc[df.variant == "treatment", "sessions_cuped"].to_numpy(float)
    d2, lo2, hi2, p2, dof2 = welch_diff(ca, ta)
    var_ratio = df["sessions_cuped"].var(ddof=1) / df["sessions"].var(ddof=1)
    print("\n--- CUPED adjustment using pre_sessions ---")
    print(f"theta = {theta:.4f}")
    print(f"variance after CUPED / before = {var_ratio:.4f} (reduction {100 * (1 - var_ratio):.1f}%); 1 - rho^2 = {1 - rho ** 2:.4f}")
    print(f"CUPED difference = {d2:.4f}, 95% CI [{lo2:.4f}, {hi2:.4f}], p = {p2:.4g}")
    print(f"CI width raw = {hi - lo:.4f}, CUPED = {hi2 - lo2:.4f} ({100 * (1 - (hi2 - lo2) / (hi - lo)):.1f}% narrower)")
    print(f"relative CUPED lift = {100 * d2 / c.mean():.2f}% "
          f"[{100 * lo2 / c.mean():.2f}%, {100 * hi2 / c.mean():.2f}%]")

    # 5. Secondary metric: conversion (two-proportion z-test, unpooled CI)
    print("\n--- Secondary metric: conversion (two-proportion z-test) ---")
    g = df.groupby("variant")["converted"].agg(["sum", "count"])
    x1, n1 = g.loc["control"]
    x2, n2 = g.loc["treatment"]
    p1, p2c = x1 / n1, x2 / n2
    ppool = (x1 + x2) / (n1 + n2)
    se_pool = np.sqrt(ppool * (1 - ppool) * (1 / n1 + 1 / n2))
    z = (p2c - p1) / se_pool
    pz = 2 * stats.norm.sf(abs(z))
    se_un = np.sqrt(p1 * (1 - p1) / n1 + p2c * (1 - p2c) / n2)
    dconv = p2c - p1
    print(f"control = {x1}/{n1} ({100 * p1:.2f}%), treatment = {x2}/{n2} ({100 * p2c:.2f}%)")
    print(f"difference = {100 * dconv:.2f} pp, 95% CI [{100 * (dconv - 1.96 * se_un):.2f}, {100 * (dconv + 1.96 * se_un):.2f}] pp, "
          f"z = {z:.3f}, p = {pz:.4f}")
    print(f"relative lift = {100 * dconv / p1:.2f}%")

    # 6. Guardrail-style check: did the SRM-broken log change the answer?
    cb = bad.loc[bad.variant == "control", "sessions"].to_numpy(float)
    tb = bad.loc[bad.variant == "treatment", "sessions"].to_numpy(float)
    db = welch_diff(cb, tb)
    print("\n--- Why SRM matters: same analysis on the broken log ---")
    print(f"broken-log difference = {db[0]:.4f}, 95% CI [{db[1]:.4f}, {db[2]:.4f}], p = {db[3]:.4g}")


if __name__ == "__main__":
    main()
