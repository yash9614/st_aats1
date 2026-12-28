# Stakeholder Communication: Explaining Statistics to Non-Technical People

Twelve "How would you explain X to a non-technical PM or executive?" scripts. Each has a plain-English answer of about 30 seconds and a "what NOT to say" note. The goal is to lead with the decision and the size of the effect, then give uncertainty in everyday words. See also [communicating_uncertainty.md](communicating_uncertainty.md).

## Contents

- [Scripts](#scripts)
- [1. What is a p-value?](#1-what-is-a-p-value)
- [2. What is a confidence interval?](#2-what-is-a-confidence-interval)
- [3. The A/B test was not statistically significant](#3-the-ab-test-was-not-statistically-significant)
- [4. What is Simpson's paradox?](#4-what-is-simpsons-paradox)
- [5. Precision vs recall](#5-precision-vs-recall)
- [6. What is overfitting?](#6-what-is-overfitting)
- [7. Correlation vs causation](#7-correlation-vs-causation)
- [8. Why can't we stop the A/B test early?](#8-why-cant-we-stop-the-ab-test-early)
- [9. Why is 95% accuracy misleading?](#9-why-is-95-accuracy-misleading)
- [10. Why do we need a larger sample size or a smaller MDE?](#10-why-do-we-need-a-larger-sample-size-or-a-smaller-mde)
- [11. What does statistical power mean?](#11-what-does-statistical-power-mean)
- [12. Why do the average and the median disagree?](#12-why-do-the-average-and-the-median-disagree)
- [General habits](#general-habits)

## Scripts

## 1. What is a p-value?

**Say.** "The p-value tells us how surprising our result would be if the change actually did nothing. A small p-value, like 0.02, means the result would be unusual under 'no effect', so we take the effect seriously. It does not tell us how big the effect is, so I always show the estimated lift and its range too."

**What NOT to say.** "There's only a 2% chance the null hypothesis is true." Or "p = 0.02 means there's a 98% chance the feature works."

## 2. What is a confidence interval?

**Say.** "We estimate the new checkout increases conversion by 2 percentage points, and the plausible range is roughly 1 to 3 points. If we reran this experiment many times, about 95% of the ranges we calculated would contain the true effect. For the decision, the key point is that even the low end, about 1 point, is worth having."

**What NOT to say.** "There's a 95% probability the true value is in this interval." (Common shorthand, but it treats the fixed true value as random.) Or reading out only the formula.

## 3. The A/B test was not statistically significant

**Say.** "We didn't see a clear difference. The estimated lift is 0.3%, and the range runs from −1.2% to +1.8%. So a large improvement is unlikely, but a small one is still possible. This doesn't prove the change does nothing. If a small lift would matter, we could run longer or test a bigger change."

**What NOT to say.** "The test failed." "There is no effect." "The variants are the same."

## 4. What is Simpson's paradox?

**Say.** "Overall, version A looks better, but that's because A happened to get more desktop users, who convert more anyway. When we compare A and B within mobile and within desktop, B is as good or better in both. The overall number mixes two different audiences, so we should base the decision on the like-for-like comparison."

**What NOT to say.** "The data is wrong." Or presenting only the overall or only the segmented result without explaining the mix.

## 5. Precision vs recall

**Say.** "Precision asks: when the model raises an alert, how often is it right? Recall asks: of all the real cases, how many did we catch? Catching more fraud usually means more false alarms, so we choose the balance based on cost: missing fraud costs money, and false alarms annoy customers and take review time."

**What NOT to say.** "The model is 90% accurate." Or using "precision" to mean "accuracy".

## 6. What is overfitting?

**Say.** "The model learned the training data too closely, including its noise, like memorizing answers instead of learning the pattern. It looks great on past data but does worse on new customers. We check this by testing on data the model never saw, and we simplify or regularize the model if the gap is large."

**What NOT to say.** "Training accuracy is 99%, so it's ready." Or a lecture on bias–variance formulas without the practical meaning.

## 7. Correlation vs causation

**Say.** "Customers who use feature X spend more, but that doesn't mean X causes the spending. Heavy users may simply be more engaged and would spend more anyway. To know whether X causes it, we need an experiment, like randomly giving some users X, or a careful causal analysis."

**What NOT to say.** "Users who do X spend 30% more, so pushing X will raise revenue 30%."

## 8. Why can't we stop the A/B test early?

**Say.** "Results bounce around early on, especially with small samples. If we keep checking and stop the moment it looks good, we'll often stop on a lucky spike, and the 'winner' may not hold up. We agreed on a sample size in advance so that a 'significant' result really means something. If we need early decisions, we can use a method designed for repeated checks."

**What NOT to say.** "It's against the rules." Or "Just wait" without explaining the false-positive risk.

## 9. Why is 95% accuracy misleading?

**Say.** "Only 2% of transactions are fraud. A system that says 'not fraud' every time is 98% accurate but catches nothing. So we look at how many real fraud cases we catch and how many alerts are correct, not overall accuracy."

**What NOT to say.** "Accuracy is fine." Or quoting accuracy without the base rate.

## 10. Why do we need a larger sample size or a smaller MDE?

**Say.** "The smallest improvement we want to reliably detect sets how much data we need. Detecting a 1% lift needs far more users than detecting a 5% lift; roughly, halving the lift we want to detect means about four times the sample. If we stop with too little data, a real small improvement could easily be missed."

**What NOT to say.** "More data is always better." Or giving a sample size without stating the effect size, baseline and power behind it.

## 11. What does statistical power mean?

**Say.** "Power is the chance that our test detects an improvement if the improvement is real. With 80% power, if the new version truly is better by the amount we care about, we'd find it about 4 times out of 5. Low power means a 'no difference' result is weak evidence."

**What NOT to say.** "Power is the probability the result is true." Or ignoring power when explaining a null result.

## 12. Why do the average and the median disagree?

**Say.** "The average can be pulled up by a few very large values. For example, a handful of very large orders can make the average order much bigger than what a typical customer spends. The median is the middle value, so it describes the typical customer better. I show both, plus the spread."

**What NOT to say.** "The average is wrong." Or switching between mean and median without saying which one and why.

## General habits

- Start with the decision: what should we do, and why.
- Give the effect size and a range before the p-value.
- Use concrete units (percentage points, dollars, users) rather than test statistics.
- Separate what the data shows from what it cannot show.
- Mention key caveats briefly: sample size, data quality, segments.

---

Related: [communicating_uncertainty.md](communicating_uncertainty.md) · [INTERVIEW_GOTCHAS.md](INTERVIEW_GOTCHAS.md) · [mock_interviews_30min.md](mock_interviews_30min.md)
