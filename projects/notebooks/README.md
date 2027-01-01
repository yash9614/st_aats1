# Case notebooks

Two executed notebooks that walk through a full analysis as a narrative, from raw data to a stakeholder readout. Both use **simulated data with a fixed seed**, labelled as simulated in the notebook. Their outputs were produced by executing them, so they render on GitHub.

| Notebook | Case | Seed | Companion project |
|---|---|---|---|
| [ab_test_full_case.ipynb](ab_test_full_case.ipynb) | Full A/B analysis: cleaning, SRM, primary and guardrail metrics, CUPED, segment caution, readout | 20270102 | [Project 1: A/B test readout with SRM and CUPED](../01_ab_test_srm_cuped/README.md) |
| [observational_causal_case.ipynb](observational_causal_case.ipynb) | Observational causal sketch: naive comparison, regression adjustment, propensity weighting and matching, balance checks | 20270103 | [Project 4: difference-in-differences](../04_causal_diff_in_diff/README.md) |

To re-run:

```bash
jupyter nbconvert --execute --to notebook --inplace projects/notebooks/ab_test_full_case.ipynb
jupyter nbconvert --execute --to notebook --inplace projects/notebooks/observational_causal_case.ipynb
```

Dependencies are the same as for the scripts (see [requirements.txt](../../requirements.txt)), plus Jupyter with `nbconvert` and `ipykernel`.
