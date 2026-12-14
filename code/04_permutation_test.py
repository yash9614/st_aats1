"""Chapter 3: permutation test vs Welch t-test (web 'stickiness' style A/B example).

Run: python code/04_permutation_test.py
"""
import numpy as np
from scipy import stats

rng = np.random.default_rng(3)
# Session times (seconds) for page A and page B, skewed like real dwell times
a = rng.gamma(shape=2.0, scale=60, size=21)
b = rng.gamma(shape=2.0, scale=80, size=15)
observed = b.mean() - a.mean()

def perm_diff(x, y, rng):
    pooled = np.concatenate([x, y])
    rng.shuffle(pooled)
    return pooled[len(x):].mean() - pooled[:len(x)].mean()

R = 10_000
diffs = np.array([perm_diff(a, b, rng) for _ in range(R)])
p_one_sided = (np.sum(diffs >= observed) + 1) / (R + 1)
print(f"observed diff (B-A) = {observed:.1f}s")
print(f"permutation p-value (one-sided) = {p_one_sided:.4f}")

# scipy has a permutation_test helper too
res = stats.permutation_test((b, a), lambda x, y: x.mean() - y.mean(),
                             n_resamples=9999, alternative="greater", random_state=11)
print(f"scipy permutation_test p-value = {res.pvalue:.4f}")

# Classical comparison: Welch's t-test (does not assume equal variances)
t = stats.ttest_ind(b, a, equal_var=False, alternative="greater")
print(f"Welch t = {t.statistic:.3f}, p = {t.pvalue:.4f}")

# Non-parametric rank alternative: Mann-Whitney U
u = stats.mannwhitneyu(b, a, alternative="greater")
print(f"Mann-Whitney U = {u.statistic:.0f}, p = {u.pvalue:.4f}")

# Conversion-rate A/B test: two-proportion permutation test
conv = np.array([0] * (23739 - 200) + [1] * 200 + [0] * (22588 - 182) + [1] * 182)
n_a = 23739
obs = conv[:n_a].mean() - conv[n_a:].mean()
perm = []
for _ in range(1000):
    rng.shuffle(conv)
    perm.append(conv[:n_a].mean() - conv[n_a:].mean())
print(f"\nconversion diff = {obs*100:.4f} pct points, perm p (one-sided) = {np.mean(np.array(perm) >= obs):.3f}")
