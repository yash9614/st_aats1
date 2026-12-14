"""Chapter 3: power & sample size, and a Thompson-sampling multi-arm bandit.

Run: python code/06_power_sample_size_bandit.py
"""
import numpy as np
from statsmodels.stats.power import NormalIndPower, TTestIndPower
from statsmodels.stats.proportion import proportion_effectsize

# Sample size per arm to detect a lift from 1.10% to 1.21% CTR (10% relative)
es = proportion_effectsize(0.0121, 0.011)
n = NormalIndPower().solve_power(effect_size=es, alpha=0.05, power=0.8, alternative="larger")
print(f"n per arm for 1.10% -> 1.21% CTR: {n:,.0f}")
# Detecting a bigger lift (1.10% -> 1.65%) needs far fewer users
es2 = proportion_effectsize(0.0165, 0.011)
print(f"n per arm for 1.10% -> 1.65% CTR: {NormalIndPower().solve_power(effect_size=es2, alpha=0.05, power=0.8, alternative='larger'):,.0f}")
# Power for a t-test with Cohen's d = 0.5 and 64 per group (~0.80)
print(f"power(d=0.5, n=64) = {TTestIndPower().power(effect_size=0.5, nobs1=64, alpha=0.05):.3f}")

# Simulation check of power for a two-sample t-test
rng = np.random.default_rng(9)
from scipy import stats
hits = sum(stats.ttest_ind(rng.normal(0.5, 1, 64), rng.normal(0, 1, 64)).pvalue < 0.05 for _ in range(2000))
print(f"simulated power = {hits/2000:.3f}")

# Thompson sampling with Beta(1,1) priors over 3 arms
true_rates = np.array([0.04, 0.05, 0.07])
alpha = np.ones(3); beta = np.ones(3)
pulls = np.zeros(3, dtype=int)
for _ in range(20_000):
    arm = int(np.argmax(rng.beta(alpha, beta)))  # sample from each posterior, pick the max
    reward = rng.random() < true_rates[arm]
    alpha[arm] += reward; beta[arm] += 1 - reward; pulls[arm] += 1
print("\nThompson pulls per arm:", pulls.tolist())
print("posterior means:", np.round(alpha / (alpha + beta), 4).tolist())
assert pulls.argmax() == 2, "best arm should receive most traffic"

# Epsilon-greedy for comparison
eps, wins, n_arm = 0.1, np.zeros(3), np.zeros(3)
for _ in range(20_000):
    arm = rng.integers(3) if rng.random() < eps else int(np.argmax(wins / np.maximum(n_arm, 1)))
    wins[arm] += rng.random() < true_rates[arm]; n_arm[arm] += 1
print("epsilon-greedy pulls per arm:", n_arm.astype(int).tolist())
