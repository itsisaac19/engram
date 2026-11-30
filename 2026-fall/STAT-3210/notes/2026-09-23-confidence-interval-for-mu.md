# Confidence Interval for the Population Mean $\mu$ (Excel Demo)

**Date:** 2026-09-23

## Setup

Pretend we cannot access all of the exam scores.

- Population size: $N = 161$ exams
- Parameter of interest: $\mu$ = population mean exam score
- Given population standard deviation: $\sigma = 4.72$ points

**Goal:** construct a 95% confidence interval for $\mu$.

## Formula for a 95% CI for $\mu$

$$
\bar{x} \pm 1.96 \cdot \sigma_{\bar{x}}, \qquad \sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}}
$$

where

- $\bar{x}$ = sample mean computed from a sample of size $n$
- $\sigma_{\bar{x}}$ = standard error of the sample mean (standard deviation divided by $\sqrt{n}$)

### Where does 1.96 come from?

It comes from the standard normal (bell) curve. A 95% confidence level leaves $1 - 0.95 = 0.05$ in the tails, or $0.025$ on each side. Looking up these tail areas on the $z$-table gives $z = -1.96$ and $z = 1.96$.

$$
P(-1.96 < Z < 1.96) = 0.95
$$

## Steps for the Demo

1. Determine a sample size $n$.
2. Use $n = 30$.
3. Compute the sample mean from those 30 exams: $\bar{x} = 35.38$. Plug into the formula:
   $$
   35.38 \pm 1.96 \cdot \frac{4.72}{\sqrt{30}}
   $$
4. Lower bound: $35.38 - 1.96 \cdot \frac{4.72}{\sqrt{30}} \approx 33.69$
5. Upper bound: $35.38 + 1.96 \cdot \frac{4.72}{\sqrt{30}} \approx 37.07$
6. **Interpretation:** We are 95% confident that the population mean exam score is between 33.69 and 37.07 points.

## 98% Confidence Interval

Same procedure, but with a different critical value. A 98% confidence level leaves $0.01$ in each tail, and the $z$-table gives $z = 2.33$:

$$
\bar{x} \pm 2.33 \cdot \sigma_{\bar{x}}
$$

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mu$ | Population mean |
| $\sigma$ | Population standard deviation |
| $n$ | Sample size |
| $\bar{x}$ | Sample mean (computed using $n$ observations) |
| $\sigma_{\bar{x}} = \sigma / \sqrt{n}$ | Standard error of the mean |
| $z^*$ | Critical value from the $z$-table (1.96 for 95%, 2.33 for 98%) |

General form:

$$
\bar{x} \pm z^* \cdot \frac{\sigma}{\sqrt{n}}
$$
