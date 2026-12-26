# How much can an average vary?

**STAT C1000 · Shasta College · Module 1 · Section 6–3**

*The sampling distribution of the sample mean and the Central Limit Theorem*

## 1. Predict before you calculate

A help desk has an average wait of 10 minutes. A few visitors wait a very long time. **Which would surprise you more, an average wait above 15 minutes for 5 visitors or for 80?** Record your prediction and one reason.

In about 25 minutes, you’ll build a sampling distribution, investigate what changes its center, spread and shape, and use the results to revisit your prediction.

**Text activity.** Use the fixed results below. Record answers in your notes.

## 2. Build the distribution by hand

Return to **Example 6-3-4**. Four students scored 2, 4, 6, and 8 points on an eight-point quiz.

Consider all possible random samples of size $n=2$ drawn **with replacement** from this population of four quiz scores.

Each score is equally likely to be selected on each draw. Because sampling is performed with replacement, the same score may be selected twice.

One ordered pair, $(2,8)$, gives one sample mean, $\bar x=(2+8)/2=5$. Does $(8,2)$ give a different sample? A different mean?

**Before checking**, list all pairs that give a mean of 5. What fraction of the $4^2=16$ equally likely pairs do they represent?

**All 16 sample means** · Rows give the first score and columns give the second.

| First / second | 2 | 4 | 6 | 8 |
|---|---:|---:|---:|---:|
| 2 | 2 | 3 | 4 | 5 |
| 4 | 3 | 4 | 5 | 6 |
| 6 | 4 | 5 | 6 | 7 |
| 8 | 5 | 6 | 7 | 8 |

**Exact sampling distribution**

| Sample mean | Frequency | Probability |
|---:|---:|---:|
| 2 | 1 | 6.25% |
| 3 | 2 | 12.50% |
| 4 | 3 | 18.75% |
| 5 | 4 | 25.00% |
| 6 | 3 | 18.75% |
| 7 | 2 | 12.50% |
| 8 | 1 | 6.25% |

Mean of all 16 means = **5** · Standard deviation = **1.581** points.

The **sampling distribution of the sample mean** gives the possible sample means and their probabilities for a fixed sample size $n$. We just found the exact distribution for $n=2$.

For $n=30$, there are $4^{30}$ ordered samples. How could we learn about their means without listing every sample?

## 3. Explore four populations

Each simulated sample contains $n$ independent draws. We repeat the process $B$ times and keep one mean per sample.

| Population | What a single draw represents | Mean | SD |
|---|---|---:|---:|
| Quiz scores | One of four equally likely scores | 5 | $\sqrt{5}$ |
| Waiting times | One wait in minutes, exponential with a long right tail | 10 | 10 |
| Normal | A value from a symmetric bell-shaped distribution | 0 | 1 |
| Bimodal | A value from a distribution with two peaks | 0 | 1 |

Read the results below for 10,000 samples per row. For quiz scores, compare the simulated values at $n=2$ with the exact values. As $n$ rises from 1 to 2 to 30, the shape changes from uniform to triangular to roughly bell-shaped. Normal sample means remain normal for every sample size. The bimodal population has two peaks that give way to one central mound in the distribution of means. Can two populations with different shapes have the same mean and SD?

| Population | n | Simulated mean | Simulated SD |
|---|---:|---:|---:|
| Quiz scores | 1 | 5.010 | 2.221 |
| Quiz scores | 2 | 5.003 | 1.557 |
| Quiz scores | 5 | 5.001 | 1.002 |
| Quiz scores | 10 | 4.996 | 0.703 |
| Quiz scores | 30 | 4.998 | 0.407 |
| Normal | 1 | 0.011 | 1.004 |
| Normal | 2 | 0.012 | 0.713 |
| Normal | 5 | 0.010 | 0.452 |
| Normal | 10 | 0.004 | 0.318 |
| Normal | 30 | -0.001 | 0.183 |
| Bimodal | 1 | 0.012 | 0.999 |
| Bimodal | 2 | 0.002 | 0.704 |
| Bimodal | 5 | 0.003 | 0.446 |
| Bimodal | 10 | -0.001 | 0.314 |
| Bimodal | 30 | 0.001 | 0.181 |

## 4. Change one thing at a time

At the help desk, individual waits have a long right tail. The population mean and standard deviation are both 10 minutes. Each table below summarizes **sample means**, in minutes.

### A. Change the number of repetitions B

**Keep $n=5$ visitors per sample.** Each sample produces one average. Look at the first 100 averages, then the first 1,000, then all 10,000 from the same simulation.

**Predict.** Will increasing $B$ make the averages cluster more tightly around 10, or will it help us see their distribution more clearly?

P10, the median and P90 mark the 10th, 50th and 90th percentiles of the sample means. The middle 80% lies approximately between P10 and P90. Compare the gaps on each side of the median to assess symmetry.

**Run 1**

| B | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD | P10 | Median | P90 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 | 9.707 | 10.000 | 4.362 | 4.472 | 5.06 | 8.60 | 15.78 |
| 1,000 | 10.205 | 10.000 | 4.450 | 4.472 | 5.06 | 9.64 | 16.38 |
| 10,000 | 10.009 | 10.000 | 4.446 | 4.472 | 4.90 | 9.36 | 15.99 |

**Run 2**

| B | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD | P10 | Median | P90 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 | 10.553 | 10.000 | 4.705 | 4.472 | 4.18 | 10.39 | 17.22 |
| 1,000 | 9.792 | 10.000 | 4.369 | 4.472 | 4.60 | 9.22 | 15.74 |
| 10,000 | 10.069 | 10.000 | 4.462 | 4.472 | 4.91 | 9.49 | 16.13 |

