"""Round 8 checks: distributions, CLT simulation, confidence interval, p-value, Type II error.

Deterministic. Run from the repository root: python code/26_round8_distributions_inference.py
"""
import numpy as np
from scipy import stats

FAILS = []


def check(name, got, want, tol=5e-4, rtol=1e-5):
    ok = np.allclose(np.asarray(got, dtype=float), np.asarray(want, dtype=float), atol=tol, rtol=rtol)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: {np.round(got, 4)} (note: {want})")
    if not ok:
        FAILS.append(name)


# Bernoulli
check("Bernoulli p=0.6 mean", 0.6, 0.6)
check("Bernoulli p=0.6 variance", 0.6 * 0.4, 0.24)

# Standardization
x = np.array([1, 2, 3, 4, 5.0])
check("population SD of 1..5", x.std(), np.sqrt(2))
check("z-scores of 1..5", (x - x.mean()) / x.std(), [-1.4142, -0.7071, 0, 0.7071, 1.4142])
check("z of 4.25, mu=4 sigma=1", (4.25 - 4) / 1, 0.25)
check("P(X<=2.5), mu=4 sigma=1", stats.norm.cdf(-1.5), 0.0668)

# Uniform candy shop
a, b = 10, 40
check("uniform P(15<=X<=30)", (30 - 15) / (b - a), 0.5)
check("uniform P(X>=20)", (40 - 20) / (b - a), 0.6667)
check("uniform mean", (a + b) / 2, 25)
check("uniform variance", (b - a) ** 2 / 12, 75)

# Log-normal
for s, mean, var, skew in [(0.25, 1.032, 0.069, 0.78), (0.5, 1.133, 0.365, 1.75), (1.0, 1.649, 4.671, 6.18)]:
    d = stats.lognorm(s)
    check(f"lognormal sigma={s} median", d.median(), 1.0)
    check(f"lognormal sigma={s} mean", d.mean(), mean, 1e-3)
    check(f"lognormal sigma={s} variance", d.var(), var, 1e-3)
    check(f"lognormal sigma={s} skewness", stats.lognorm.stats(s, moments="s"), skew, 5e-3)

# Pareto
pa = stats.pareto(2)  # xm = 1
check("Pareto alpha=2 P(X>2)", pa.sf(2), 0.25)
check("Pareto alpha=2 P(X>4)", pa.sf(4), 0.0625)
check("Pareto alpha=2 median", pa.median(), np.sqrt(2))
check("Pareto alpha=2 mean", pa.mean(), 2.0)
for al, share in [(1.1609640474436653, 0.80), (2, 0.4472), (3, 0.3420)]:
    check(f"Pareto alpha={al:.3f} top-20% share", 0.2 ** (1 - 1 / al), share)

# QQ plotting positions
check("normal quantiles at (i-0.5)/5", stats.norm.ppf((np.arange(1, 6) - 0.5) / 5),
      [-1.2816, -0.5244, 0, 0.5244, 1.2816])

# CLT simulation (same seed and order as the note)
rng = np.random.default_rng(8)
expected = {
    ("expo", 1): (0.980, 1.901), ("expo", 2): (0.698, 1.393), ("expo", 5): (0.449, 0.889),
    ("expo", 30): (0.184, 0.374), ("expo", 100): (0.100, 0.213),
    ("uniform", 1): (0.287, 0.016), ("uniform", 30): (0.053, -0.010),
    ("bern01", 1): (0.299, 2.687), ("bern01", 5): (0.135, 1.197),
    ("bern01", 30): (0.055, 0.481), ("bern01", 100): (0.030, 0.279),
}
gens = {"expo": lambda s: rng.exponential(1, s), "uniform": lambda s: rng.uniform(0, 1, s),
        "bern01": lambda s: rng.binomial(1, 0.1, s)}
for name in ["expo", "uniform", "bern01"]:
    for n in [1, 2, 5, 30, 100]:
        m = gens[name]((20000, n)).mean(axis=1)
        if (name, n) in expected:
            sd, sk = expected[(name, n)]
            check(f"CLT {name} n={n} SD of means", round(m.std(), 3), sd, 1.5e-3)
            check(f"CLT {name} n={n} skewness of means", round(stats.skew(m), 3), sk, 1.5e-3)

# Confidence interval
se = 10 / np.sqrt(25)
tc = stats.t.ppf(0.975, 24)
check("t critical df=24", tc, 2.064, 1e-3)
check("t interval", [60 - tc * se, 60 + tc * se], [55.872, 64.128], 1e-3)
zc = stats.norm.ppf(0.975)
check("z interval", [60 - zc * se, 60 + zc * se], [56.08, 63.92], 1e-3)

# Coin p-value
check("100 tosses, 80 heads, two-sided p", 2 * stats.binom.sf(79, 100, 0.5), 1.116e-9, 1e-12, rtol=1e-3)
for n, k, prob in [(20, 15, 0.0414), (30, 21, 0.0428)]:
    check(f"n={n} rejection cut-off", k, k)
    check(f"n={n} two-sided tail prob at cut-off {k}", 2 * stats.binom.sf(k - 1, n, 0.5), prob, 1e-4)

# Type II error, one-sided z test, true mean 104
for n, thr, beta in [(25, 103.29, 0.361), (64, 102.06, 0.060), (100, 101.64, 0.009)]:
    se_n = 10 / np.sqrt(n)
    c = 100 + stats.norm.ppf(0.95) * se_n
    check(f"n={n} rejection threshold", c, thr, 6e-3)
    check(f"n={n} beta", stats.norm.cdf(c, 104, se_n), beta, 1.5e-3)

print()
if FAILS:
    raise SystemExit(f"{len(FAILS)} checks failed: {FAILS}")
print("All round 8 distribution/inference checks passed.")
