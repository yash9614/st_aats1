# Communicating Statistical Results to Non-Technical Stakeholders

A short guide on the communication skill that separates strong DS candidates.

## What stakeholders usually care about

- What is the estimated effect?
- How confident are we?
- What is the business impact?
- What are the risks or caveats?
- What should we do next?

## Better ways to talk about p-values

**Avoid:** “The p-value is 0.03, so the result is significant.”

**Better:** “The observed lift is 4.2% with a 95% confidence interval of 1.1% to 7.3%. There is reasonably strong evidence of a positive effect, but the true lift could be as small as about 1%.”

## Confidence intervals in plain language

“We estimate the conversion rate increased by 2.1 percentage points. The 95% confidence interval is 0.8 to 3.4 percentage points. This means that if we repeated the experiment many times, about 95% of the intervals would contain the true effect.”

## Non-significant results

**Avoid:** “The test failed” or “there is no effect.”

**Better:** “We did not detect a statistically significant difference. The confidence interval is −1.2% to +1.8%. An effect larger than about 2% is unlikely, but smaller effects are still possible. We may need a larger sample or a different design.”

## Multiple comparisons

If you tested 10 metrics or 5 variants, mention that some “significant” results may be due to chance, or that you used a correction.

## Uncertainty is a feature, not a bug

Good communication includes:
- Effect size + interval
- Practical significance
- Key assumptions
- What the analysis cannot tell you

## Interview practice

Be ready to explain:
- A p-value
- A confidence interval
- Why a non-significant result is not proof of no effect
- A Type I vs Type II error in a product context

to a product manager who has not studied statistics.

---

*This skill is frequently tested in interviews and is critical in real product analytics work.*
