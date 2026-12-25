"""Round 13 checks: numerical claims in interview_qa_round13_scanned_probability_notes.md.

Deterministic (enumeration or closed form). Run from the repository root:
    python code/31_round13_scanned_notes_checks.py
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, exp, log, sqrt

import numpy as np
from scipy import stats

FAILS = []


def check(name, got, want, tol=5e-4):
    ok = np.allclose(np.asarray(got, dtype=object).astype(float), np.asarray(want, dtype=object).astype(float), atol=tol, rtol=1e-4)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: {np.round(np.asarray(got, dtype=object).astype(float), 5)} (note: {want})")
    if not ok:
        FAILS.append(name)


def ok(name, cond, detail=""):
    print(f"{'OK  ' if cond else 'FAIL'} {name}{': ' + detail if detail else ''}")
    if not cond:
        FAILS.append(name)


def derange(n):
    return sum((-1) ** k * factorial(n) // factorial(k) for k in range(n + 1))


# Q1 LCM
lcm = sum(1 for a, b in product(range(5), repeat=2) if max(a, b) == 4) * sum(
    1 for a, b in product(range(4), repeat=2) if max(a, b) == 3)
check("Q1. ordered pairs with lcm 3^4 7^3", lcm, 63)

# Q2 committee
m = sum(comb(8, k) * comb(5, 11 - k) for k in range(6, 9))
n = sum(comb(5, f) * comb(8, 11 - f) for f in range(3, 6))
ok("Q2. m = n = 78", m == n == 78 == comb(13, 11), f"m={m}, n={n}")

# Q3 sections
sec = sum(comb(5, a) * comb(5, b) * comb(5, c) for a, b, c in product(range(1, 6), repeat=3) if a + b + c == 5)
check("Q3. section choices", sec, 2250)

# Q4 basketball
check("Q4. basketball", [comb(15, 9), comb(16, 12), comb(13, 9), comb(18, 12) - comb(16, 10)], [5005, 1820, 715, 10556])

# Q5 shoes by enumeration
shoes = [(i, s) for i in range(5) for s in "LR"]
cnt = {0: 0, 1: 0, 2: 0}
for pick in combinations(shoes, 4):
    cnt[sum(1 for i in range(5) if (i, "L") in pick and (i, "R") in pick)] += 1
ok("Q5. shoes exactly 1 / 2 / 0 pairs", (cnt[1], cnt[2], cnt[0]) == (120, 10, 80), str(cnt))

# Q6 HONOLULU
words = set("".join(p) for p in permutations("HONOLULU"))
good = sum(1 for w in words if all(abs(w.index(ch) - w.rindex(ch)) != 1 for ch in "OLU"))
ok("Q6. HONOLULU distinct words, no identical letters adjacent", len(words) == 5040 and good == 2220, f"good={good}")

# Q7 derangements
check("Q7. !7 and exactly two correct", [derange(7), comb(7, 2) * derange(5)], [1854, 924])

# Q8 cards
cards = sum(1 for p in permutations(range(1, 7)) if p[0] == 2 and all(p[i] != i + 1 for i in range(6)))
check("Q8. derangements with card 1 in envelope 2", cards, 53)

# Q9 hotel
hotel = 0
for pat in set(permutations([2, 2, 1, 1])):
    ways = factorial(6)
    for k in pat:
        ways //= factorial(k)
    hotel += ways
check("Q9. hotel assignments", hotel, 1080)

# Q10-Q12
onto = sum((-1) ** k * comb(3, k) * (3 - k) ** 10 for k in range(4))
check("Q10. books onto 3 students", onto, 55980)
sols = sum(1 for x, y in product(range(13), repeat=2) if x + y <= 12)
sols2 = sum(1 for x in range(2, 13) for y in range(13) if x + y <= 12)
check("Q11. stars and bars", [comb(9, 4), comb(17, 2), sols, sols2], [126, 136, 91, 66])
check("Q12. 1..1000 divisible by 2, 3 or 5", sum(1 for i in range(1, 1001) if i % 2 == 0 or i % 3 == 0 or i % 5 == 0), 734)

# Q13 circular
check("Q13. alternating, adjacent pair, necklaces", [2 * factorial(6) * factorial(7), 2 * factorial(6), comb(10, 4) * 3],
      [7257600, 1440, 630])

# Q14-Q19 probability
check("Q14. 5 before 7", Fraction(4, 10), 0.4)
check("Q15. alive, first path given monster", [1 - 0.55, Fraction(1, 10) / Fraction(55, 100)], [0.45, 2 / 11])
ph = Fraction(5, 12) * Fraction(1, 2) + Fraction(7, 12) * Fraction(2, 3)
pn = Fraction(5, 12) * Fraction(1, 2) / ph
check("Q16. next toss heads", pn * Fraction(1, 2) + (1 - pn) * Fraction(2, 3), Fraction(157, 258))
check("Q17. transferred ball white", Fraction(9, 25) / Fraction(13, 25), Fraction(9, 13))
ps = 0.6 * 0.3 + 0.4 * 0.6
check("Q18. P(T|S)", 0.18 / ps, 0.4286, tol=1e-4)
pq = Fraction(1, 3) * Fraction(1, 4)
q = pq / Fraction(1, 2)
neither = 1 - Fraction(1, 4) - q + pq
check("Q19. P(P^c | Q^c)", neither / (1 - q), Fraction(4, 5))

# Q20-Q25 expectation
check("Q20. quiz show", [0.6 * (200 + 0.8 * 100), 0.8 * (100 + 0.6 * 200)], [168, 176])
check("Q21. bus", (36 ** 2 + 40 ** 2 + 44 ** 2) / 120, 40.26667, tol=1e-4)
check("Q22. premium", 10000 * 0.02 + 0.1 * 10000, 1200)
check("Q23. married couples intact", 100 * comb(198, 50) / comb(200, 50), 56.15578, tol=1e-4)
check("Q24. distinct coupons", 20 * (1 - (19 / 20) ** 10), 8.02526, tol=1e-4)
check("Q25. E[S_100]", 100 * 10 / 15, 66.66667, tol=1e-4)

# Q26-Q29 densities
xs = np.linspace(0, 1, 20001)
integ = np.trapezoid(2 * xs ** 2 + xs, xs)
check("Q26. c = 6/7", 1 / integ, 6 / 7, tol=1e-6)
# a + b/3 = 1, a/2 + b/4 = 3/5
a, b = np.linalg.solve([[1, 1 / 3], [0.5, 0.25]], [1, 0.6])
check("Q27. a, b", [a, b], [0.6, 1.2])
check("Q28. t from median 3", 2, (6 - 4) / (2 - 1))
check("Q29. exponential median", log(2), 0.69315, tol=1e-5)

# Q30-Q33
p4 = stats.poisson.pmf(4, 5)
check("Q30. claims", [stats.poisson.cdf(2, 5), p4, stats.binom.pmf(3, 5, p4)], [0.12465, 0.17547, 0.03673], tol=1e-5)
check("Q31. two-day defectives <= 3", stats.poisson.cdf(3, 8), 0.04238, tol=1e-5)
pr = 1 - stats.binom.cdf(1, 10, 0.01)
check("Q32. returned packages", [pr, stats.binom.pmf(1, 3, pr)], [0.00427, 0.01269], tol=1e-5)
check("Q33. hypergeometric system", stats.hypergeom.cdf(6, 20, 15, 6) - stats.hypergeom.cdf(3, 20, 15, 6), 0.86868, tol=1e-5)

# Q34-Q36 uniform
rng = np.random.default_rng(13)
X = rng.uniform(2, 3, 400000)
Y = rng.uniform(1, 4, 400000)
check("Q34. P(Y<=X) and P(Y<=X^2)", [np.mean(Y <= X), np.mean(Y <= X ** 2)], [0.5, 1.0], tol=3e-3)
X = rng.uniform(0, 10, 400000)
Y = rng.uniform(0, 20, 400000)
check("Q35. P(X+Y>20)", np.mean(X + Y > 20), 0.25, tol=3e-3)
check("Q36. conditional uniform", 1.5 / 5, 0.3)

# Q37 precipitation
sd2 = 3.1 * sqrt(2)
check("Q37. precipitation", [1 - stats.norm.cdf((25 - 24.16) / sd2), 1 - stats.norm.cdf(3 / sd2)], [0.42403, 0.24689], tol=1e-5)

# Q38
lam1 = sqrt(2 / 0.5)
lam2 = sqrt(2 / (2 / 9))
ys = np.linspace(0, 60, 600001)
pval = np.trapezoid(lam2 * np.exp(-lam2 * ys) * (1 - np.exp(-lam1 * 2 * ys)), ys)
check("Q38. rates and P(X<2Y)", [lam1, lam2, pval], [2, 3, 4 / 7], tol=1e-5)
check("Q38. series system survives 3h", exp(-3 * (0.1 + 0.25 + 0.2 + 0.5)), 0.04285, tol=1e-5)
check("Q38. target distance > 3", 1 - stats.chi2.cdf(9 / 4, 3), 0.52217, tol=1e-5)

# Q39 covariance by enumeration
outs = list(product([0, 1], repeat=3))
xv = np.array([o[0] + o[1] for o in outs])
yv = np.array([o[1] + o[2] for o in outs])
check("Q39. Cov of overlapping head counts", np.mean(xv * yv) - xv.mean() * yv.mean(), 0.25)

# Q40
cov = (40 - 20) / 8
vy = 30 / 6
check("Q40. covariance and correlation", [cov, cov / sqrt(2 * vy * vy)], [2.5, 1 / (2 * sqrt(2))])

# Q41 simulation
g1 = rng.standard_normal(400000)
g2 = rng.standard_normal(400000)
z = 1 + g1 + g1 * g2 ** 2
wv = 1 + g1
check("Q41. Cov(Z, W) simulated", np.cov(z, wv)[0, 1], 2, tol=0.03)

# Q42 conditional expectation: density of Y | X=1 proportional to y^2 exp(-2y)
yy = np.linspace(0, 60, 600001)
dens = yy ** 2 * np.exp(-2 * yy)
check("Q42. E[Y|X=1]", np.trapezoid(yy * dens, yy) / np.trapezoid(dens, yy), 1.5, tol=1e-5)

# Q43 binomial conditional mean
for nn, pp, mm in [(1, 0.3, 1), (4, 0.3, 3), (5, 0.6, 4)]:
    ks = np.arange(max(0, mm - nn), min(nn, mm) + 1)
    wts = stats.binom.pmf(ks, nn, pp) * stats.binom.pmf(mm - ks, nn, pp)
    check(f"Q43. E[X|X+Y={mm}], n={nn}", np.sum(ks * wts) / wts.sum(), mm / 2)
check("Q44. Sam", 0.5 * 2 + 0.5 * 5, 3.5)

# Q45-Q52 waiting times
check("Q45. miner", 10, (2 + 3 + 5))
E = (0.5 * 2 + 0.3 * 3) / 0.2
tot = 0.0
for first in (1, 2, 3):
    if first == 3:
        continue
    t_first = 2 if first == 1 else 3
    rest = [d for d in (1, 2, 3) if d != first]
    for second in rest:
        tot += (1 / 3) * 0.5 * (t_first + (0 if second == 3 else (2 if second == 1 else 3)))
check("Q46. prisoner (a), (b)", [E, tot], [9.5, 2.5])
check("Q47. rat", 3.5 * 6, 21)
check("Q48. gardener", (1 + 0.2) / 0.2 ** 2, 30)
check("Q49. HT pattern", 4, 4)
check("Q50. two consecutive even", 6, 6)
check("Q51. both faces", 3, 3)
check("Q52. first head on trial 2", 0.75 * 0.25, 3 / 16)

# simulation checks for the waiting-time answers
def sim_until(stop, trials=20000):
    lens = []
    for _ in range(trials):
        seq = []
        while not stop(seq):
            seq.append(rng.random())
        lens.append(len(seq))
    return np.mean(lens)

check("Q49. simulated HT", sim_until(lambda s: len(s) >= 2 and s[-2] < 0.5 <= s[-1]), 4, tol=0.1)
check("Q50. simulated two even", sim_until(lambda s: len(s) >= 2 and s[-1] < 0.5 and s[-2] < 0.5), 6, tol=0.15)
check("Q48. simulated two flowers", sim_until(lambda s: len(s) >= 2 and s[-1] < 0.2 and s[-2] < 0.2), 30, tol=0.8)
check("Q51. simulated both faces", sim_until(lambda s: any(v < 0.5 for v in s) and any(v >= 0.5 for v in s)), 3, tol=0.08)

print()
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("All Round 13 checks passed.")
