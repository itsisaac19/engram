# Hypothesis Testing for the Population Mean $\mu$

**Date:** 2026-09-23

## Setup

Same Exam 1 population as the confidence interval demo.

- Population standard deviation: $\sigma = 4.72$ points
- Population mean: $\mu$ = unknown
- The population distribution of exam scores is **left skewed**

Hypothesis testing is another way to learn about $\mu$, besides building a confidence interval.

## The Question

Is $\mu > 34$? Can we find enough evidence that the population mean exam score is greater than 34?

**Approach:** Assume the mean is exactly 34 and see how surprising our sample would be under that assumption.

$$
H_0: \mu = 34 \qquad\qquad H_a: \mu > 34
$$

## Sampling Distribution of $\bar{x}$

Collect a sample of $n = 30$ exams.

Even though the population is left skewed, the sampling distribution of the sample mean $\bar{x}$ will be approximately **normal** (Central Limit Theorem). Under the assumption $\mu = 34$:

$$
\bar{x} \sim N\!\left(\mu_{\bar{x}} = 34,\; \sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}} = \frac{4.72}{\sqrt{30}}\right)
$$

> *[Sketch: normal bell curve for $\bar{x}$ with the center tick labeled 34.]*

## The Observed Sample

Suppose the sample gives $\bar{x} = 35.38$.

**Key question:** How unlikely is it to get $\bar{x} = 35.38$ if the true mean really is 34?

To answer this, we need to know where $35.38$ falls on the bell curve, i.e. how far it is from $\mu = 34$ in standard error units.

## Computing the $z$-score

$$
z = \frac{\bar{x} - \mu_{\bar{x}}}{\sigma_{\bar{x}}}
$$

$$
z = \frac{35.38 - 34}{4.72 / \sqrt{30}} = \frac{1.38}{0.8618} \approx 1.601
$$

So $\bar{x} = 35.38$ sits about $1.6$ standard errors above 34. By the empirical rule, that is just outside the region covered by $68\% + 13.5\%$ (roughly $\mu + 1.5$ standard deviations).

## The Tail Probability

> *[Sketch: same bell curve, with the area to the right of $\bar{x} = 35.38$ shaded blue.]*

The shaded tail area is the probability of getting $\bar{x} = 35.38$ **or higher** if 34 really is the mean:

$$
P(\bar{x} \geq 35.38 \mid \mu = 34) = P(Z \geq 1.601)
$$

From the $z$-table, the upper tail area for $z = 1.601$ is $0.0548$.

$$
P(Z \geq 1.601) \approx 0.0548
$$

**Answer:** There is about a **5.48% chance** of observing a sample mean of 35.38 or higher if the true population mean is 34. This tail area is the **$p$-value** of the test.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H_0$ | Null hypothesis (the assumed value, $\mu = 34$) |
| $H_a$ | Alternative hypothesis (what we are looking for evidence of, $\mu > 34$) |
| $\mu_{\bar{x}}$ | Mean of the sampling distribution of $\bar{x}$; equals $\mu$ under $H_0$ |
| $\sigma_{\bar{x}} = \sigma / \sqrt{n}$ | Standard error of the mean |
| $z = \dfrac{\bar{x} - \mu_{\bar{x}}}{\sigma_{\bar{x}}}$ | Test statistic: how many standard errors $\bar{x}$ is from the assumed mean |
| $p$-value | Probability of a result at least as extreme as $\bar{x}$, assuming $H_0$ is true |
