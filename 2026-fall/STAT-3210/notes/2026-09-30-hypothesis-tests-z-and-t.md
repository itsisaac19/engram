# Hypothesis Tests for $\mu$: The Six Steps, Type 1 Error, and the $t$-Test

**Date:** 2026-09-30

## Announcements

- **Lab 4** is due tomorrow. The last part of class was set aside for lab questions.
- No extensions will be offered on the lab, so do not wait until the last day.
- Homework on today's material will be assigned. Start early.
- The lab only uses the $t$-distribution in its very last question, and that question is heavily guided (it tells you which numbers to look up on the $t$-table).
- Please read the notes on the $t$-distribution (Part 2 below).

---

# Part 1: The Six-Step Test When $\sigma$ Is Known

## Example 1A Setup

Same Exam 1 population as before, with known $\sigma = 4.72$ and left-skewed scores.

**Question:** Do we have enough evidence that the population mean is greater than 35.44? (The value 35.44 was made up for the question.)

## The Six Steps

### Step 1: Set up the hypotheses and $\alpha$

There are always two hypotheses.

- The **alternative hypothesis** $H_a$ is what your question asks.
- The **null hypothesis** $H_0$ goes against it. We look for evidence that $H_0$ is false, but we never **prove** anything.

$$
H_0: \mu = 35.44 \qquad\qquad H_a: \mu > 35.44
$$

Also choose $\alpha$, an arbitrary number set by the researcher. It is the probability of a **Type 1 error** (see below) and is also called the **level of significance**. Here $\alpha = 0.05$.

### Step 2: Collect data

Take $n = 30$ exams. Because the population is left skewed, a larger sample is needed so that the sampling distribution of $\bar{x}$ is approximately normal (Central Limit Theorem).

Suppose the sample gives $\bar{x} = 38$.

### Step 3: Find the test statistic

Assume $\mu = 35.44$. Where does 38 go? To the right of the center. The further right, the more unlikely the result.

> *[Sketch: normal curve for $\bar{x}$ centered at 35.44, with 38 far out in the right tail.]*

$$
z = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}} = \frac{38 - 35.44}{4.72/\sqrt{30}} = \frac{2.56}{0.8618} \approx \mathbf{2.97}
$$

So 38 is about 2.97 standard errors above the assumed mean, very far out in the tail.

### Step 4: Find the $p$-value

The $p$-value is the area to the right of the test statistic. Using the $z$-table:

$$
p\text{-value} = P(Z \geq 2.97) = P(Z \leq -2.97) \approx \mathbf{0.0015}
$$

> *[Sketch: same curve with the area right of $z = 2.97$ shaded.]*

### Step 5: Make a decision

Decision rule:

- If $p$-value $\leq \alpha$, **reject** $H_0$.
- Otherwise, **fail to reject** $H_0$.

Here $0.0015 \leq 0.05$, so we **reject $H_0$**.

If the true mean were 35.44, there would be only about a 0.15% chance of getting a sample mean of 38 or higher. It is not impossible, only very unlikely.

### Step 6: State the conclusion

> We have sufficient evidence that $\mu$ is larger than 35.44 at the $\alpha = 0.05$ level of significance.

Always state $\alpha$ at the end. It is arbitrary: with $\alpha = 0.00001$ the decision could be different.

## Type 1 Error

Suppose the true mean really is 35.44 (we pretended not to know this). Then our rejection was a mistake.

A **Type 1 error** is rejecting $H_0$ when $H_0$ is true.

$$
P(\text{Type 1 error}) = P(\text{reject } H_0 \mid H_0 \text{ true}) = \alpha = 0.05
$$

**Why 5%?** If $H_0$ is true, about 5% of all sample means land so far out in the tail (area $\leq 0.05$) that we would reject. A sample mean of 38 is one of them, but so would 37.98 or 37.4. Any sample falling in that region causes rejection, so if you repeat the study many times with $H_0$ true, you will reject about 5% of the time.

The lab has you repeat this twice and see how often you reject when $H_0$ is true.

---

# Part 2: When $\sigma$ Is Unknown

Rerun Example 1 without knowing $\sigma$ or $\sigma^2$. We plug in the sample values $s$ and $s^2$ instead. This has four major consequences.

- $\sigma^2$ and $\sigma$ measure the spread of the **population**.
- $s^2$ and $s$ measure the spread of a particular **sample**.

## Consequence 1: $s$ Varies by Sample

