# How much can an average vary?

**STAT C1000 · Shasta College · Module 1 · Section 6–3**

*The sampling distribution of the sample mean and the Central Limit Theorem*

## 1. Predict before you calculate

A help desk has an average wait of 10 minutes. A few visitors wait a very long time. **Which would surprise you more, an average wait above 15 minutes for 5 visitors or for 80?** Record your prediction and one reason.

In about 25 minutes, you’ll build a sampling distribution, investigate what changes its center, spread and shape, and use the results to revisit your prediction.

**Text activity.** Use the fixed results below. Record answers in your notes.

## 2. Build the distribution by hand

Return to **Example 6-3-4** on pages 8–9. Four students scored 2, 4, 6 and 8 points. Select a student at random, record the score, replace the name and draw again. Each student is equally likely on each draw.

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

Use the table in Section 4. For quiz scores at $n=2$, compare the simulated mean and SD with the exact values. For the normal and bimodal populations, compare the SDs at $n=1,5,30$. At $n=1$ the means have the original population shape. The normal model remains bell-shaped for every size. The two peaks of the bimodal model give way to a roughly bell-shaped distribution of means as $n$ grows. Can the SD alone tell you which population has two peaks?

## 4. Change one thing at a time

Use **Waiting times** for both experiments.

**A · Change the number of repetitions.** Keep $n=5$. Try $B=100$, $1{,}000$ and $10{,}000$. Record the simulated SD and theoretical SD each time. Which changes? Why might the simulated SD occasionally move farther from the theoretical value?

**B · Change the sample size.** Keep $B=10{,}000$. Try $n=1,5,30,80$. Describe the center, spread and shape of the means. Does the population change?

**Fixed results.** Each row summarizes sample means from one reproducible run. P10 and P90 are the 10th and 90th percentiles. For waiting times, compare the distance from P10 to the median with the distance from the median to P90 at $n=1$ and $80$. What happens to the right tail?

| Population | n | B | Simulated mean | Simulated SD | Theoretical SD | P10 | Median | P90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Quiz scores | 1 | 10,000 | 5.010 | 2.221 | 2.236 | 2.00 | 6.00 | 8.00 |
| Quiz scores | 2 | 10,000 | 5.003 | 1.557 | 1.581 | 3.00 | 5.00 | 7.00 |
| Quiz scores | 5 | 10,000 | 5.001 | 1.002 | 1.000 | 3.60 | 5.20 | 6.40 |
| Quiz scores | 30 | 10,000 | 4.998 | 0.407 | 0.408 | 4.47 | 5.00 | 5.53 |
| Waiting times | 1 | 10,000 | 10.159 | 10.167 | 10.000 | 1.08 | 6.98 | 23.61 |
| Waiting times | 2 | 10,000 | 10.021 | 7.062 | 7.071 | 2.67 | 8.40 | 19.32 |
| Waiting times | 5 | 100 | 9.707 | 4.362 | 4.472 | 5.06 | 8.60 | 15.78 |
| Waiting times | 5 | 1,000 | 10.205 | 4.450 | 4.472 | 5.06 | 9.64 | 16.38 |
| Waiting times | 5 | 10,000 | 10.009 | 4.446 | 4.472 | 4.90 | 9.36 | 15.99 |
| Waiting times | 10 | 10,000 | 10.000 | 3.104 | 3.162 | 6.30 | 9.66 | 14.13 |
| Waiting times | 20 | 10,000 | 10.004 | 2.211 | 2.236 | 7.28 | 9.87 | 12.91 |
| Waiting times | 30 | 10,000 | 9.989 | 1.812 | 1.826 | 7.73 | 9.88 | 12.35 |
| Waiting times | 50 | 10,000 | 9.995 | 1.413 | 1.414 | 8.23 | 9.94 | 11.83 |
| Waiting times | 80 | 10,000 | 9.996 | 1.113 | 1.118 | 8.60 | 9.96 | 11.44 |
| Normal | 1 | 10,000 | 0.011 | 1.004 | 1.000 | -1.27 | -0.00 | 1.31 |
| Normal | 2 | 10,000 | 0.012 | 0.713 | 0.707 | -0.90 | 0.01 | 0.92 |
| Normal | 5 | 10,000 | 0.010 | 0.452 | 0.447 | -0.57 | 0.01 | 0.60 |
| Normal | 30 | 10,000 | -0.001 | 0.183 | 0.183 | -0.23 | -0.00 | 0.24 |
| Bimodal | 1 | 10,000 | 0.012 | 0.999 | 1.000 | -1.19 | 0.32 | 1.19 |
| Bimodal | 2 | 10,000 | 0.002 | 0.704 | 0.707 | -1.01 | 0.00 | 1.01 |
| Bimodal | 5 | 10,000 | 0.003 | 0.446 | 0.447 | -0.59 | 0.00 | 0.60 |
| Bimodal | 30 | 10,000 | 0.001 | 0.181 | 0.183 | -0.23 | 0.00 | 0.24 |

## 5. Connect the simulation to theory

Assume independent observations from the same population with mean $\mu$ and finite, positive standard deviation $\sigma$. Sampling with replacement from our four quiz scores satisfies these conditions.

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
