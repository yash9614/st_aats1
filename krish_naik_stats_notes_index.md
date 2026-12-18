# Krish Naik / Codebasics-Style Stats Notes Index

Structured index of statistics materials extracted from the `Nrish_Karik_SataDience/Stats` folder.

These are primarily PDF lecture notes covering core statistics topics for data science and machine learning interviews.

---

## Descriptive Statistics

| Topic | Source File | Key Concepts |
|-------|-------------|--------------|
| Measures of Central Tendency | `1-Measure+Of+Central+Tendency.pdf` | Mean, Median, Mode |
| Measures of Dispersion | `2-Measure+Of+Dispersion.pdf` | Variance, Standard Deviation, Range |
| Percentiles and Quartiles | `5-Percentiles+And+Quartiles.pdf` | Percentiles, Quartiles, IQR |
| 5-Number Summary | `6-5+number+summary.pdf` | Min, Q1, Median, Q3, Max |
| Histogram and Skewness | `7-Histogram+And+skewness.pdf` | Right-skew, Left-skew, Symmetric |
| Correlation | `8-Correlation+And+Coefficient.pdf` | Pearson correlation, Covariance |

---

## Probability Distributions

| Distribution | Source File | Notes |
|--------------|-------------|-------|
| Bernoulli | `3-Bernoulli+Distribution.pdf` | Single trial success/failure |
| Binomial | `4-Binomial+Distribution.pdf` | Multiple independent trials |
| Poisson | `5-Poisson+Distribution.pdf` | Count of rare events |
| Uniform | `8-Uniform+Distribution.pdf` | Equal probability over range |
| Normal (Gaussian) | `6-Normal+Guassian+Distribution.pdf` | Bell curve, Empirical Rule |
| Standard Normal & Z-score | `7-Standard+Normal+Distribution+And+Z+score.pdf` | z = (x - μ)/σ |
| Log-Normal | `9-Log+Normal+Distribution.pdf` | Log of variable is normal |
| Power Law | `10-Power+Law+Distribution.pdf` | Heavy tails |
| Pareto | `11-Pareto+Distribution.pdf` | 80/20 rule, heavy tails |
| PDF, PMF, CDF | `2-finalpdf,pmf,cdf.pdf` | Probability functions |

---

## Inferential Statistics & Hypothesis Testing

| Topic | Source File | Key Points |
|-------|-------------|------------|
| Hypothesis Testing Mechanism | `1.0-Hypothesis+Testing+And+Mechanism.pdf` | H₀ vs H₁, steps |
| P-value | `2.0-P+value.pdf` | Probability under H₀ |
| Z-test | `3-Z+test.pdf` | Large samples, known σ |
| Student's t-distribution | `4.0-sstudent+t+distribution.pdf` | Small samples, unknown σ |
| Z-test vs T-test | `6.0-ztestvsttest.pdf` | When to use each |
| Type I and Type II Errors | `7.0-type1+and+type+2+error.pdf` | α, β, Power |
| Central Limit Theorem | `12-Central+Limit+Theorem.pdf` | Sampling distribution of mean |
| Estimates | `13-Estimates.pdf` | Point and interval estimates |
| Bayes Theorem | `8.0-Bayes+theorem.pdf` | Updating probabilities |

---

## Probability Rules

| Rule | Source File |
|------|-------------|
| Addition Rule | `13-Probability+Addition+rule.pdf` |
| Multiplication Rule | `14-+Probability+Multiplication+Rule.pdf` |
| Product Rule | `9-Product+Rule.pdf` |

---

## Other Useful Topics

- **Multiple Linear Regression** — `6-Multiple+Linear+Regression.pdf`
- **Performance Metrics** — `7-Performance+Metrics.pdf`
- **Overfitting and Underfitting** — `8-Overfitting+And+Underfitting.pdf`
- **PCA** — `PCA.pdf`

---

## Recommended Study Order

1. Descriptive Statistics (Central Tendency → Dispersion → Percentiles → Skewness)
2. Probability Distributions (Bernoulli → Binomial → Poisson → Normal → Standard Normal)
3. Probability Rules (Addition, Multiplication, Bayes)
4. Inferential Statistics (CLT → Estimates → Hypothesis Testing → Z-test / T-test → Errors)
5. Applied topics (Correlation, Regression, Performance Metrics)

---

## Integration with Existing Materials

These notes complement the existing files in this repository:
- `descriptive_statistics_outliers.md`
- `inferential_statistics.md`
- `probability_theory.md`
- `codebasics_*` exercise solutions
- Interview questions and answers

Use the PDF filenames above as a reference when reviewing the original notes in the source repository.

**Source:** [yash9614/Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats)

---

## Where this material is expanded in this repo (round 2)

