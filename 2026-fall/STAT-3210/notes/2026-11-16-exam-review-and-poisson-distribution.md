# Exam Review and the Poisson Distribution

**Date:** 2026-11-16

## Announcements

**Exam format and rules**

- 80 minutes in class, closed notes.
- The same calculator policy as the previous exam.
- You get a $z$-table, a formula sheet, and answers at the end.
- The formula sheet has the degrees of freedom formulas, the binomial distribution formula (top left), the standard error formulas (top right), and the hypergeometric distribution (below). An optional combinations formula is also included. You do not have to use it; the "draw slots and count down" method from class is fine.
- You will **not** be asked to find a variance or standard deviation of a random variable.

**Exam topics (seven)**

1. **Hypothesis tests:** verify conditions, calculate the test statistic, report the $p$-value, write a conclusion.
2. **Standard error** calculations.
3. **Confidence interval** for a population proportion, and finding the **minimum sample size** needed to stay within a certain margin of error.
4. **Simple and multiple linear regression** (Homeworks 14, 15, 16 and Labs 5, 6):
   - Interpret the meaning of $R^2$ and adjusted $R^2$.
   - Interpret each coefficient and make predictions (write a sentence).
   - Interpret the global test from the provided output.
   - Write regression equations in the context of an interaction.
   - Calculate residuals; use residual plots to check linearity and constant variance.
   - Understand what makes an observation **influential**.
   - For a transformed variable, make a prediction by un-transforming.
   - Interpret the value of a correlation coefficient.
5. **Binomial distribution** (Homeworks 7 and 8): compute $P(X = x)$ and justify the use of a binomial (including the **10% rule** when trials are dependent), and find the expected value $E(X)$ when $X$ is binomial. The binomial formula is provided.
6. **Expected value in general** (Homework 18): also for situations that are not binomial.
7. **Hypergeometric distribution** (Homework 19): solve problems using it and justify why it applies. The formula is provided.

---

# Part 1: Binomial Review

The binomial distribution counts the number of **successes** in a **fixed number of trials**. The Poisson distribution counts the number of **events** within a certain **interval** of time (or space). In Poisson we say "event" instead of "success".

## When is $X$ binomial?

1. There are $n$ **trials** (a fixed number).
2. Each trial has **two possible outcomes**: success or failure.
3. The trials are **independent**.
4. The probability of success $p$ is **constant** in each trial (a consequence of independence).

If all four hold, plug into the binomial formula. The values of $X$ start at 0 and have a natural upper boundary at $n$. For example, with $n = 20$, $X$ cannot be 21.

**10% rule:** if trials are dependent but $n$ is no more than 10% of the population, the binomial can still be used as an approximation (not the exact answer, but close enough).

## Counting combinations without the formula

Example: $\binom{5}{3}$. Choose 3 items from 5, where order does not matter.

$$
\binom{5}{3} = \frac{5 \cdot 4 \cdot 3}{3 \cdot 2 \cdot 1} = \frac{60}{6} = 10
$$

Five options for the first pick, four for the second, three for the third, then divide by the number of ways to order the 3 chosen items (e.g. P1 P2 P3 is the same group as P3 P2 P1).

With the formula:

$$
\binom{5}{3} = \frac{5!}{3!\,(5-3)!} = \frac{5 \cdot 4 \cdot 3!}{3! \cdot 2 \cdot 1} = \frac{20}{2} = \mathbf{10}
$$

Both methods give the same answer.

---

# Part 2: From the Binomial to the Poisson

The goal is to see where the Poisson formula comes from, not just memorize it.

## The story

A store receives an average of $\lambda = 20$ customers per hour. Look at the hour from 2 p.m. to 3 p.m. and let $X$ be the number of customers who walk in during that hour.

> *[Sketch: a line segment from 2 p.m. to 3 p.m. with several random points marked where customers arrive.]*

A customer can walk in at any moment. Between 2:00 and 2:01 there are infinitely many possible times (seconds, milliseconds, and so on), so there are **infinitely many opportunities** for an arrival in the hour. We cannot say there are 60 or 360,000 trials. The "fixed number of trials" condition is violated, so this is **not** a binomial story. That is why we need the Poisson distribution.

## Forcing a binomial story

Divide the hour into $n$ equally sized intervals and treat each interval as a trial. Start with $n = 60$ (one-minute intervals).

> *[Sketch: the 2 to 3 p.m. line divided into 60 equal one-minute intervals labeled $T_1, T_2, \dots, T_{60}$.]*

Check the four binomial conditions:

1. **Fixed number of trials:** $n = 60$ trials. Check.
2. **Two outcomes:** in each interval, a customer either walks in or does not. Check.
3. **Independence:** the number of arrivals in non-overlapping time intervals does not affect each other. For example, the number of customers from 2:00 to 2:10 does not affect the number from 2:10 to 2:20. This is assumed by the story, not something we control. Check.
4. **Constant $p$:** needs to be derived (below).

## Finding $p$

The average across the whole hour must be 20, no matter how many trials we use. For a binomial, $E(X) = np$, so

$$
np = \lambda \quad\Longrightarrow\quad p = \frac{\lambda}{n}
$$

With $n = 60$:

$$
p = \frac{20}{60} = \frac{1}{3} \approx 0.33
$$

If we used 80 or 100 trials instead, the average would still be 20, so $p$ would change to $20/80$ or $20/100$. In general $p = \lambda / n$.

