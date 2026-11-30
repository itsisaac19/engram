# Expected Value and the Hypergeometric Distribution

**Date:** 2026-11-09

## Announcements

- Applications of expected value (many involve casino games, e.g. comparing two games) will appear in the homework.
- Variance (the long run average squared distance from the mean) will also be covered later.
- The instructor will send an email about office hours.

---

# Part 1: Expected Value

## Weighted Average

A **weighted average** does not care how big the data set is, only which values are possible and the **proportion** of the time each appears.

Example: a data set of six numbers, with the value 1 appearing twice among them. Each value in the set has weight $\frac{1}{6}$, so a repeated value gets weight $\frac{2}{6}$. The weighted average gives the same answer as the ordinary average:

$$
\text{average} = \sum (\text{value}) \times (\text{proportion of the time it appears})
$$

If every number in the data set is multiplied in count by 6 (so the data set is larger but the proportions stay the same), the average is unchanged.

## Setup: Components Example

From last lecture: 100 components, 90% good and 10% bad, so $p = 0.9$.

Select $n = 5$ components (with replacement) and let

$$
X = \text{number of good components among the 5}
$$

Possible values: $x = 0, 1, 2, 3, 4, 5$. Each probability comes from the binomial formula:

$$
P(X = x) = \binom{5}{x}(0.9)^x(0.1)^{5-x}
$$

**Probability distribution of $X$:**

| $x$ | $P(X = x)$ |
|---|---|
| 0 | 0.00001 |
| 1 | 0.00045 |
| 2 | 0.0081 |
| 3 | 0.0729 |
| 4 | 0.32805 |
| 5 | 0.59049 |

> *[Sketch: bar graph of the distribution of $X$ from 0 to 5, with bars near 0 for $x = 0, 1, 2$ and the tallest bar (about 0.59) at $x = 5$.]*

## Long Run Average Simulation

Imagine an experiment that never stops: select 5 components, record $X$, put them back, and repeat forever.

In the in-class app, with $n = 5$ and $p = 0.9$:

- After a few runs we saw values such as 5, 5, 4, 3 (most results land at 4 or 5).
- After 100 runs, then thousands of runs, the **observed** distribution lined up very closely with the **theoretical** distribution.

The **long run average** of all the values of $X$ converges to a fixed number. That number is called the **expected value of $X$**, written $E(X)$.

## Computing $E(X)$

$E(X)$ is a weighted average: list every possible value and multiply by its long run proportion.

$$
E(X) = \sum x \cdot P(X = x)
$$

$$
E(X) = 0(0.00001) + 1(0.00045) + 2(0.0081) + 3(0.0729) + 4(0.32805) + 5(0.59049) = \mathbf{4.5}
$$

Mindset: you are repeating the experiment over and over, so $E(X)$ is the long run average, not a prediction for any single run.

## Shortcut for Binomial

If $X$ is binomial, then

$$
E(X) = np = 5(0.9) = \mathbf{4.5}
$$

### Verify $X$ is binomial (can be asked on the test)

1. **Fixed number of trials:** $n = 5$.
2. **Two outcomes** (mutually exclusive) on each trial: success or failure. Here success = good component, failure = bad component. (Success is whatever you are counting; if counting bads, success = bad.)
3. **Independent trials:** either replace the item each time (same chance, 0.9, every time), or sample without replacement but with $n \le 10\%$ of the population $N$ (approximate independence).
4. **Constant probability of success** $p$ on every trial (a result of independence).

## Proof that $E(X) = np$

Let $X$ = number of successes in $n$ trials. Let $X_i$ be the outcome of trial $i$:

$$
X_i = \begin{cases} 1 & \text{good (success)} \\ 0 & \text{bad (failure)} \end{cases}
$$

Then

$$
X = X_1 + X_2 + X_3 + X_4 + X_5
$$

For example, if $X = 3$, exactly three of the $X_i$ are 1 and the other two are 0. Note the difference: $X$ is the **total** number of good items out of 5, while $X_i$ is the outcome of one selection.

**Expected value of one trial:** $X_1$ is 0 with long run proportion 0.1 and 1 with proportion 0.9.

$$
E(X_1) = 0(0.1) + 1(0.9) = 0.9 = p
$$

The same holds for every trial: $E(X_2) = E(X_3) = E(X_4) = E(X_5) = 0.9$.

**Rule:** the expected value of a sum is the sum of the expected values (not proven in class). So

$$
E(X) = E(X_1) + \cdots + E(X_5) = 5(0.9) = 4.5
$$

In general,

