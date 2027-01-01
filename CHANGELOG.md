# Changelog

A short history of this repository, newest first. Dates are the merge or commit dates in IST. See the [README](README.md) for the current contents and [START_HERE.md](START_HERE.md) for the guided paths.

## 2027-01-02 — Portfolio review: segmentation validation questions

- Three questions (16–18) added to [Round 10 industry](interview_qa_industry_round10.md#clustering--unsupervised): chi-square validation of segments against a held-out outcome with Cramér's V, z-score outlier flags on skewed data, and cluster-ID label drift with stability checks.
- [Project 5](projects/05_segmentation_validation/README.md#7-extensions): two extensions on held-out outcome validation and segment naming.

## 2027-01-01 — Second-iteration review (this pull request)

- **Compressed paths:** [START_HERE.md](START_HERE.md#compressed-paths-2-4-or-8-weeks) now has 2-week (28 h), 4-week (40 h) and 8-week (64 h) paths, each with minimum files and a minimum question set named by master-index sections.
- **Applied depth:** worked numerical examples for difference-in-differences and propensity matching/IPW ([causal inference](causal_inference_practical.md)), CUPED and SRM ([production experimentation](production_experimentation.md)), and stationarity diagnostics, ACF/PACF, Ljung–Box and ARIMA order choice ([time series fundamentals](time_series_fundamentals.md)), all checked by [code/34](code/34_round11_worked_examples.py).
- **Case notebooks:** a [full A/B analysis](projects/notebooks/ab_test_full_case.ipynb) and an [observational causal sketch](projects/notebooks/observational_causal_case.ipynb) on simulated data, executed with outputs.
- **Decision flows:** six more Mermaid flows in the [visual diagrams guide](VISUAL_DIAGRAMS_GUIDE.md).
- **Changelog:** this file, plus a "Last updated" note in the README and ROADMAP.

## 2027-01-01 — PR #10: guided path, applied projects and sources guide

- [START_HERE.md](START_HERE.md): 36-hour core track, 2-week interview sprint, practical/work track and refresher.
- [projects/](projects/README.md): six end-to-end applied projects with runnable scripts and recorded output.
- [SOURCES_AND_VERIFICATION.md](SOURCES_AND_VERIFICATION.md): references by content area and a log of spot-checked claims.

## 2026-12-28 — PR #9: review feedback consolidation

- Master Q&A index, from-scratch coding problems, visual diagrams, 30-minute mocks, interview gotchas, gap notes (including [time-series basics](time_series_basics.md)), glossary and progress checkboxes; scripts 30–33.
- Followed the same day by direct commits fixing LaTeX rendering (replacing blocked commands and `#` in math mode).

## 2026-12-25 — PR #8: Round 13

- Statistics interview Q&A from scanned probability notes.

## 2026-12-25 — PR #7: Round 12

- Statistics interview Q&A from a 2020 interview compilation.

## 2026-12-24 — StrataScratch questions (direct commit)

- StrataScratch statistics, A/B testing and causal inference interview questions with worked examples.

## 2026-12-21 — Rounds 10 and 11, industry checklist (direct commits)

- Round 10: industry-relevant statistics interview questions.
- Round 11: practical notes on causal inference, time series fundamentals, GLMs and advanced regression, Bayesian intuition, production experimentation and communicating uncertainty.
- Industry readiness checklist.

## 2026-12-18 — PR #6: Round 9

- Practical distribution examples and statistics interview Q&A.

## 2026-12-18 — PR #5: Round 7

- Worked examples from the Nrish_Karik_SataDience Stats folder. Round 8 (a deeper pass over the same folder) was committed directly on 2026-12-17.

## 2026-12-16 — PR #4: Round 6

- Practical statistics questions, concepts and worked numbers.

## 2026-12-16 — PR #3: Round 5

- 123 more statistics interview questions and 70 flashcards.

## 2026-12-16 — PR #2: Round 4

- More interview questions, worked examples, pitfalls, a decision guide and book sections.

## 2026-12-15 — PR #1: Rounds 1–3

- Practical Statistics for Data Scientists notes, ROADMAP, Krish Naik material and the Complete Statistics casebook.
- Round 2 (ROADMAP, must-know concepts, topic guides, six scripts, 45 Q&As) was committed directly on 2026-12-15 and included in this PR.

## 2026-12-14 — Round 1 (direct commits)

- Practical Statistics for Data Scientists notes, topic guides, code and interview Q&A; math delimiters fixed for GitHub rendering.

## 2026-11-23 to 2026-11-30 — Initial repository

- Statistics materials organized as st_aats1, with formulas, worked examples, A/B testing notes, coding-style interview questions and Python implementations, Codebasics questions and Krish Naik notes.
