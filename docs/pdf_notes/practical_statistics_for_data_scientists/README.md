# Practical Statistics for Data Scientists (2nd ed.) — Chapter Notes

**Book:** *Practical Statistics for Data Scientists: 50+ Essential Concepts Using R and Python*, 2nd edition, by Peter Bruce, Andrew Bruce and Peter Gedeck (O'Reilly, 2020, ISBN 978-1-492-07294-2). Official code and data: [gedeck/practical-statistics-for-data-scientists](https://github.com/gedeck/practical-statistics-for-data-scientists).

These are my own condensed study notes, not a copy of the book. The Python examples in [`code/`](../../../code/) use synthetic data, so they run without downloading the book's datasets.

> The repo-wide learning path, which also covers the Krish Naik material, is the [ROADMAP](../../../ROADMAP.md).

## Chapters

| # | Chapter | Notes | Code | Related topic guides in this repo |
|---|---------|-------|------|-----------------------------------|
| 1 | Exploratory Data Analysis | [ch01](ch01_exploratory_data_analysis.md) | [01](../../../code/01_eda_location_variability.py) | [descriptive_statistics_outliers.md](../../../descriptive_statistics_outliers.md), [regression_correlation.md](../../../regression_correlation.md) |
| 2 | Data and Sampling Distributions | [ch02](ch02_data_and_sampling_distributions.md) | [02](../../../code/02_distributions.py), [03](../../../code/03_bootstrap_ci_clt.py) | [distributions.md](../../../distributions.md), [sampling_bootstrap_clt.md](../../../sampling_bootstrap_clt.md) |
| 3 | Statistical Experiments and Significance Testing | [ch03](ch03_experiments_and_significance_testing.md) | [04](../../../code/04_permutation_test.py), [05](../../../code/05_anova_chisquare_multiple_testing.py), [06](../../../code/06_power_sample_size_bandit.py) | [anova_chi_square_nonparametric.md](../../../anova_chi_square_nonparametric.md), [ab_testing.md](../../../ab_testing.md), [bayesian_methods.md](../../../bayesian_methods.md) |
| 4 | Regression and Prediction | [ch04](ch04_regression_and_prediction.md) | [07](../../../code/07_regression_diagnostics.py) | [regression_correlation.md](../../../regression_correlation.md) |
| 5 | Classification | [ch05](ch05_classification.md) | [08](../../../code/08_classification_metrics.py) | [bayesian_methods.md](../../../bayesian_methods.md) |
| 6 | Statistical Machine Learning | [ch06](ch06_statistical_machine_learning.md) | [09](../../../code/09_knn_trees_ensembles.py) | — |
| 7 | Unsupervised Learning | [ch07](ch07_unsupervised_learning.md) | [10](../../../code/10_pca_clustering.py) | — |
| — | Interview questions from the book | [interview_questions.md](interview_questions.md) | — | [statistics_interview_questions.md](../../../statistics_interview_questions.md) |
| — | Glossary: 196 key terms with synonyms | [glossary.md](glossary.md) | — | [MUST_KNOW_CONCEPTS.md](../../../MUST_KNOW_CONCEPTS.md) |
| 1–7 | Book sections in depth (round 4): prediction vs explanation, stepwise, weighted regression, factors, GLM, lift, distances, variable importance, correspondence analysis, exhaustive permutation | [book_sections_round4.md](book_sections_round4.md) | [21](../../../code/21_worked_examples_inference.py), [22](../../../code/22_worked_examples_ml_unsupervised.py) | [worked examples](../../../worked_examples_book_round4.md) |
| 1–7 | Revision points: key ideas per chapter | [revision_points.md](revision_points.md) | — | [MUST_KNOW_CONCEPTS.md](../../../MUST_KNOW_CONCEPTS.md) |
| — | Round-4 interview Q&A (80) and flashcards (92) | [interview_qa_book_round4.md](../../../interview_qa_book_round4.md) | — | [interview_questions.md](interview_questions.md) |
| — | Round-5 statistics interview Q&A (123) and flashcards (70) | [interview_qa_round5.md](../../../interview_qa_round5.md) | [23](../../../code/23_round5_answer_checks.py) | [interview_qa_book_round4.md](../../../interview_qa_book_round4.md) |
| — | Round-6 practical statistics Q&A (104), flashcards (58) and practical concepts with worked numbers | [interview_qa_round6_practical.md](../../../interview_qa_round6_practical.md), [practical_concepts_and_numbers_round6.md](../../../practical_concepts_and_numbers_round6.md) | [24](../../../code/24_round6_answer_checks.py) | [interview_qa_round5.md](../../../interview_qa_round5.md) |
| 1–4 | Deep dives: vast search effect, regression to the mean, weighted median, failure rates, sampling designs, two-way ANOVA | [book_deep_dives.md](book_deep_dives.md) | [19](../../../code/19_book_gap_simulations.py) | [data_types_sampling_missing_data.md](../../../data_types_sampling_missing_data.md), [stats_casebook_worked_problems.md](../../../stats_casebook_worked_problems.md) |

## How the book fits together

```mermaid
flowchart LR
    C1[Ch1 EDA] --> C2[Ch2 Sampling and distributions]
    C2 --> C3[Ch3 Experiments and significance tests]
    C2 --> C4[Ch4 Regression]
    C3 --> C4
    C4 --> C5[Ch5 Classification]
    C5 --> C6[Ch6 Statistical ML: KNN, trees, RF, boosting]
    C2 -->|bootstrap -> bagging| C6
    C1 --> C7[Ch7 Unsupervised: PCA, clustering]
    C6 --> C7
```

## Suggested study order

1. Ch 1 → Ch 2: build intuition for variability, the bootstrap and the SE.
2. Ch 3: tests, p-values, ANOVA, chi-square, bandits and power. Pair it with this repo's [A/B testing guide](../../../ab_testing.md).
3. Ch 4 → Ch 5: regression, then logistic regression and classifier metrics.
4. Ch 6 → Ch 7: tree ensembles and unsupervised methods.
5. Test yourself with the [interview questions](interview_questions.md) and run each script in `code/`.
6. Use the [glossary](glossary.md) to translate between statistics and ML vocabulary, and work through the [deep dives](book_deep_dives.md).
7. Revise with the [revision points](revision_points.md), fill gaps with [book sections in depth](book_sections_round4.md), then practise the [worked examples](../../../worked_examples_book_round4.md) and the [round-4 questions](../../../interview_qa_book_round4.md).

## The book's core themes

- **Resampling over formulas**: the bootstrap and permutation tests make few assumptions.
- **Data science vs classical statistics**: prediction accuracy and cross-validation matter more than p-values. Formal inference still matters for experiments.
- **Robustness**: medians, MAD and trimmed means, and checking residuals and influential points.
- **Beware of bias**: selection bias, multiple testing, data snooping, regression to the mean.
