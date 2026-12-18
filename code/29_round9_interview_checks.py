"""Round 9 checks: numerical assertions for interview_qa_distributions_and_applied_round9.md.

Deterministic. Run from the repository root:
    python code/29_round9_interview_checks.py
"""
import numpy as np
from scipy import stats

FAILS = []


def check(name, got, want, tol=5e-4, rtol=1e-4):
    ok = np.allclose(np.asarray(got, dtype=float), np.asarray(want, dtype=float), atol=tol, rtol=rtol)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: {np.round(got, 5)} (note: {want})")
    if not ok:
        FAILS.append(name)


# Q17: Log-normal back-transformation bias factor exp(sigma^2 / 2)
sigma = 0.6
factor = np.exp(sigma ** 2 / 2)
check("Q17. exp(sigma^2/2) for sigma=0.6", factor, 1.1972)
check("Q17. Relative underprediction if omitted", 1 - 1 / factor, 0.1647, tol=1e-3)

# Q31: Family-wise error rate for k=5 groups (10 pairwise tests) at alpha=0.05
m = 10
fwer = 1 - (1 - 0.05) ** m
check("Q31. FWER for 10 independent tests", fwer, 0.4013, tol=1e-3)

# Q36: Sample Ratio Mismatch (5150 vs 4850 on 50/50 split)
chi2_srm, p_srm = stats.chisquare([5150, 4850], [5000, 5000])
check("Q36. SRM chi2", chi2_srm, 9.0)
check("Q36. SRM p-value", p_srm, 0.0027)

# Q37: CUPED variance reduction with rho=0.7
rho = 0.7
check("Q37. CUPED variance reduction", rho ** 2, 0.49)

# Q38: Base-rate fallacy (1% prevalence, 99% sens, 95% spec)
post = (0.01 * 0.99) / (0.01 * 0.99 + 0.99 * 0.05)
check("Q38. P(disease | +)", post, 0.1667)

# Q41: Outlier masking in Stats_Practicals.ipynb dataset
dataset = np.array([
    11, 10, 12, 14, 12, 15, 14, 13, 15, 102, 12, 14, 17, 19, 107, 10, 13,
    12, 14, 12, 108, 12, 11, 14, 13, 15, 10, 15, 12, 10, 14, 13, 15, 10
], dtype=float)
z_scores = np.abs((dataset - dataset.mean()) / dataset.std())
z_outliers = sorted(dataset[z_scores > 3].tolist())
q1, q3 = np.percentile(dataset, [25, 75])
iqr = q3 - q1
iqr_outliers = sorted(dataset[(dataset < q1 - 1.5 * iqr) | (dataset > q3 + 1.5 * iqr)].tolist())
assert z_outliers == [102.0, 107.0, 108.0]
assert iqr_outliers == [102.0, 107.0, 108.0]
d_masked = np.append(dataset, 110.0)
z_masked = np.abs((d_masked - d_masked.mean()) / d_masked.std())
check("Q41. Max z-score with 110 added (masking)", z_masked.max(), 2.8849)
assert (z_masked > 3).sum() == 0, "All four outliers should be masked below z=3"
q1m, q3m = np.percentile(d_masked, [25, 75])
iqrm = q3m - q1m
iqr_masked = sorted(d_masked[(d_masked < q1m - 1.5 * iqrm) | (d_masked > q3m + 1.5 * iqrm)].tolist())
assert iqr_masked == [102.0, 107.0, 108.0, 110.0]
print(f"OK   Q41. Masking check: z>3 flags 0/4 once 110 is added, IQR flags all 4: {iqr_masked}")

# Q42: 3-Region Sales Coefficient of Variation (Complete Statistics Q&A PDF)
regions = {
    "North": ([12, 15, 14, 13, 17, 19, 20], 15.71, 3.04, 19.34),
    "South": ([22, 21, 20, 23, 25, 26, 28], 23.57, 2.88, 12.21),
    "West":  ([32, 30, 31, 29, 30, 33, 35], 31.43, 2.07, 6.59),
}
for name, (vals, mean_w, sd_w, cv_w) in regions.items():
    arr = np.array(vals, float)
    check(f"Q42. {name} mean", arr.mean(), mean_w, tol=1e-2)
    check(f"Q42. {name} sample SD", arr.std(ddof=1), sd_w, tol=1e-2)
    check(f"Q42. {name} CV (%)", arr.std(ddof=1) / arr.mean() * 100, cv_w, tol=5e-2)

print()
if FAILS:
    raise SystemExit(f"{len(FAILS)} checks failed: {FAILS}")
print("All Round 9 interview numerical checks passed.")
