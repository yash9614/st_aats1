"""Project 4: difference-in-differences analysis of a store rollout.

Question: did a new store layout, rolled out to some stores in July, change
weekly revenue per store?

Data: SIMULATED panel with a fixed seed (no download). 60 stores observed for
52 weeks. 30 stores adopt the new layout from week 27. Stores are not
randomly assigned: larger, faster-growing stores were more likely to adopt,
which is why a simple treated-vs-untreated comparison is misleading.
Columns: store, week, treated (store ever adopts), post (week >= 27),
revenue (weekly revenue, thousands), store_size (floor area, sq m).

Run from the repo root:  python projects/04_causal_diff_in_diff/analysis.py
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

SEED = 7
N_STORES = 60
N_WEEKS = 52
ROLLOUT = 27
TRUE_EFFECT = 4.0  # thousands per store-week, known because the data are simulated


def simulate(seed=SEED):
    rng = np.random.default_rng(seed)
    size = rng.normal(1000, 200, N_STORES)
    growth = 0.10 + 0.0004 * (size - 1000) + rng.normal(0, 0.05, N_STORES)  # per week
    # Adoption probability rises with size and growth (selection on trend).
    score = 0.004 * (size - 1000) + 6.0 * (growth - 0.10) + rng.normal(0, 0.6, N_STORES)
    treated = np.zeros(N_STORES, int)
    treated[np.argsort(score)[-N_STORES // 2:]] = 1
    store_fe = 40 + 0.05 * (size - 1000) + rng.normal(0, 5, N_STORES)
    rows = []
    for s in range(N_STORES):
        shock = 0.0
        for w in range(1, N_WEEKS + 1):
            season = 3.0 * np.sin(2 * np.pi * w / 52)
            shock = 0.5 * shock + rng.normal(0, 3.0)  # serially correlated noise
            post = int(w >= ROLLOUT)
            rev = store_fe[s] + growth[s] * w + season + shock + TRUE_EFFECT * treated[s] * post
            rows.append((s, w, treated[s], post, rev, size[s]))
    return pd.DataFrame(rows, columns=["store", "week", "treated", "post", "revenue", "store_size"])


def cluster_fit(formula, df):
    return smf.ols(formula, data=df).fit(cov_type="cluster", cov_kwds={"groups": df["store"]})


def coef_row(fit, name):
    ci = fit.conf_int().loc[name]
    return fit.params[name], fit.bse[name], ci.iloc[0], ci.iloc[1], fit.pvalues[name]


def main():
    df = simulate()
    df["did"] = df["treated"] * df["post"]
    print("=== Project 4: difference-in-differences (SIMULATED panel, seed", SEED, ") ===")
    print(f"rows = {len(df)}, stores = {df.store.nunique()}, weeks = {df.week.nunique()}")
    print(f"treated stores = {df.groupby('store').treated.first().sum()}")

    # 1. EDA
    print("\n--- EDA: mean weekly revenue by group and period ---")
    tab = df.pivot_table(index="treated", columns="post", values="revenue", aggfunc="mean")
    tab.index = ["comparison", "treated"]
    tab.columns = ["pre (weeks 1-26)", "post (weeks 27-52)"]
    print(tab.round(3).to_string())
    sizes = df.groupby("store")[["treated", "store_size"]].first().groupby("treated").store_size.mean()
    print(f"mean store size: comparison = {sizes[0]:.1f}, treated = {sizes[1]:.1f}")

    # pre-period trends by group
    pre = df[df.post == 0]
    slopes = {}
    for g in (0, 1):
        sub = pre[pre.treated == g].groupby("week").revenue.mean()
        slopes[g] = stats.linregress(sub.index, sub.values)
    print(f"pre-period weekly trend: comparison = {slopes[0].slope:.4f}, treated = {slopes[1].slope:.4f}")

    # 2. Naive comparisons
    print("\n--- Naive comparisons ---")
    post = df[df.post == 1]
    a = post.loc[post.treated == 1, "revenue"]
    b = post.loc[post.treated == 0, "revenue"]
    tt = stats.ttest_ind(a, b, equal_var=False)
    ci = tt.confidence_interval()
    print(f"post-period treated - comparison = {a.mean() - b.mean():.3f}, "
          f"95% CI [{ci.low:.3f}, {ci.high:.3f}] (store-weeks treated as independent)")
    tp = df[(df.treated == 1)]
    before = tp.loc[tp.post == 0, "revenue"].mean()
    after = tp.loc[tp.post == 1, "revenue"].mean()
    print(f"treated stores, post - pre = {after - before:.3f}")

    # 3. DiD via regression with store and week fixed effects, clustered by store
    print("\n--- DiD regression: revenue ~ treated:post + store FE + week FE, SEs clustered by store ---")
    fit = cluster_fit("revenue ~ did + C(store) + C(week)", df)
    est, se, lo, hi, p = coef_row(fit, "did")
    print(f"DiD estimate = {est:.3f}, cluster SE = {se:.3f}, 95% CI [{lo:.3f}, {hi:.3f}], p = {p:.3g}")
    naive_se = smf.ols("revenue ~ did + C(store) + C(week)", data=df).fit()
    print(f"same estimate with non-robust SE = {naive_se.bse['did']:.3f} "
          f"(too small: ignores within-store correlation)")
    base = tab.loc["comparison", "pre (weeks 1-26)"]
    print(f"estimate relative to comparison stores' pre-period mean ({base:.2f}): {100 * est / base:.2f}%")

    # 4. Manual 2x2 DiD for comparison
    manual = (tab.loc["treated", "post (weeks 27-52)"] - tab.loc["treated", "pre (weeks 1-26)"]) - \
             (tab.loc["comparison", "post (weeks 27-52)"] - tab.loc["comparison", "pre (weeks 1-26)"])
    print(f"manual 2x2 DiD = {manual:.3f}")

    # 5. Parallel-trends check: event study with leads and lags
    print("\n--- Event study (reference week 26), coefficients on treated x week ---")
    ev = df.copy()
    weeks = [w for w in range(1, N_WEEKS + 1) if w != ROLLOUT - 1]
    terms = []
    for w in weeks:
        col = f"ev_{w}"
        ev[col] = ((ev.week == w) & (ev.treated == 1)).astype(int)
        terms.append(col)
    ev_fit = cluster_fit("revenue ~ " + " + ".join(terms) + " + C(store) + C(week)", ev)
    lead_terms = [f"ev_{w}" for w in weeks if w < ROLLOUT - 1]
    rows = []
    for w in weeks:
        e, s, l, h, pv = coef_row(ev_fit, f"ev_{w}")
        rows.append({"week": w, "coef": e, "se": s, "ci_low": l, "ci_high": h, "p": pv})
    evtab = pd.DataFrame(rows).set_index("week")
    print(evtab.round(3).to_string())
    ft = ev_fit.f_test(" = 0, ".join(lead_terms) + " = 0")
    print(f"joint test of pre-period leads (weeks 1-25) = 0: F = {float(ft.fvalue):.3f}, p = {float(ft.pvalue):.4f}")
    lag_mean = evtab.loc[evtab.index >= ROLLOUT, "coef"].mean()
    lead_mean = evtab.loc[evtab.index < ROLLOUT - 1, "coef"].mean()
    print(f"mean lead coefficient (pre) = {lead_mean:.3f}; mean lag coefficient (post) = {lag_mean:.3f}")

    # linear-trend version: allow group-specific linear trends
    df["t_treated"] = df["week"] * df["treated"]
    tr = cluster_fit("revenue ~ did + t_treated + C(store) + C(week)", df)
    e, s, l, h, pv = coef_row(tr, "did")
    et = coef_row(tr, "t_treated")
    print(f"\nDiD with group-specific linear trends: estimate = {e:.3f}, 95% CI [{l:.3f}, {h:.3f}], p = {pv:.3g}; "
          f"trend difference per week = {et[0]:.4f} (p = {et[4]:.3f})")

    # 6. Placebo: pretend the rollout happened at week 14, using pre-period data only
    print("\n--- Placebo test: fake rollout at week 14, pre-period data only ---")
    pl = df[df.post == 0].copy()
    pl["placebo"] = ((pl.week >= 14) & (pl.treated == 1)).astype(int)
    pf = cluster_fit("revenue ~ placebo + C(store) + C(week)", pl)
    e, s, l, h, pv = coef_row(pf, "placebo")
    print(f"placebo estimate = {e:.3f}, 95% CI [{l:.3f}, {h:.3f}], p = {pv:.3g}")

    print(f"\nTrue simulated effect = {TRUE_EFFECT:.1f}")


if __name__ == "__main__":
    main()