Take 10 samples (sample 1, sample 2, ..., sample 10). Every sample gives a different $\bar{x}$ and also a different $s$.

- **Small $n$:** the values of $s$ vary a lot (very small in one sample, very large in another).
- **Large $n$:** the values of $s$ are still different but are close to each other and concentrate around $\sigma$.

Any single $s$ may be larger or smaller than $\sigma$, and we can never know which.

## Consequences 2 and 3: Computing $s^2$ and $s$

The computation is like Exam 1, with two changes:

- Deviations are around the sample mean: $x - \bar{x}$ (not $x - \mu$), because we measure spread around the sample, not the population.
- Divide by $n - 1$ instead of $n$.

$$
s^2 = \frac{\sum (x - \bar{x})^2}{n - 1} \qquad\qquad s = \sqrt{s^2}
$$

### Example: $x = 1, 2, 3$

The mean is $\bar{x} = 2$.

| $x$ | $x - \bar{x}$ | $(x - \bar{x})^2$ |
|---|---|---|
| 1 | $-1$ | 1 |
| 2 | 0 | 0 |
| 3 | $+1$ | 1 |

The deviations must add to zero, so the last deviation is **not free**: once the first two ($-1$ and $0$) are known, the third must be $+1$ to cancel them. Only two deviations are free.

$$
df = n - 1 = 3 - 1 = \mathbf{2} \text{ degrees of freedom}
$$

**Degrees of freedom** is the number of free deviations. (Example: 9 rows gives $df = 8$.) We will not explore this deeply, but the $t$-table is indexed by it.

$$
s^2 = \frac{1 + 0 + 1}{2} = \mathbf{1} \qquad\qquad s = \sqrt{1} = \mathbf{1}
$$

Divide by 2, not by 3.

### Why divide by $n - 1$?

Averaged over every possible sample, $s^2$ equals $\sigma^2$:

$$
\text{average of all } s^2 = \sigma^2
$$

This is analogous to the average of all sample means equaling $\mu$. If you divided by $n$ instead, the average would always come out **less than** $\sigma^2$. The lab lets you check this in Excel by averaging many values of $s^2$.

## Consequence 4: The $t$-Distribution

We can no longer use $z = \dfrac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$ because it requires $\sigma$. Since $s$ can be above or below $\sigma$ (more so when $n$ is small), replacing $\sigma$ with $s$ gives a statistic that is no longer a $z$-score, so the $z$-table no longer applies. It follows a **$t$-distribution**, which accounts for the extra uncertainty from using $s$.

$$
t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}, \qquad df = n - 1
$$

The denominator $s/\sqrt{n}$ is the (estimated) standard error.

### Properties of the $t$-curve

- It is another bell curve centered at 0, but with **more area in the tails** (extra uncertainty).
- The shape depends on the degrees of freedom. Larger $df$ (larger $n$) means the curve approaches the $z$ curve.

> *[Sketch: several $t$ curves for different $df$ against the darker standard normal curve; higher $df$ curves approach the $z$ curve.]*

### Using the $t$-table

The $t$-table is laid out in reverse of the $z$-table.

| | $z$-table | $t$-table |
|---|---|---|
| Areas | In the middle | In the **top margin** (upper tail areas, only about 10 of them) |
| Scores | On the margins | In the **middle** |
| $df$ | Not used | Down the **left** |

Because only a few areas are listed, a $p$-value from the $t$-table is not exact. It is reported as **between two table areas**, or as "bigger than" / "less than" the largest / smallest listed area if it falls off the page.

## Example 1B: One-Tail $t$-Test

Same question as Example 1A, but $\sigma$ is unknown.

**Step 1.**

$$
H_0: \mu = 35.44 \qquad\qquad H_a: \mu > 35.44 \qquad\qquad \alpha = 0.05
$$

**Step 2.** $n = 30$, $\bar{x} = 38$, and suppose $s = 4.5$ (made up).

**Step 3.** We cannot place 38 on a $z$ curve. Use a $t$ curve with

$$
df = n - 1 = 30 - 1 = 29
$$

$35.44$ sits at the center, $0$. The test statistic is

$$
t = \frac{38 - 35.44}{4.5/\sqrt{30}} = \frac{2.56}{0.8216} \approx \mathbf{3.116}
$$

**Step 4.** Find the $p$-value. Go to row $df = 29$. The value 3.116 is not in the table, so bracket it with the neighbors:

| $t$ in row 29 | Upper tail area |
|---|---|
| 2.756 | 0.005 |
| **3.116 (ours)** | between |
| 3.659 | 0.0005 |