$$
E(X) = \underbrace{p + p + \cdots + p}_{n \text{ times}} = \mathbf{np}
$$

---

# Part 2: The Hypergeometric Distribution

## Warm-up: Counting Groups

Select 2 refrigerators from 12. Think of a tree diagram: 12 choices, then 11, giving $12 \times 11 = 132$ ordered outcomes. But $D_1, N_1$ and $N_1, D_1$ are the same group, so divide by the number of duplicates, which is (number selected)!:

$$
\frac{12 \times 11}{2!} = \binom{12}{2} = \mathbf{66}
$$

Groups of 3 (three stages: 12, 11, 10):

$$
\frac{12 \times 11 \times 10}{3!} = \binom{12}{3} = \mathbf{220}
$$

## Binomial vs. Hypergeometric

| | Binomial | Hypergeometric |
|---|---|---|
| Number of trials $n$ | Fixed | Fixed |
| Outcomes per trial | Success or failure | Success or failure |
| Independence | Trials independent: replace items, or take less than 10% of the population (approximation) | Items **not replaced** and the 10% rule fails, so trials are **dependent** |
| Probability of success $p$ | Stays the same | **Changes** from trial to trial |

Technical note: the hypergeometric distribution is technically the right model whenever items are not replaced. When the 10% rule holds, the binomial is a good approximation. When it fails, you must use the hypergeometric.

## Example: Refrigerators

12 refrigerators: 4 defective ($D$), 8 not defective ($N$). Select 6 without replacement.

$$
X = \text{number of defective refrigerators in the selection of 6}
$$

Possible values: $x = 0, 1, 2, 3, 4$. The maximum is 4 because there are only 4 defectives (so 5 or 6 is impossible).

> *[Sketch: infographic of 12 refrigerators (4 red defective, 8 not) with 6 selected.]*

**Why $X$ is hypergeometric, not binomial:**

1. Fixed number of trials, $n = 6$.
2. Each trial is defective or not defective.
3. The 10% rule fails: $\frac{6}{12} = 50\% > 10\%$.
4. Therefore trials are dependent, and the probability of success depends on previous selections.

## Finding $P(X = 3)$

This means 3 defectives and 3 non-defectives.

**Denominator: total number of groups of 6 from 12.** Six stages: $12 \times 11 \times 10 \times 9 \times 8 \times 7$ ordered outcomes, divided by $6!$ duplicates:

$$
\binom{12}{6} = \frac{12 \times 11 \times 10 \times 9 \times 8 \times 7}{6!} = \mathbf{924}
$$

**Numerator: groups with 3 D's and 3 N's.**

- Groups of 3 defectives from 4: $\frac{4 \times 3 \times 2}{3!} = \binom{4}{3} = 4$
- Groups of 3 non-defectives from 8: $\frac{8 \times 7 \times 6}{3!} = \binom{8}{3} = 56$

Every one of the 4 groups of D's can be paired with every one of the 56 groups of N's, so multiply:

$$
\binom{4}{3}\binom{8}{3} = 4 \times 56 = 224
$$

**Probability:**

$$
P(X = 3) = \frac{\binom{4}{3}\binom{8}{3}}{\binom{12}{6}} = \frac{224}{924} \approx \mathbf{0.2424}
$$

## Hypergeometric Formula

$$
P(X = x) = \frac{\binom{M_1}{x}\binom{M_2}{n - x}}{\binom{M_1 + M_2}{n}}
$$

where

- $n$ = number of items selected (here 6),
- $M_1$ = number of items in the whole population with the characteristic you are looking for (here 4 defectives),
- $M_2$ = number of items without that characteristic (here 8),
- $x$ = the number you are looking for in the sample (here 3),
- $M_1 + M_2 = N$ = population size (here 12).

Plugging in:

$$
P(X = 3) = \frac{\binom{4}{3}\binom{8}{6-3}}{\binom{12}{6}}
$$

You do not need to derive this each time, but you must verify the hypergeometric conditions before using the formula.

---

## Key Takeaways

- **Expected value** $E(X)$ is the long run average, computed as a weighted average: $E(X) = \sum x\,P(X = x)$.
- For a binomial $X$: $E(X) = np$ (after verifying the four binomial conditions).
- Proof idea: $X = X_1 + \cdots + X_n$ with each $E(X_i) = p$, and expected values add.
- **Hypergeometric** applies with no replacement when the 10% rule fails: $P(X = x) = \dfrac{\binom{M_1}{x}\binom{M_2}{n-x}}{\binom{M_1+M_2}{n}}$.
- $\binom{n}{k}$ counts groups where order does not matter: divide the ordered count by $k!$.