| Krish Naik topic / file | Expanded in |
|-------------------------|-------------|
| Central tendency, dispersion, percentiles, 5-number summary, skewness, covariance | [descriptive_statistics_extras.md](descriptive_statistics_extras.md), [code/11](code/11_descriptive_five_number_skew.py) |
| Random variables, PDF/PMF/CDF, Bernoulli, binomial, Poisson, uniform, log-normal, power law, Pareto | [distributions.md](distributions.md) (round 2 section), [code/13](code/13_distributions_transformations.py) |
| Hypothesis testing, p-value, z-test, t-distribution, z vs t, Type I/II errors, estimates | [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md), [code/12](code/12_z_t_tests_worked_examples.py) |
| Bayes theorem (and ML naive Bayes variants) | [bayesian_methods.md](bayesian_methods.md) |
| Performance metrics, overfitting and underfitting (and ML MSE/MAE, cross-validation, ridge/lasso) | [model_evaluation_metrics.md](model_evaluation_metrics.md), [code/14](code/14_model_evaluation_cv_regularization.py) |
| PCA, linear algebra, derivatives, chain rule | [math_foundations.md](math_foundations.md), [code/16](code/16_ols_gradient_descent_pca_math.py) |
| (ML) K-means, hierarchical, DBSCAN, silhouette, Isolation Forest | [clustering_anomaly_detection.md](clustering_anomaly_detection.md), [code/15](code/15_clustering_anomaly_detection.py) |

Full learning path: [ROADMAP.md](ROADMAP.md)

---

## Round 3: "Complete Statistics" folder (krishnaik06/The-Grand-Complete-Data-Science-Materials)

Source: [Complete Statistics](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics). The scanned notes were OCR'd locally for study; no PDFs or OCR text are committed.