> *[Sketch: $t$ curve with 3.116 marked between 2.756 and 3.659; right-tail area shaded.]*

Since 3.116 lies between 2.756 and 3.659, the area to its right lies between the two areas:

$$
0.0005 < p\text{-value} < 0.005
$$

The answer on exams must be in this "between" form (or "$> 0.2$" / "$< 0.0005$" if off the page). Exam problems will not be ones that need technology for an exact value.

**Step 5.** $p\text{-value} \leq 0.05$, so **reject $H_0$**.

**Step 6.** We have sufficient evidence that $\mu$ is larger than 35.44 at the $\alpha = 0.05$ level of significance.

## Example 1C: Two-Tail $t$-Test

Same numbers, but now we ask whether the mean is **different** from 35.44. Only the hypotheses change.

$$
H_0: \mu = 35.44 \qquad\qquad H_a: \mu \neq 35.44
$$

$\alpha$, the data, and $t = 3.116$ with $df = 29$ stay the same.

Because $H_a$ allows the mean to be higher or lower, we cannot only ask about 38 and above. The observed $\bar{x} = 38$ is $2.56$ units from 35.44, so we want the probability of a result at least that far away in **either direction**:

$$
\bar{x} \geq 38 \quad\text{or}\quad \bar{x} \leq 35.44 - 2.56 = 32.88
$$

> *[Sketch: $t$ curve with both tails shaded, one beyond $+3.116$ and one beyond $-3.116$.]*

The $p$-value is the sum of both tail areas, which are equal by symmetry, so **double** the one-tail area:

$$
2(0.0005) < p\text{-value} < 2(0.005) \quad\Longrightarrow\quad \mathbf{0.001 < p\text{-value} < 0.01}
$$

Interpretation: the $p$-value is the probability of getting an $\bar{x}$ at least $2.56$ units away from 35.44 in magnitude, regardless of direction.

Since $p\text{-value} \leq 0.05$, **reject $H_0$**: we have sufficient evidence that $\mu$ is not equal to 35.44 at the $\alpha = 0.05$ level of significance.

## Confidence Intervals

The confidence interval works the same way as before, except that $1.96$ (the $z$ critical value) is replaced by a $t$ score from the $t$-table (with $df = n - 1$).

---

## Key Takeaways

### The six steps

| Step | What to do | Example 1A ($\sigma$ known) | Example 1B ($\sigma$ unknown) |
|---|---|---|---|
| 1 | State $H_0$, $H_a$, choose $\alpha$ | $H_0: \mu = 35.44$, $H_a: \mu > 35.44$, $\alpha = 0.05$ | Same |
| 2 | Collect data | $n = 30$, $\bar{x} = 38$ | $n = 30$, $\bar{x} = 38$, $s = 4.5$ |
| 3 | Compute test statistic | $z \approx 2.97$ | $t \approx 3.116$, $df = 29$ |
| 4 | Find $p$-value | $0.0015$ | $0.0005 < p < 0.005$ |
| 5 | Decide | $p \leq \alpha$, reject $H_0$ | $p \leq \alpha$, reject $H_0$ |
| 6 | Conclude in context, stating $\alpha$ | Sufficient evidence $\mu > 35.44$ at $\alpha = 0.05$ | Same |

### $z$ vs. $t$

| Situation | Test statistic | Table | $p$-value |
|---|---|---|---|
| $\sigma$ known | $z = \dfrac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$ | $z$-table | Exact area |
| $\sigma$ unknown | $t = \dfrac{\bar{x} - \mu_0}{s/\sqrt{n}}$, $df = n - 1$ | $t$-table | Between two table areas |

### Other ideas

| Idea | Statement |
|---|---|
| Type 1 error | Rejecting a true $H_0$; its probability is $\alpha$ |
| $s$ varies by sample | More variation for small $n$, tighter around $\sigma$ for large $n$ |
| Sample variance | $s^2 = \dfrac{\sum (x - \bar{x})^2}{n - 1}$ |
| Degrees of freedom | $df = n - 1$ (number of free deviations) |
| Why $n - 1$ | On average, $s^2 = \sigma^2$ |
| $t$ curve | Heavier tails than $z$; approaches $z$ as $df$ grows |
| One-tail test ($>$ or $<$) | $p$-value is one tail area |
| Two-tail test ($\neq$) | $p$-value is **twice** the one-tail area |

- Rejecting $H_0$ is evidence, not proof.