Compare the two runs at each B. Which simulated mean and SD change most between runs? Which theoretical values stay fixed? At 10,000 repetitions, which side of the median has the longer gap?

### B. Change the sample size n

**Keep $B=10{,}000$ samples.** Each panel contains the same number of averages. Each average now uses 1, 5, 30 or 80 visitors.

**Predict.** What will happen to the spread of the averages as each one includes more visitors?

**Run 1**

| n | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD | P10 | Median | P90 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10.159 | 10.000 | 10.167 | 10.000 | 1.08 | 6.98 | 23.61 |
| 5 | 10.009 | 10.000 | 4.446 | 4.472 | 4.90 | 9.36 | 15.99 |
| 30 | 9.989 | 10.000 | 1.812 | 1.826 | 7.73 | 9.88 | 12.35 |
| 80 | 9.996 | 10.000 | 1.113 | 1.118 | 8.60 | 9.96 | 11.44 |

**Run 2**

| n | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD | P10 | Median | P90 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 9.941 | 10.000 | 9.999 | 10.000 | 1.02 | 6.91 | 22.99 |
| 5 | 10.069 | 10.000 | 4.462 | 4.472 | 4.91 | 9.49 | 16.13 |
| 30 | 10.008 | 10.000 | 1.827 | 1.826 | 7.76 | 9.89 | 12.41 |
| 80 | 10.018 | 10.000 | 1.120 | 1.118 | 8.60 | 9.97 | 11.48 |

**Observe**

1. **Center.** Where are the means centered for all four sample sizes?
2. **Spread.** Compare the theoretical SD at 5 and 80 visitors. By what factor does it shrink?
3. **Shape.** Compare the right tail at 1, 30 and 80 visitors. Which distribution is becoming more symmetric? What happens to the distribution of individual waits?

**Explore**

Compare Run 1 and Run 2 at each sample size. Use the interval from P10 to P90 to compare spread and the distances on either side of the median to assess symmetry. Do your observations about center, spread, and shape remain consistent?

**Explain**

Why does the sampling distribution of the sample mean have less variability when $n=80$ than when $n=5$, even though both simulations use 10,000 repetitions?

## 5. Connect the simulation to theory

Assume independent observations from the same population with mean $\mu$ and finite, positive standard deviation $\sigma$. Sampling with replacement from our four quiz scores satisfies these conditions.

**What changed in Section 4?**

- More repetitions ($B$) generally give more stable estimates of the same sampling distribution. Random variation can still move an estimate farther from its target on an individual run.
- Larger samples ($n$) keep the center fixed and reduce the spread. For waiting times, the distribution of the averages also becomes more nearly bell-shaped. The individual waits remain right-skewed.

**Center.** The mean of the sample means equals the population mean.

$$\boxed{\mu_{\bar X}=\mu}$$

**Spread.** The standard deviation of the sample means is called the **standard error of the sample mean**.

$$\boxed{\sigma_{\bar X}=\frac{\sigma}{\sqrt{n}}}$$

Both properties hold for **every sample size**. The exact distribution accounts for all possible samples and their probabilities. The simulation estimates these properties from $B$ random samples. Even with $B=10{,}000$, small differences are expected.

**Shape · The Central Limit Theorem**

- If the population is normal, $\bar X$ is exactly normal for every $n$.
- For a nonnormal population, the distribution of $\bar X$ becomes approximately normal as $n$ grows. In STAT C1000 we use **$n\geq 30$ as a rule of thumb**. Some populations need fewer observations. Strong skewness or extreme values can require more.

In the notation of Section 6–3, the normal model uses the mean and standard deviation as its two parameters.

$$\bar X\ \overset{\text{approx.}}{\sim}\ N\!\left(\mu,\frac{\sigma}{\sqrt{n}}\right)$$

**Check yourself before reading the explanation**

1. If $B=10{,}000$ and $n=20$, how many sample means and individual waits are generated?
2. Which change halves the standard error, increasing $B$ from 100 to 10,000 or increasing $n$ from 5 to 20?
3. Does increasing $n$ make individual waits normally distributed?

**Check your reasoning.** Each mean uses one sample. With 10,000 samples of size 20, there are 10,000 means and 200,000 individual waits. Changing the number of repetitions helps estimate the shape more precisely. Increasing the sample size from 5 to 20 divides the standard error by two, from about 4.47 to 2.24 minutes. The underlying waits still have a long right tail.

## 6. Return to the help desk

Would an average above 15 minutes surprise you more for 5 or 80 visitors? Support your answer with one numerical comparison and explain how the shape changes. Revisit your opening prediction.

**Exit question.** A classmate says, “If I simulate 10,000 samples of size 5, the sample means must be normally distributed.” How would you respond?

Save your notes and follow your instructor’s directions in Canvas. This activity does not submit your work automatically.





---

### Adaptation and acknowledgments

Adapted and expanded by Jun Ma, Ph.D., Department of Mathematics, Shasta College.

This activity builds on [El Camino College’s Sampling Distributions & Central Limit Theorem](https://ds-modules.github.io/ecc-textbook/sampling-distribution/) by the UC Berkeley Data Science Modules team. The original credits Professor Alice Martinez and developers James Geronimo, Mark Barranda and Rinrada Maneenop. [BSD 3-Clause notice](LICENSE-el-camino.txt).

The Shasta College adaptation connects Example 6-3-4 to four population models, adjustable simulations and guided questions.
