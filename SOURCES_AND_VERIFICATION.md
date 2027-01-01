# Sources and Verification

Much of this repo is distilled from external notes, lecture PDFs and interview compilations. This guide maps each content area to primary references you can check against, and records a spot-check of high-risk claims in the existing notes. Every URL below was opened on January 1, 2027 and returned the expected page.

## How to verify a claim

1. Find the content area in the table below and open one primary reference.
2. For a **formula**, recompute a small example by hand or with scipy/statsmodels.
3. For an **interpretation** (p-value, confidence interval, "accept the null"), compare with the ASA statement and a textbook definition.
4. For an **experimentation** claim (SRM, CUPED, peeking), compare with the original papers.
5. If a note disagrees with the primary source, trust the primary source and note the correction.

## Content areas and primary references

| Content area | In this repo | Primary references |
|---|---|---|
| Exploratory data analysis, robust summaries | [descriptive_statistics_outliers.md](descriptive_statistics_outliers.md), [descriptive_statistics_extras.md](descriptive_statistics_extras.md), [PSDS Ch 1 notes](docs/pdf_notes/practical_statistics_for_data_scientists/ch01_exploratory_data_analysis.md) | *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck); [book code repository](https://github.com/gedeck/practical-statistics-for-data-scientists); [OpenIntro Statistics](https://openintro.org/book/os/), chapters on summarizing data |
| Probability and Bayes | [probability_theory.md](probability_theory.md), [bayesian_methods.md](bayesian_methods.md), [bayesian_intuition.md](bayesian_intuition.md) | [OpenIntro Statistics](https://openintro.org/book/os/), probability chapter; [Seeing Theory](https://seeing-theory.brown.edu/) (visual explanations) |
| Distributions | [distributions.md](distributions.md), [distributions_practical_examples.md](distributions_practical_examples.md) | [scipy.stats reference](https://docs.scipy.org/doc/scipy/reference/stats.html); [NIST/SEMATECH e-Handbook](https://www.itl.nist.gov/div898/handbook/) |
| Sampling, CLT, bootstrap, confidence intervals | [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md), [inferential_statistics.md](inferential_statistics.md) | [scipy.stats.bootstrap](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html); [OpenIntro Statistics](https://openintro.org/book/os/), inference chapters |
| Hypothesis tests, ANOVA, chi-square, resampling | [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md), [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md), [which_test_or_method.md](which_test_or_method.md) | [ASA statement on p-values](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf); [scipy.stats.permutation_test](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html); [NIST/SEMATECH e-Handbook](https://www.itl.nist.gov/div898/handbook/) |
| A/B testing and production experiments | [ab_testing.md](ab_testing.md), [production_experimentation.md](production_experimentation.md), [experiment_design_edge_cases.md](experiment_design_edge_cases.md) | Deng, Xu, Kohavi & Walker (2013), [Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data (CUPED)](https://exp-platform.com/Documents/2013-02-CUPED-ImprovingSensitivityOfControlledExperiments.pdf); Fabijan et al. (2019), [Diagnosing Sample Ratio Mismatch in Online Controlled Experiments](https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf); Kohavi et al., [Practical Guide to Controlled Experiments on the Web](https://www.exp-platform.com/Documents/GuideControlledExperiments.pdf); Kohavi, Tang & Xu, [Trustworthy Online Controlled Experiments](https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/D97B26382EB0EB2DC2019A7A7B518F59); Johari et al., [Always Valid Inference](https://arxiv.org/abs/1512.04922) (peeking); [Experiment Guide](https://experimentguide.com/) |
| Interference and switchbacks | [ab_testing.md](ab_testing.md#ab-testing-with-network-effects), [experiment_design_edge_cases.md](experiment_design_edge_cases.md#2-two-sided-marketplaces-interference-and-cannibalization) | [Design and Analysis of Switchback Experiments](https://arxiv.org/abs/2009.00148) |
| Regression and diagnostics | [regression_correlation.md](regression_correlation.md), [model_evaluation_metrics.md](model_evaluation_metrics.md) | [statsmodels OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html); [statsmodels diagnostics](https://www.statsmodels.org/stable/diagnostic.html); [VIF](https://www.statsmodels.org/stable/generated/statsmodels.stats.outliers_influence.variance_inflation_factor.html) |
| Causal inference | [causal_inference_practical.md](causal_inference_practical.md) | Huntington-Klein, [The Effect](https://theeffectbook.net/), including [difference-in-differences](https://theeffectbook.net/ch-DifferenceinDifference.html) and [matching](https://theeffectbook.net/ch-Matching.html); Cunningham, [Causal Inference: The Mixtape](https://mixtape.scunning.com/), [DiD chapter](https://mixtape.scunning.com/09-difference_in_differences) |
| Time series | [time_series_basics.md](time_series_basics.md), [time_series_fundamentals.md](time_series_fundamentals.md) | Hyndman & Athanasopoulos, [Forecasting: Principles and Practice, 3rd ed.](https://otexts.com/fpp3/); [statsmodels ExponentialSmoothing](https://www.statsmodels.org/stable/generated/statsmodels.tsa.holtwinters.ExponentialSmoothing.html) |
| Clustering and unsupervised learning | [clustering_anomaly_detection.md](clustering_anomaly_detection.md) | [scikit-learn clustering guide](https://scikit-learn.org/stable/modules/clustering.html); [silhouette score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.silhouette_score.html) |
| Datasets used in the projects | [projects/](projects/README.md) | [seaborn-data](https://github.com/mwaskom/seaborn-data); [scikit-learn toy datasets](https://scikit-learn.org/stable/datasets/toy_dataset.html); [statsmodels datasets](https://www.statsmodels.org/stable/datasets/index.html) |

## Spot-check of existing notes

A sample of high-risk claims was checked: formulas, test choices, p-value and confidence-interval interpretations, and CUPED/SRM details. Numerical claims were recomputed with scipy.

| # | File and claim | Check | Result |
|---|---|---|---|
| 1 | [formulas_cheatsheet.md](formulas_cheatsheet.md): sample variance, SE, z and t intervals, Welch t, pooled two-proportion z, ANOVA F, chi-square, Bonferroni/Holm/BH, VIF, adjusted $R^2$ | Compared with standard definitions | Correct |
| 2 | [formulas_cheatsheet.md](formulas_cheatsheet.md): Pearson $r$ written with $(n-1)s_x s_y$ | Recomputed on a small example | Correct (equals 0.8807, same as scipy), because $s$ is the sample SD |
| 3 | [experiment_design_edge_cases.md](experiment_design_edge_cases.md#4-sample-ratio-mismatch): SRM 10,200 vs 9,800 gives $\chi^2 = 8.0$, p ≈ 0.0047; 1,080 vs 920 gives 12.8, p ≈ 0.00035 | Recomputed | Correct |
| 4 | [interview_qa_distributions_and_applied_round9.md](interview_qa_distributions_and_applied_round9.md): 5,150 vs 4,850 gives $\chi^2 = 9.00$, p = 0.0027 | Recomputed | Correct |
| 5 | [experiment_design_edge_cases.md](experiment_design_edge_cases.md#7-cuped-variance-reduction): $Y_{cuped} = Y - \theta(X - \bar X)$, $\theta = Cov(Y,X)/Var(X)$, variance falls by $\rho^2$ | Compared with the CUPED paper's formulation; [Project 1](projects/01_ab_test_srm_cuped/README.md) reproduces the $1-\rho^2$ ratio | Correct |
| 6 | [INTERVIEW_QA_MASTER_INDEX.md](INTERVIEW_QA_MASTER_INDEX.md#2-p-values), [inferential_statistics.md](inferential_statistics.md): p-value definition | Compared with the ASA statement | Correct |
| 7 | CI interpretation in [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md), [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md#confidence-intervals-z-and-t), [statistics_pitfalls.md](statistics_pitfalls.md) | Compared with the standard frequentist definition | Correct |
| 8 | [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md#an-end-to-end-ab-case): Welch t = 4.97, p = 0.0003; chi-square 2.62 / 1.16 with Yates; Fisher p = 0.282 | Recomputed | Correct |
| 9 | [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md#z-test-or-t-test): t critical values 2.571, 2.042, 1.984 vs z 1.96 | Recomputed | Correct |
| 10 | [which_test_or_method.md](which_test_or_method.md#4-comparing-groups-and-testing-claims-psds-ch-3) and [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md#which-test): test choices | Compared with standard practice | Correct; the Mann–Whitney caveat is stated in [INTERVIEW_GOTCHAS.md](INTERVIEW_GOTCHAS.md) |
| 11 | [inferential_statistics.md](inferential_statistics.md): "A range that is likely to contain the true population parameter" | Loose wording invites the "probability the parameter is inside" misreading | **Fixed:** now states the repeated-sampling interpretation |
| 12 | [inferential_statistics.md](inferential_statistics.md): use the z-test when n > 30 and σ is known "or well-estimated"; t-test when n ≤ 30 or σ unknown | The deciding factor is whether σ is known; when σ is estimated by s, the t-test applies at any n (it approaches z for large n) | **Fixed:** rewritten to match the repo's own [z vs t decision tree](hypothesis_testing_worked_examples.md#z-test-or-t-test) |
| 13 | [ab_testing.md](ab_testing.md#continuous-metrics-time-on-page-revenue-latency): statistic labelled $Z$ but computed with sample SDs $s_A, s_B$ | With sample SDs this is the Welch t statistic | **Fixed:** relabelled as $t$ (Welch), with a note |
| 14 | [krish_naik_stats_extracted_notes.md](krish_naik_stats_extracted_notes.md): "Decide: Accept H₀ or Reject H₀" | Failing to reject is not accepting; the repo says so elsewhere | **Fixed:** correction note added |

Not checked in this pass: every numerical answer in every question bank. Many of those are covered by the check scripts in [code/](code/README.md) (23–33), all of which run without failures.

## Other checks in this pass

- All 33 scripts in `code/` run without errors or warnings on the pinned versions.
- Relative links and anchors: none broken before or after the changes.
- Counts: the README said `code/` has 29 scripts and the materials index said 24; both now say 33.
