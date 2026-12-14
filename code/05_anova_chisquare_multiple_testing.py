"""Chapter 3: ANOVA (formula + permutation), chi-square, Fisher's exact, multiple testing.

Run: python code/05_anova_chisquare_multiple_testing.py
"""
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multitest import multipletests

rng = np.random.default_rng(5)
# Four page designs, five sessions each (stickiness in seconds)
df = pd.DataFrame({
    "page": np.repeat(["P1", "P2", "P3", "P4"], 5),
    "time": np.concatenate([rng.normal(m, 20, 5) for m in (165, 190, 175, 160)]),
})

# One-way ANOVA: F = between-group variance / within-group variance
f = stats.f_oneway(*[g["time"].values for _, g in df.groupby("page")])
print(f"one-way ANOVA F={f.statistic:.3f} p={f.pvalue:.4f}")
print(anova_lm(ols("time ~ C(page)", data=df).fit()).round(3))

# Permutation ANOVA: shuffle labels, use variance of group means as statistic
obs_var = df.groupby("page")["time"].mean().var()
perm = []
for _ in range(3000):
    shuffled = df.assign(time=rng.permutation(df["time"].values))
    perm.append(shuffled.groupby("page")["time"].mean().var())
print(f"permutation ANOVA p = {np.mean(np.array(perm) >= obs_var):.4f}")

# Kruskal-Wallis: rank-based (non-parametric) alternative to one-way ANOVA
print(f"Kruskal-Wallis p = {stats.kruskal(*[g['time'] for _, g in df.groupby('page')]).pvalue:.4f}")

# Chi-square test of independence: clicks for three headlines
table = np.array([[14, 8, 12], [986, 992, 988]])  # rows: click, no-click
chi2, p, dof, expected = stats.chi2_contingency(table)
print(f"\nchi-square={chi2:.3f} dof={dof} p={p:.4f}")
print("expected counts:\n", expected.round(1))

# Fisher's exact test for small 2x2 tables
print("Fisher exact p =", round(stats.fisher_exact([[3, 1], [1, 3]]).pvalue, 4))

# Multiple testing: 20 tests where all nulls are true
pvals = np.array([stats.ttest_ind(rng.normal(size=30), rng.normal(size=30)).pvalue for _ in range(20)])
print(f"\nraw p<0.05: {np.sum(pvals < 0.05)} of 20 (all nulls true)")
for method in ("bonferroni", "holm", "fdr_bh"):
    rej = multipletests(pvals, alpha=0.05, method=method)[0]
    print(f"{method:10s} rejections: {rej.sum()}")
print(f"P(at least one false positive in 20 tests at 0.05) = {1 - 0.95**20:.3f}")
