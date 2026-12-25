"""Round 12 checks: numerical claims in interview_qa_round12_pdf_compilation.md.

Deterministic (fixed seeds). Run from the repository root:
    python code/30_round12_pdf_interview_checks.py
"""
import numpy as np
from scipy import stats

FAILS = []


def check(name, got, want, tol=5e-4):
    ok = np.allclose(np.asarray(got, dtype=float), np.asarray(want, dtype=float), atol=tol, rtol=1e-4)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: {np.round(got, 5)} (note: {want})")
    if not ok:
        FAILS.append(name)


def ok(name, cond, detail=""):
    print(f"{'OK  ' if cond else 'FAIL'} {name}{': ' + detail if detail else ''}")
    if not cond:
        FAILS.append(name)


# Q1: shooting star, at least one in an hour
check("Q1. 1 - 0.8^4", 1 - 0.8 ** 4, 0.5904)

# Q2: die -> uniform 1..7 by rejection; each output hit by exactly 5 of 35 kept pairs
pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
kept = [p for p in pairs if p != (6, 6)]
outs = [((6 * (a - 1) + b - 1) % 7) + 1 for a, b in kept]
counts = [outs.count(v) for v in range(1, 8)]
ok("Q2. 35 kept pairs, 5 per output", len(kept) == 35 and counts == [5] * 7, f"counts={counts}")
rng = np.random.default_rng(12)
rolls = 0
draws = []
while len(draws) < 70000:
    a, b = rng.integers(1, 7, size=2)
    rolls += 1
    if a == 6 and b == 6:
        continue
    draws.append(((6 * (a - 1) + b - 1) % 7) + 1)
draws = np.array(draws)
freq = np.array([(draws == v).mean() for v in range(1, 8)])
chi2, pval = stats.chisquare([(draws == v).sum() for v in range(1, 8)])
ok("Q2. simulated outputs uniform on 1..7", pval > 0.01, f"chi2 p={pval:.3f}, freqs={np.round(freq, 4)}")
check("Q2. expected roll-pairs per output 36/35", rolls / len(draws), 36 / 35, tol=0.01)

# Q3: two children, at least one girl -> 1/3 by enumeration
space = ["BB", "BG", "GB", "GG"]
cond = [s for s in space if "G" in s]
check("Q3. P(GG | at least one girl)", cond.count("GG") / len(cond), 1 / 3)
older_girl = [s for s in space if s[0] == "G"]
check("Q3. P(GG | older is girl)", older_girl.count("GG") / len(older_girl), 0.5)

# Q4: double-headed coin
like_fair = 0.999 / 1024
like_dbl = 0.001
post_dbl = like_dbl / (like_fair + like_dbl)
post_fair = like_fair / (like_fair + like_dbl)
check("Q4. P(fair | 10 heads)", post_fair, 0.4938, tol=1e-4)
check("Q4. P(double | 10 heads)", post_dbl, 0.5062, tol=1e-4)
check("Q4. P(next head | 10 heads)", post_fair * 0.5 + post_dbl, 0.7531, tol=1e-4)

# Q11: 95% CI coverage for a normal mean, n=25, 20000 repetitions
rng = np.random.default_rng(11)
reps, n = 20000, 25
x = rng.normal(10, 2, size=(reps, n))
m, s = x.mean(axis=1), x.std(axis=1, ddof=1)
h = stats.t.ppf(0.975, n - 1) * s / np.sqrt(n)
cov = np.mean((m - h <= 10) & (10 <= m + h))
check("Q11. 95% t-interval coverage", cov, 0.95, tol=0.006)

# Q12/Q13: Type I error, Type II error and power for two-sided z-test, sigma=1, delta=0.5, alpha=0.05
alpha, delta = 0.05, 0.5
zc = stats.norm.ppf(1 - alpha / 2)
rng = np.random.default_rng(13)
sims = 200000
for n_ in (30,):
    z0 = rng.normal(0, 1, size=(sims, n_)).mean(axis=1) * np.sqrt(n_)
    z1 = rng.normal(delta, 1, size=(sims, n_)).mean(axis=1) * np.sqrt(n_)
    t1 = np.mean(np.abs(z0) > zc)
    power_sim = np.mean(np.abs(z1) > zc)
    check(f"Q12. Type I rate at n={n_}", t1, alpha, tol=0.003)
    se = 1 / np.sqrt(n_)
    power = stats.norm.sf(zc - delta / se) + stats.norm.cdf(-zc - delta / se)
    check(f"Q13. power formula n={n_}", power, 0.7819, tol=1e-3)
    check(f"Q13. simulated power n={n_}", power_sim, power, tol=0.004)
    check(f"Q12. Type II error n={n_}", 1 - power, 0.2181, tol=1e-3)
for n_, want in ((20, 0.6088), (50, 0.9424), (64, 0.9793)):
    se = 1 / np.sqrt(n_)
    power = stats.norm.sf(zc - delta / se) + stats.norm.cdf(-zc - delta / se)
    check(f"Q13. power n={n_}", power, want, tol=1e-3)

# Q17: interaction slopes
b_x, b_xd = 2.0, 1.5
check("Q17. slope when D=0", b_x, 2.0)
check("Q17. slope when D=1", b_x + b_xd, 3.5)

# Q19: VIF = 1 / (1 - R^2), checked against variance inflation from a simulation
rng = np.random.default_rng(19)
N = 4000
x1 = rng.normal(size=N)
x2 = 0.8 * x1 + np.sqrt(1 - 0.8 ** 2) * rng.normal(size=N)
r2 = stats.linregress(x1, x2).rvalue ** 2
vif = 1 / (1 - r2)
X = np.column_stack([np.ones(N), x1, x2])
X1 = np.column_stack([np.ones(N), x1])
# variance inflation relative to the same x1 alone, both with unit error variance
v_multi = np.linalg.inv(X.T @ X)[1, 1]
v_single = np.linalg.inv(X1.T @ X1)[1, 1]
check("Q19. VIF from 1/(1-R^2) vs variance ratio", vif, v_multi / v_single, tol=0.01)

# Q20: CLT, skewness of the sample mean from Exponential(1), skewness 2
rng = np.random.default_rng(20)
for n_, want, tol in ((1, 2.0, 0.05), (10, 2 / np.sqrt(10), 0.05), (100, 0.2, 0.03)):
    means = rng.exponential(1.0, size=(100000, n_)).mean(axis=1)
    check(f"Q20. skewness of mean, n={n_}", stats.skew(means), want, tol=tol)

# Q27: share within 1 SD of the median
check("Q27. normal within 1 SD", stats.norm.cdf(1) - stats.norm.cdf(-1), 0.6827, tol=1e-4)
med = np.log(2)
inside = stats.expon.cdf(med + 1) - stats.expon.cdf(max(0, med - 1))
check("Q27. exponential within 1 SD of median", inside, 0.8161, tol=1e-4)
check("Q27. exponential outside", 1 - inside, 0.1839, tol=1e-4)

print()
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("All Round 12 checks passed.")