| Source file | What it covers | Where it lives in this repo |
|---|---|---|
| `Final Stats Intrerview Q&A.pdf` | Interview Q&A (CLT, errors, R², missing data, kurtosis, Simpson's paradox, CV vs bootstrap) and worked use cases (regional sales, recovery times, page loads, z/t/ANOVA/chi-square/regression, an A/B case) | [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md) (numbers recomputed, errors listed), [interview_qa_complete_statistics.md](interview_qa_complete_statistics.md), [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md) |
| `stats1.pdf` | Types of statistics, population vs sample, sampling techniques, variable types, measurement scales, histograms, mean vs median with an outlier | [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md), [casebook D4](stats_casebook_worked_problems.md#descriptive-cases) |
| `stats2.pdf`, `stat3.pdf` | Variance, percentiles, five-number summary, covariance, Pearson and Spearman correlation, normal distribution and z-scores | [descriptive_statistics_extras.md](descriptive_statistics_extras.md) (already covered), [data_types_sampling_missing_data.md `7](data_types_sampling_missing_data.md#7-spearman-rank-correlation-stats3-notes), [casebook D5](stats_casebook_worked_problems.md#descriptive-cases) |
| `stats4.pdf`, `stats5.pdf` | Hypothesis-testing recipe, z and t CIs, one/two-tailed tests, z-tests, proportion test, chi-square GOF, ANOVA types and the ANOVA table | [casebook](stats_casebook_worked_problems.md), [code/17](code/17_casebook_inferential_tests.py) |
| `Stats_Practicals.ipynb` | z-score and IQR outlier detection with a boxplot | [casebook: outlier masking](stats_casebook_worked_problems.md#outlier-detection-z-score-masking-vs-iqr-vs-robust-z), [code/18](code/18_descriptive_casebook_outliers.py) |
| `T-test-an-Correlation-using-python-master.zip` (`Hypothesis_Testing.ipynb`) | Chi-square on tips (by hand vs scipy), one-sample, two-sample and paired t-tests, correlation, iris ANOVA | [casebook C2](stats_casebook_worked_problems.md#chi-square-goodness-of-fit-and-independence), [code/17](code/17_casebook_inferential_tests.py) |

## Round 7 review of the Stats folder

Round 7 re-read every file in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats): 53 scanned PDFs and one PNG, with no notebooks. Two PDFs are exact copies of other files in the folder (`6.0-ztestvsttest (1).pdf` and `8to9-Matrix+Final (1).pdf`). The statistics topics were already covered by the round 2 pages above, so round 7 adds worked numbers where the notes had only sketches or formulas. All added content is rewritten in my own words; no source files or extracted text were committed.

| Stats folder material | Round 7 result |
|---|---|
| Linear algebra: scalars, vectors, length, unit vectors, projection, matrices, transformations, inverse, eigenvalues (`2-Scalar and Vectors`, `3-Vectors`, `15-Vector LEngth and Unit Vectors`, `15.1-Projection of vector on a line`, `8to9-Matrix Final`, `10-14 final trnasformation`, `16-18 Inverse function`, `19-eigen Vector And Eigen Value`) | Extended [math_foundations.md](math_foundations.md#worked-examples-from-the-stats-notes-round-7) with nine worked subsections |
| Calculus: derivatives, power/product/chain rules (`1-4 final derivatives`, `5-8-Power law`, `9-Product Rule`, `10-12 Chain rule`) | Derivative rules and tangent line worked in [math_foundations.md](math_foundations.md#derivatives-worked) |
| Simple linear regression cost and gradient descent (`5-Final Conclusion`) | Step-by-step gradient descent table in [math_foundations.md](math_foundations.md#gradient-descent-step-by-step) |
| Addition and multiplication rules (`13-Probability Addition rule`, `14- Probability Multiplication Rule`) | Card examples completed in [probability_theory.md](probability_theory.md#worked-card-examples-for-the-addition-and-multiplication-rules-round-7) |
| Binomial and Poisson (`4-Binomial Distribution`, `5-Poisson Distribution`) | Worked probabilities in [distributions.md](distributions.md#worked-poisson-and-binomial-examples-round-7) |
| Regression performance metrics (`7-Performance Metrics`) | Adjusted R² by hand in [model_evaluation_metrics.md](model_evaluation_metrics.md) |
| Sample variance (`3-Sample Varianhce.png`) | Already covered, including the $n-1$ divisor, in [descriptive_statistics_extras.md](descriptive_statistics_extras.md) |
| Overview, descriptive statistics, other distributions, CLT, estimates, hypothesis tests, multiple regression, overfitting, PCA | Already covered (round 2 mapping above) |
| Deep learning notes (`1-4 Deep learnng`, `5-8 Deep LEarning`) | Not added here: neural networks belong to the deep learning repo, not the statistics notes |

All round 7 numbers are checked by [code/25_stats_math_worked_examples.py](code/25_stats_math_worked_examples.py).

## Round 8 review of the Stats folder

Round 8 went through the same [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) folder again, one PDF at a time, re-reading the scanned pages as images, and asked what each matching note still lacked: worked numbers, intuition, when-to-use and common-mistake lists, comparison tables, decision flows and interview Q&A. All added content is rewritten in my own words; no source files or extracted text were committed, and no existing content was removed.

| Stats folder material | Round 8 result |
|---|---|
| `3-Bernoulli`, `6-Normal Guassian`, `7-Standard Normal Distribution And Z score`, `8-Uniform`, `9-Log Normal`, `10-Power Law`, `11-Pareto` | [distributions.md](distributions.md#round-8-fuller-treatment-of-each-distribution-nrish_karik_satadiencestats): worked Bernoulli, z-score table (correcting the note's divisor), uniform example completed, log-normal and Pareto formulas and numbers, QQ-plot reading, comparison table, decision flow, Q&A |
| `12-Central Limit Theorem`, `13-Estimates` | [sampling_bootstrap_clt.md](sampling_bootstrap_clt.md#round-8-clt-simulation-and-a-confidence-interval-walk-through): CLT simulation table, point vs interval estimates, CI walk-through, decision flow, Q&A |
| `2.0-P value`, `4.0-sstudent t distribution`, `6.0-ztestvsttest`, `7.0-type1 and type 2 error` | [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md#round-8-p-value-with-a-coin-type-ii-error-numbers-and-a-test-decision-table): coin p-value numbers, Type II error table, degrees of freedom intuition, z/t/chi-square/ANOVA decision table and flow |
| `8.0-Bayes theorem` | [probability_theory.md](probability_theory.md#round-8-conditional-probability-and-bayes-worked-problems): bag example completed, machine and medical-test problems, Bayes decision flow, Q&A |
| `2-Measure Of Dispersion`, `8-Correlation And Coefficient` | [descriptive_statistics_extras.md](descriptive_statistics_extras.md#round-8-range-spearman-rank-correlation-worked-and-common-mistakes): range fragility, Spearman table computed, mistakes, Q&A |
| `PCA` | [math_foundations.md](math_foundations.md#round-8-pca-computed-by-hand-on-a-tiny-dataset): PCA by hand on five points, standardized version, decision flow, Q&A |
| `6-Multiple Linear Regression` | [regression_correlation.md](regression_correlation.md#round-8-multiple-linear-regression-worked): fitted house example and coefficient interpretation |
| `8-Overfitting And Underfitting` | [model_evaluation_metrics.md](model_evaluation_metrics.md#round-8-train-validation-and-test-split-and-diagnosing-fit-from-train-vs-test-scores): split diagram, train vs test diagnosis table, Q&A |
| Overview (`1-6-Stats`, `0-What We Will Learn`, `main aim`), central tendency, percentiles, five-number summary, histograms, PMF/PDF/CDF, random variables, binomial, Poisson, hypothesis testing mechanism, z-test, performance metrics, probability rules, linear algebra and calculus | Already covered by earlier rounds, including the round 7 worked examples; no new gaps found |
| Deep learning notes (`1-4 Deep learnng`, `5-8 Deep LEarning`) | Not added: neural networks belong to the deep learning repo |
| Duplicate PDFs (`6.0-ztestvsttest (1)`, `8to9-Matrix+Final (1)`) | Skipped as copies |

Round 8 numbers are checked by [code/26](code/26_round8_distributions_inference.py) and [code/27](code/27_round8_bayes_tests_pca.py).
