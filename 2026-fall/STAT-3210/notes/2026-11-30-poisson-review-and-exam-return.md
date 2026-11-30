# Poisson Review, Waiting Times, and Exam Review

**Date:** 2026-11-30

## Announcements

- **Homework 20** is assigned (a short, four-question assignment). It is mostly algebra, so the key skill is knowing *when* to use each formula.
- Today's lab has four questions. Work on it in class (about 25 minutes); it gives feedback on each answer and will be gone over on **Wednesday**.
- The graded exam was returned today. The instructor went over the answers afterward and invited questions. Come ask if you do not understand how many points you lost on a question.
- The new topic (the **exponential distribution**) continues next Monday.

---

# Part 1: Poisson Distribution Review

## Conditions

A **Poisson** setting counts the number of events in a fixed interval of time, space, or another continuous measure (for example, customers walking into a store in the next hour).

- Events can occur at any point in the interval.
- Counts in **non-overlapping intervals are independent** (what happened an hour ago does not affect the next hour).
- $\lambda$ is the **average rate of events** per interval.
- Events occur **one at a time** (never simultaneously).

## Formula

$$
P(X = x) = \frac{\lambda^x e^{-\lambda}}{x!}, \qquad 0! = 1
$$

Today's goal is to use this to move toward the **exponential distribution**, which describes how long we wait for the next event.

---

# Part 2: Lab Question 1 (Etsy Store)

## Setup

An Etsy store sells watercolor portraits at an average of $\lambda = 4$ purchases per hour. Interpretation: over an endless number of one-hour intervals, the long-run average count is 4 purchases per hour.

- $X$ = number of purchases in the next hour
- $T$ = time (in hours) until the next purchase

## Part A: Average Wait Time

An average of 4 purchases per hour means one purchase every quarter hour on average, so the average wait is

$$
\frac{1}{4} = \textbf{0.25 hours}
$$

The two statements are equivalent: a rate of 4 per hour means waiting on average a quarter of an hour for the next purchase. This is the idea behind the exponential distribution.

## Part B: No Purchases in the Next Hour

$$
P(X = 0) = \frac{4^0 e^{-4}}{0!} = e^{-4}
$$

(Cyber Monday would have a different rate, so $\lambda$ depends on the situation.)

## Part C: No Purchases in the Next $t$ Hours

Scale $\lambda$ by the length of the interval: in $t$ hours the average count is $4t$ (for half an hour it is $4 \cdot \tfrac12 = 2$). So

$$
P(\text{no purchases in } t \text{ hours}) = \frac{(4t)^0 e^{-4t}}{0!} = \textbf{e}^{-4t}
$$

## Part D

Part D uses wording to reach a result from Part C (expected to take only a few minutes).

---

# Part 3: Exam Review

## How the exam is marked

- Points **lost** are written on the left of each page, and facing pages are added together (in blue).
- The total points lost is in the center of page 1. Score = 50 minus points lost (for example, 10 lost means $40/50$).

## Question 1 (ANOVA)

- Fill in the ANOVA table using the sums of squares given; divide to get mean squares.
- $F = 9.23$.
- Part B: small $p$-value, so there is enough evidence that at least one mean differs.
- Part C: a multiple-comparison ordering of groups.

## Question 2 (Hypothesis test for a proportion)

- Under $H_0$, check that $np$ (and $n(1-p)$) are large enough, here $np = 237.5$.
- Then find the test statistic and $p$-value from the table, and state the conclusion.

## Question 3 (Confidence interval)

- Interval of the form estimate $\pm$ critical value $\times$ standard error, giving about $(0.894,\ 0.9466)$.
- Part B: an algebra problem solving for $n$ when there is **no prior estimate** (use the conservative value).

## Question 4 and 5 (Regression)

- Part A: scatterplot question that most people got right.
- **Adjusted $R^2$:** adding another $x$ variable can only keep $R^2$ the same or raise it (it never goes down), even if the variable is unrelated, such as noise. Adjusted $R^2$ penalizes extra variables for this reason.
- **Predicted change for a 10 km increase in speed** holding passenger load constant:
  - Straight track (curve $= 0$): speed contributes $0.06$ per km, so $10 \times 0.06 = 0.6$.
  - Curved track (curve $= 1$): the speed coefficient becomes $0.06 + 0.03 = 0.09$ (interaction), so the change is $10 \times 0.09 = \textbf{0.9}$ mm/s.
- For the prediction, plug in speed 60 and load 500. Only **vibration** is log-transformed (ln), so raise $e$ to the predicted value to return to original units.

## Question 6 (Binomial and hypergeometric)

- To pass to the next stage, at most one failure among 8 items (each passes with probability $0.95$):

$$
P(X \ge 7) = \binom{8}{0}(0.95)^8(0.05)^0 + \binom{8}{1}(0.95)^7(0.05)^1
$$

- Part B: the binomial cannot be used because sampling is **without replacement** and the sample is **more than 10%** of the population, so the 10% rule fails and $p$ changes. Use the hypergeometric setup.
- Probability of rejecting (at least one defective) is best found by the complement: subtract the zero case from 1.

---

## Key Takeaways

- Poisson: $P(X=x) = \dfrac{\lambda^x e^{-\lambda}}{x!}$; scale $\lambda$ by interval length.
- Average wait for the next event is $1/\lambda$ (in units of the interval).
- $P(\text{no events in } t) = e^{-\lambda t}$.
- $R^2$ never decreases when adding variables; use adjusted $R^2$.
- The 10% rule fails when sampling without replacement more than 10% of the population.