## Taking the limit

Start with the binomial formula and replace $p$ with $\lambda / n$:

$$
P(X = x) = \binom{n}{x}\left(\frac{\lambda}{n}\right)^{x}\left(1 - \frac{\lambda}{n}\right)^{n-x}
$$

There is really an infinite number of possible arrival moments, so let $n \to \infty$. In the limit (the algebra is not shown in class), this becomes the **Poisson formula**:

$$
P(X = x) = \frac{\lambda^{x} e^{-\lambda}}{x!}
$$

**Interpretation:** in the Poisson setting $n \to \infty$, so we no longer talk about trials or the probability of success $p$ at any one point (it is essentially 0 at any particular instant). Instead we focus on the **average number of events in an interval**, $\lambda$, and count events.

## When can you use the Poisson distribution?

1. You are counting the number of **events** that occur within a fixed interval of time, space, or other continuous measurement.
2. Events can occur at **any point** in the interval, rather than in a fixed number of trials.
3. Events in **non-overlapping intervals are independent**.
4. Events occur at a **constant average rate**, proportional to the length of the interval.
5. Events occur **one at a time** (multiple events do not occur at exactly the same time).

---

# Part 3: The Poisson Distribution

If $X$ has a Poisson distribution with average rate $\lambda$ per interval, write

$$
X \sim \text{Poisson}(\lambda)
$$

$$
P(X = x) = \frac{\lambda^{x} e^{-\lambda}}{x!}, \qquad x = 0, 1, 2, \dots
$$

The values of $X$ start at 0 but have **no natural upper boundary** (unlike the binomial, which stops at $n$). The bars on the far right get very low, but the distribution technically goes on forever.

> *[Sketch: bar graph of the Poisson($\lambda = 4$) distribution, starting at 0, peaking near 3 to 4, with a long tail to the right.]*

## Example 1: ATM customers

Let $X$ = number of customers who walk up to an ATM in the next hour. On average 4 customers walk up per hour, so $X \sim \text{Poisson}(4)$.

**(a) Probability that exactly 5 customers walk up.**

$$
P(X = 5) = \frac{4^{5} e^{-4}}{5!} = \frac{1024 \cdot 0.0183}{120} \approx \mathbf{0.156}
$$

**(b) Probability of at most 5 customers.** Add up the cases 0 through 5:

$$
P(X \leq 5) = \frac{4^{0}e^{-4}}{0!} + \frac{4^{1}e^{-4}}{1!} + \frac{4^{2}e^{-4}}{2!} + \frac{4^{3}e^{-4}}{3!} + \frac{4^{4}e^{-4}}{4!} + \frac{4^{5}e^{-4}}{5!} \approx \mathbf{0.785}
$$

In every term, $4^{x}$ aside, the factor $e^{-4}$ is the same; the only things that change are the exponent on 4 and the factorial in the denominator.

**(c) Probability of at least 6 customers.**

$$
P(X \geq 6) = P(X = 6) + P(X = 7) + \cdots
$$

This sum never ends, so use the **complement**:

$$
P(X \geq 6) = 1 - P(X \leq 5) \approx 1 - 0.785 = \mathbf{0.215}
$$

## Example 2: Imperfections per minute

A process produces imperfections at an average rate of $0.2$ per minute. Let $X$ = number of imperfections in one minute, so $\lambda = 0.2$ per minute.

**Key idea:** the rate is proportional to the length of the interval. To change the interval, **multiply $\lambda$ by the number of minutes** and redefine the variable.

**(a) Probability of exactly one imperfection in a 3-minute interval.**

Let $X^{*}$ = number of imperfections in 3 minutes. Then

$$
\lambda^{*} = 0.2 \times 3 = 0.6
$$

$$
P(X^{*} = 1) = \frac{0.6^{1} e^{-0.6}}{1!} = 0.6 \cdot 0.5488 \approx \mathbf{0.329}
$$

**(b) Probability of at least two imperfections in 5 minutes.**

Let $X^{*}$ = number of imperfections in 5 minutes. Then $\lambda^{*} = 0.2 \times 5 = 1$.

$$
P(X^{*} \geq 2) = 1 - P(X^{*} = 0) - P(X^{*} = 1) = 1 - \frac{1^{0}e^{-1}}{0!} - \frac{1^{1}e^{-1}}{1!} = 1 - 2e^{-1} \approx \mathbf{0.264}
$$

---

## Key Takeaways

| Item | Binomial | Poisson |
|---|---|---|
| Counts | Successes in a fixed number of trials | Events in a fixed interval of time/space |
| Parameters | $n$, $p$ | $\lambda$ (average number of events per interval) |
| Formula | $\binom{n}{x}p^{x}(1-p)^{n-x}$ | $\dfrac{\lambda^{x}e^{-\lambda}}{x!}$ |
| Possible values | $0, 1, \dots, n$ | $0, 1, 2, \dots$ (no upper limit) |
| Mean | $E(X) = np$ | $E(X) = \lambda$ |

- The Poisson is the limit of the binomial as $n \to \infty$ with $np = \lambda$ held fixed, so $p = \lambda / n$.
- If the interval length changes, scale $\lambda$ by the same factor (e.g. $0.2$ per minute becomes $0.6$ per 3 minutes).
- For "at least" probabilities, use the complement: $P(X \geq k) = 1 - P(X \leq k-1)$.
