# Experiment Design Edge Cases

Product-analytics interviews often go beyond the textbook A/B test: interference between units, marketplaces, novelty, broken assignment, peeking, guardrails and variance reduction. This note goes deeper than the overview in [production_experimentation.md](production_experimentation.md) and [ab_testing.md](ab_testing.md#ab-testing-with-network-effects). The diagnostic flow is drawn in the [visual guide](VISUAL_DIAGRAMS_GUIDE.md#5-experiment-design-interference-and-peeking-diagnostic).

## Contents

- [1. SUTVA and network effects](#1-sutva-and-network-effects)
- [2. Two-sided marketplaces: interference and cannibalization](#2-two-sided-marketplaces-interference-and-cannibalization)
- [3. Novelty and primacy effects](#3-novelty-and-primacy-effects)
- [4. Sample ratio mismatch](#4-sample-ratio-mismatch)
- [5. Peeking vs sequential testing](#5-peeking-vs-sequential-testing)
- [6. Guardrail metrics and the OEC](#6-guardrail-metrics-and-the-oec)
- [7. CUPED variance reduction](#7-cuped-variance-reduction)
- [Interview questions](#interview-questions)

## 1. SUTVA and network effects

**SUTVA** (stable unit treatment value assumption) says that one unit's outcome depends only on its own treatment, not on who else was treated. Social feeds, messaging, referrals and invitations break it: a treated user can change the experience of control users.

**Consequences.** Control is contaminated, so the measured difference is not the effect of launching to everyone. Spillovers can make the estimate too small (control benefits too) or too large.

**Designs.**
- **Cluster randomization:** randomize connected groups (communities, schools, companies). Clusters should have few links between them.
- **Ego-network randomization:** treat a user and measure effects on their neighbours under different designs.
- **Graph cluster randomization** that cuts few edges.

**Detection.** Compare control users with many treated friends against control users with few; a difference suggests spillover. Also compare with a cluster-randomized or holdout experiment.

## 2. Two-sided marketplaces: interference and cannibalization

In ride-sharing, delivery or lodging marketplaces, treatment and control compete for the same limited supply (drivers, couriers, listings). A treatment that makes some users request more can take supply away from control users, so the experiment exaggerates the effect compared with a full launch (cannibalization).

**Designs.**
- **Switchback experiments:** randomize *time windows* (for example, every 30 or 60 minutes) for a whole market, alternating treatment and control. Good when interference is across users but short-lived.
- **Geo experiments:** randomize cities or regions.
- **Cluster randomization** by market or supply pool.

**Costs.** Fewer independent units means lower power; switchbacks can carry over effects between adjacent windows, so add burn-in periods or model carryover.

## 3. Novelty and primacy effects

- **Novelty effect:** users react strongly to something new, and the effect fades as the novelty wears off.
- **Primacy effect (change aversion):** users initially resist a change and need time to learn it, so early results understate the long-term effect.

**Checks.**
- Plot the treatment effect by day or week since exposure; a decaying or rising curve is a warning.
- Compare newly exposed users with users exposed earlier.
- Run longer, covering full weekly cycles.
- Keep a **holdback**: a small group that stays on control after launch, to measure the long-run effect.

## 4. Sample ratio mismatch

**SRM** means the observed split differs from the planned split more than chance explains.

**Common root causes.**
- Bugs in bucketing or hashing, or assignment that depends on a user attribute.
- Logging failures that drop one variant's events more often.
- Filters applied after assignment (for example, removing bots or redirected users) that remove more users from one arm.
- Redirects or page-load delays that cause treatment users to leave before being logged.
- Triggering analysis only on users who saw the feature, when exposure differs by arm.

**Check.** Chi-square goodness-of-fit against the planned shares:
$$
\chi^2 = \sum_j \frac{(O_j - E_j)^2}{E_j}
$$
Example: planned 50/50, observed 10,200 vs 9,800. $\chi^2 = 8.0$, $p \approx 0.0047$. With 1,080 vs 920 out of 2,000, $\chi^2 = 12.8$, $p \approx 0.00035$, a clear SRM. Many platforms flag SRM at $p < 0.001$ because thousands of experiments are checked. Code: [from-scratch SRM check](interview_coding_from_scratch.md#problem-9-sample-ratio-mismatch-chi-square-check), [SQL ingredients](sql_stats_interview_qa.md#problem-3-ab-conversion-rate-and-srm-ingredients).

**Rule.** If SRM is present, do not interpret the metric results; debug first.

## 5. Peeking vs sequential testing

**Peeking** is looking at results repeatedly and stopping as soon as $p < 0.05$. Each look is another chance for a false positive, so the overall Type I error can be far above 5%.

**Valid alternatives.**
- **Fixed horizon:** decide sample size and end date in advance and analyse once.
- **Group-sequential designs:** a few planned interim looks with stricter thresholds (alpha spending, such as O'Brien–Fleming).
- **Always-valid p-values / confidence sequences:** valid at any time, at the cost of wider intervals.
- **Bayesian sequential monitoring** with pre-set decision rules.

If stakeholders need early reads, plan for them with a sequential method rather than informal peeking.

## 6. Guardrail metrics and the OEC

- **OEC (overall evaluation criterion):** the primary metric, or combination of metrics, the experiment is designed to move. It should be sensitive, measurable during the test, and predictive of long-term value.
- **Guardrail metrics:** metrics that must not get worse, such as latency, crash rate, revenue, unsubscribe rate or support contacts.
- **Decision rule:** ship if the OEC improves meaningfully and no guardrail degrades beyond its tolerance.

Watch ratio metrics (for example revenue per session): a change in the denominator can move the ratio even when the numerator is unchanged.

## 7. CUPED variance reduction

**CUPED** (Controlled-experiment Using Pre-Experiment Data) adjusts the outcome using a pre-experiment covariate $X$, often the same metric measured before the experiment:
$$
Y_{\text{cuped}} = Y - \theta (X - \bar X), \qquad \theta = \frac{\text{Cov}(Y, X)}{\text{Var}(X)}
$$

**Intuition.** Users who were heavy spenders before the experiment tend to be heavy spenders during it. Subtracting the predictable part of $Y$ removes that pre-existing variation, so the treatment comparison is less noisy. The adjustment has mean zero in expectation and, with randomization, does not bias the estimated treatment effect.

**Variance reduction.** $\text{Var}(Y_{\text{cuped}}) = \text{Var}(Y)\,(1 - \rho^2)$, where $\rho$ is the correlation between $Y$ and $X$. If $\rho = 0.5$, variance drops by 25%; if $\rho = 0.7$, by 49%. Lower variance means higher power or a shorter test.

**Caveats.** $X$ must be measured before treatment. New users have no pre-period data.

## Interview questions

1. **[Case] What is SUTVA, and when does a social feature violate it?** SUTVA says a unit's outcome depends only on its own assignment. A social feature violates it when treated users affect control users through sharing, messaging or feeds. Use cluster randomization or holdouts, and check for spillover.

2. **[Case] How would you test a change to driver matching in a ride-sharing marketplace?** Individual randomization fails because drivers are shared. Use switchback experiments over time windows in each city, or randomize cities. Account for carryover between windows and the smaller number of independent units.

3. **[Case] A new feature shows a big lift in week 1 that shrinks by week 4. What could be happening?** A novelty effect. Plot the effect over time since exposure, compare cohorts by exposure time, extend the test, and use a holdback to estimate the long-run effect.

4. **[Case] Results look good, but the split is 54/46 instead of 50/50. What do you do?** Run the SRM chi-square test. With large samples even small deviations can be significant. If SRM is flagged, stop interpretation and debug assignment, logging, redirects and filtering.

5. **[Case] A product manager checks the dashboard daily and wants to stop when p < 0.05. How do you respond?** Explain that repeated looks inflate false positives. Offer a fixed end date based on the sample-size calculation, or a sequential method designed for continuous monitoring.

6. **[Conceptual] What is the difference between an OEC and a guardrail metric?** The OEC is the success metric the experiment tries to improve. Guardrails are metrics that must not be harmed. A launch needs both an OEC improvement and safe guardrails.

7. **[Numerical] A pre-experiment covariate has correlation 0.6 with the outcome. How much variance can CUPED remove?** $\rho^2 = 0.36$, so about 36% of the variance.

8. **[Conceptual] Write the CUPED adjustment and explain $\theta$.** $Y_{\text{cuped}} = Y - \theta(X - \bar X)$ with $\theta = \text{Cov}(Y, X)/\text{Var}(X)$, the slope from regressing $Y$ on $X$. It removes the part of $Y$ predictable from pre-experiment behaviour.

9. **[Case] How do you tell a primacy effect from a novelty effect?** Both change over time. Novelty starts high and fades; primacy starts low (or negative) and improves as users adapt. Cohort curves by time since exposure show the direction.

10. **[Case] Why might analysing only users who reached the feature page bias an experiment?** Reaching the page can itself be affected by the treatment (for example, a slower variant loses users earlier). Conditioning on a post-assignment event breaks randomization. Analyse all randomized users (intention to treat), or define triggering rules that apply equally before exposure differs.

---

Related: [production_experimentation.md](production_experimentation.md) · [ab_testing.md](ab_testing.md) · [causal_inference_practical.md](causal_inference_practical.md) · [stakeholder_communication_qa.md](stakeholder_communication_qa.md)
