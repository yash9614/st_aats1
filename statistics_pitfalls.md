# Common Statistical Pitfalls and Misinterpretations

> **Round 4 addition.** Mistakes that *Practical Statistics for Data Scientists*, 2nd ed. warns about, directly or through its examples, plus mistakes that follow from its logic. Each has a **symptom** (how you notice), a **cause** and a **fix**, with a link to the relevant note or runnable example. Interviewers often probe exactly these points.

## Contents

- [Data and exploration](#data-and-exploration)
- [Sampling and bias](#sampling-and-bias)
- [Estimation and distributions](#estimation-and-distributions)
- [Hypothesis tests and experiments](#hypothesis-tests-and-experiments)
- [Regression](#regression)
- [Classification and machine learning](#classification-and-machine-learning)
- [Unsupervised learning](#unsupervised-learning)

## Data and exploration

| # | Pitfall | Symptom | Cause | Fix | See |
|---|---|---|---|---|---|
| 1 | Treating coded categories as numbers | "Average zip code = 45,213" | Numeric codes for nominal categories | Use category dtype, counts, dummies | [data types](data_types_sampling_missing_data.md) |
| 2 | Reporting only the mean for skewed data | Mean far from typical value | Outliers or skew pull the mean | Add median, trimmed mean; plot | [worked ex. 1](worked_examples_book_round4.md#1-location-estimates) |
| 3 | Using SD to describe spread with outliers | SD much larger than the visible spread | Squared deviations amplify extremes | MAD, IQR | [worked ex. 2](worked_examples_book_round4.md#2-variability) |
| 4 | Judging shape from one histogram | "Looks normal" / "looks bimodal" depends on bins | Bin width chosen arbitrarily | Try several bin widths; density plot | [worked ex. 3](worked_examples_book_round4.md#3-frequency-tables) |
| 5 | Concluding "no relationship" from $r\approx0$ | Missed curved patterns | $r$ measures linear association only | Scatterplot; consider nonlinear models | [worked ex. 4](worked_examples_book_round4.md#4-correlation-caveats) |
| 6 | Trusting $r$ with outliers | $r$ collapses from 0.99 to 0.03 | One extreme point has high leverage on $r$ | Plot; Spearman; investigate the point | [worked ex. 4](worked_examples_book_round4.md#4-correlation-caveats) |
| 7 | Reading correlation as causation | Policy based on association | Confounders, reverse causation | Experiments, controls, domain knowledge | [confounding](worked_examples_book_round4.md#22-confounding) |
| 8 | Scatterplot of millions of points | Solid blob | Overplotting | Hexbin, contour plot, alpha blending | [book sections §1](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#1-exploratory-graphics) |
| 9 | Pooling groups in a plot | Trend disappears or reverses | Simpson's paradox / confounder | Facet (condition) by group | [Simpson](stats_casebook_worked_problems.md#simpsons-paradox) |

## Sampling and bias

| # | Pitfall | Symptom | Cause | Fix | See |
|---|---|---|---|---|---|
| 10 | Believing big data removes bias | Precise but wrong estimate | Non-random selection, non-response | Check how data was collected; weight or re-sample | [worked ex. 11](worked_examples_book_round4.md#11-non-response-bias) |
| 11 | Convenience samples | Online poll ≠ population | Self-selection | Probability sampling, stratification | [sampling](data_types_sampling_missing_data.md#4-sampling-techniques) |
| 12 | Data snooping | "Interesting" pattern found after exploring | Many implicit comparisons | Holdout data, pre-registration, target shuffling | [deep dives §1](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md#1-vast-search-effect-and-target-shuffling) |
| 13 | Crediting an intervention for regression to the mean | Worst cases "improve" after treatment | Extremes are partly luck | Randomized control group | [deep dives §2](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md#2-regression-to-the-mean) |
| 14 | Confusing SD and SE | "The mean varies by 10" when 10 is the SD | SD describes individuals, SE describes the statistic | $SE=s/\sqrt n$ | [sampling guide](sampling_bootstrap_clt.md) |
| 15 | Expecting the bootstrap to fix a small or biased sample | Bootstrap CI looks fine, estimate is off | Bootstrap only measures sampling variability of the observed data | Collect better or more data | [ch02](docs/pdf_notes/practical_statistics_for_data_scientists/ch02_data_and_sampling_distributions.md) |
| 16 | Treating the CLT as "data becomes normal" | Normal-based intervals on skewed raw data | CLT is about sample means/sums | Check $n$; use bootstrap for skewed statistics | [worked ex. 12](worked_examples_book_round4.md#12-clt-in-action) |

## Estimation and distributions

| # | Pitfall | Symptom | Cause | Fix | See |
|---|---|---|---|---|---|
| 17 | Misreading a 95% CI | "95% probability the parameter is in this interval" | Frequentist intervals are random, parameter fixed | "95% of such intervals cover the parameter" | [casebook CIs](stats_casebook_worked_problems.md#confidence-intervals-z-and-t) |
| 18 | Using CI for a mean as a range for individuals | Surprised that most points lie outside | CI shrinks with $n$; data spread does not | Prediction interval for individuals | [worked ex. 20](worked_examples_book_round4.md#20-regression-by-hand) |
| 19 | Assuming normality for tails | Rare events happen "impossibly" often | Heavy tails | t, log-normal, Pareto; empirical quantiles | [worked ex. 10](worked_examples_book_round4.md#10-long-tails) |
| 20 | Using exponential/Poisson when the rate changes | Poor fit for ageing equipment | Constant-rate assumption | Weibull | [worked ex. 9](worked_examples_book_round4.md#9-distributions) |
| 21 | Normal approximation to binomial with tiny $np$ | Bad tail probabilities | Approximation needs $np$, $n(1-p)$ ≳ 10 | Exact binomial | [distributions](distributions.md) |

## Hypothesis tests and experiments

| # | Pitfall | Symptom | Cause | Fix | See |
|---|---|---|---|---|---|
| 22 | "p = 0.03 means 3% chance $H_0$ is true" | Wrong probability statements | p is computed *assuming* $H_0$ | Define p as P(data this extreme or more given $H_0$) | [PSDS Q&A](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md) |
| 23 | Equating significance with importance | Tiny effect "highly significant" with huge $n$ | p depends on effect size and $n$ | Report effect size and CI | [worked ex. 13](worked_examples_book_round4.md#13-ab-test-on-proportions) |
| 24 | Treating non-significance as "no effect" | Underpowered study concludes nothing | Low power | Power analysis; CI for the effect | [worked ex. 14](worked_examples_book_round4.md#14-sample-size-and-power) |
| 25 | One-tailed p for a two-tailed question | p half the right size | Tail not doubled | Decide tails before seeing data; double | [casebook corrections](stats_casebook_worked_problems.md#corrections-to-the-source) |
| 26 | Switching to one-tailed after seeing results | "Significant" only one-sided | HARKing / researcher degrees of freedom | Pre-specify; adjust | [hypothesis tests](hypothesis_testing_worked_examples.md) |
| 27 | Many tests, no correction | One of 20 metrics significant | Alpha inflation | Bonferroni, Holm, FDR; holdout | [worked ex. 16](worked_examples_book_round4.md#16-multiple-testing-corrections) |
| 28 | Peeking and stopping when significant | Inflated false positives | Repeated testing over time | Fixed horizon, sequential designs, alpha spending | [A/B guide](ab_testing.md) |
| 29 | No control group | Before/after change attributed to treatment | Seasonality, trends | Randomized control | [ch03](docs/pdf_notes/practical_statistics_for_data_scientists/ch03_experiments_and_significance_testing.md) |
| 30 | Many pairwise t-tests instead of ANOVA | Inflated false positives | Multiple comparisons | ANOVA omnibus, then Tukey | [worked ex. 17](worked_examples_book_round4.md#17-anova) |
| 31 | Chi-square with tiny expected counts | Unreliable p | Approximation fails below ~5 | Fisher exact or resampling | [worked ex. 18](worked_examples_book_round4.md#18-chi-square-three-ways) |
| 32 | Ignoring scipy's default Yates correction | Hand and software chi-square differ | Continuity correction on 2×2 | \`correction=False\` to match formula | [casebook](stats_casebook_worked_problems.md#chi-square-goodness-of-fit-and-independence) |
| 33 | Running a t-test on paired data as independent | Lost power | Ignoring pairing | Paired t or paired permutation | [hypothesis tests](hypothesis_testing_worked_examples.md) |

## Regression

| # | Pitfall | Symptom | Cause | Fix | See |
|---|---|---|---|---|---|
| 34 | Extrapolation | Absurd predictions outside range | Linear trend assumed beyond data | Restrict range; domain model | [worked ex. 20](worked_examples_book_round4.md#20-regression-by-hand) |
| 35 | Interpreting a coefficient's sign alone | "More bedrooms lower the price" | Correlated predictors | Interpret conditional on other variables; check VIF | [worked ex. 21](worked_examples_book_round4.md#21-correlated-predictors) |
| 36 | Omitting a confounder | Inflated or reversed coefficient | Omitted-variable bias | Include or control for it; experiment | [worked ex. 22](worked_examples_book_round4.md#22-confounding) |
| 37 | All $P$ dummies plus intercept | Singular matrix / arbitrary coefficients | Dummy-variable trap | $P-1$ dummies | [ch04](docs/pdf_notes/practical_statistics_for_data_scientists/ch04_regression_and_prediction.md) |
| 38 | One dummy per zip code | Overfit, sparse levels | High-cardinality factor | Group levels by residual or prefix; target encoding in CV | [book sections §5](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#5-factors-with-many-levels-and-ordered-factors) |
| 39 | Trusting p-values after stepwise selection | Too many "significant" variables | Selection on the same data | Cross-validate; penalized methods | [book sections §3](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#3-model-selection-and-stepwise-regression) |
| 40 | Comparing models with $R^2$ only | Bigger model always "better" | $R^2$ never decreases | Adjusted $R^2$, AIC, CV RMSE | [regression guide](regression_correlation.md) |
| 41 | Classical SEs with heteroskedasticity | Intervals too narrow or wide | Non-constant error variance | Robust (HC) SEs, WLS, transform | [worked ex. 24](worked_examples_book_round4.md#24-heteroskedasticity) |
| 42 | Judging a predictive model by coefficient p-values | Useful predictors dropped | Prediction vs explanation confusion | Use out-of-sample error for prediction | [book sections §2](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#2-prediction-versus-explanation) |
| 43 | High-degree polynomial | Wild swings at edges | Global polynomial instability | Splines, GAM | [ch04](docs/pdf_notes/practical_statistics_for_data_scientists/ch04_regression_and_prediction.md) |

## Classification and machine learning

| # | Pitfall | Symptom | Cause | Fix | See |
|---|---|---|---|---|---|
| 44 | Accuracy on rare classes | 96% accuracy, little value | Majority class dominates | Recall, precision, PR-AUC, lift, cost | [worked ex. 25](worked_examples_book_round4.md#25-confusion-matrix-metrics) |
| 45 | Default 0.5 cutoff | Few positives flagged | Cutoff ignores costs and base rate | Cost-based cutoff; lift chart | [worked ex. 29](worked_examples_book_round4.md#29-imbalance-and-cutoffs) |
| 46 | Treating naive Bayes scores as probabilities | Overconfident risks | Independence assumption | Use for ranking or calibrate | [worked ex. 26](worked_examples_book_round4.md#26-naive-bayes) |
| 47 | KNN without scaling | Low accuracy | Large-scale feature dominates distance | Standardize | [worked ex. 30](worked_examples_book_round4.md#30-knn) |
| 48 | Fully grown single tree | Train perfect, test poor | High variance | Prune / limit depth; ensembles | [worked ex. 31](worked_examples_book_round4.md#31-trees-and-forests) |
| 49 | Reading impurity importance as truth | Odd features ranked high | Bias to high-cardinality features | Permutation importance on held-out data | [book sections §9](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md#9-variable-importance) |
| 50 | Leakage from preprocessing or resampling | Great CV, poor production | Fit on all data, or oversample before splitting | Fit inside pipeline/folds | [model evaluation](model_evaluation_metrics.md) |

## Unsupervised learning

| # | Pitfall | Symptom | Cause | Fix | See |
|---|---|---|---|---|---|
| 51 | PCA on unscaled data | PC1 ≈ one large-unit variable | Variance depends on units | Standardize first | [worked ex. 32](worked_examples_book_round4.md#32-pca) |
| 52 | Choosing K by one criterion only | Silhouette says 2, domain says 3 | Different criteria answer different questions | Combine elbow, silhouette, stability, domain | [worked ex. 33](worked_examples_book_round4.md#33-clustering) |
| 53 | Assuming scaling always improves clustering | Scaled result worse vs known labels | Larger-spread features carried signal | Compare; decide with domain knowledge | [worked ex. 33](worked_examples_book_round4.md#33-clustering) |
| 54 | Euclidean distance on mixed data | Nonsensical clusters | Categories have no numeric distance | Gower distance | [worked ex. 34](worked_examples_book_round4.md#34-gowers-distance) |
| 55 | Treating clusters as real groups | Clusters "found" in noise | Every method returns clusters | Validate stability; check against known labels | [clustering guide](clustering_anomaly_detection.md) |
