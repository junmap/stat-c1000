
# How much can an average vary?
**STAT C1000  ·  Interactive Learning Module 1  ·  Shasta College**

*The sampling distribution of the sample mean and the Central Limit Theorem*  
Allow 15–20 minutes. Use your notes to record predictions and results. No programming is needed.

A help desk has an average wait of 10 minutes. Some people get help right away. A few wait a very long time. **Would you be more surprised by an average wait above 15 minutes for 5 visitors or for 80 visitors?** Write your prediction and give one reason.

**Text version** · Complete the same investigation with the results below. No JupyterHub session is needed. Record your answers on paper or in a text document.

## 1. One sample, one average

Suppose you roll a fair die five times and get 4, 1, 1, 3, 2. Compute the mean. How many entries does this set of five rolls contribute to a histogram of sample means? Predict the center if you repeat the experiment 10,000 times.

The **sampling distribution of the sample mean** describes the averages we could get and their probabilities when we take independent samples of a given size from the same population. Simulations approximate that distribution.

## 2. Change one thing at a time

**n** is the number of observations in each average. **B** is the number of averages simulated. The fair die has six equally likely outcomes and mean 3.5. Waiting times follow a right-skewed exponential model with mean and standard deviation both equal to 10 minutes.

The table shows one reproducible simulation. SD of means measures the spread of the simulated averages. True SE is the theoretical standard deviation of the sample mean. P10 and P90 mark the 10th and 90th percentiles. About 80% of averages lie between the two.

### Fair die

| n | B | Mean of means | SD of means | True SE | P10 | Median | P90 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10,000 | 3.505 | 1.702 | 1.708 | 1.00 | 4.00 | 6.00 |
| 5 | 100 | 3.474 | 0.722 | 0.764 | 2.60 | 3.60 | 4.40 |
| 5 | 10,000 | 3.497 | 0.768 | 0.764 | 2.60 | 3.40 | 4.40 |
| 20 | 10,000 | 3.495 | 0.376 | 0.382 | 3.00 | 3.50 | 4.00 |
| 80 | 10,000 | 3.499 | 0.190 | 0.191 | 3.26 | 3.50 | 3.74 |

### Waiting times

| n | B | Mean of means | SD of means | True SE | P10 | Median | P90 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10,000 | 10.159 | 10.167 | 10.000 | 1.08 | 6.98 | 23.61 |
| 5 | 100 | 9.707 | 4.362 | 4.472 | 5.06 | 8.60 | 15.78 |
| 5 | 10,000 | 10.009 | 4.446 | 4.472 | 4.90 | 9.36 | 15.99 |
| 20 | 10,000 | 10.004 | 2.211 | 2.236 | 7.28 | 9.87 | 12.91 |
| 80 | 10,000 | 9.996 | 1.113 | 1.118 | 8.60 | 9.96 | 11.44 |

## 3. Compare the results

1. For a fair die and n = 5, compare B = 100 with B = 10,000. What changes? What stays the same?
2. For waiting times and B = 10,000, compare n = 1, 5, 20 and 80. Describe the center and spread. What happens to the width of the middle 80%?
3. At n = 1 the right side of that interval extends much farther from the median than the left side. Compare both distances for n = 80. What does this suggest about the shape?


## 4. Connect the experiment to the theorem
For independent observations from the same distribution with finite mean $\mu$ and finite, positive standard deviation $\sigma$, the sample mean $\bar X$ has

$$E(\bar X)=\mu,\qquad SE(\bar X)=\frac{\sigma}{\sqrt n}.$$

These two relationships hold for every sample size. The **Central Limit Theorem** describes the shape. As $n$ grows, the distribution of the standardized sample mean approaches the standard normal distribution. For sufficiently large $n$, a normal model with mean $\mu$ and standard deviation $\sigma/\sqrt n$ can approximate the distribution of sample means.

A more skewed population may require a larger sample. There is no single cutoff that works for every distribution. If the population itself is normal, the sample mean is normal for every $n$.

**Check yourself before revealing the explanation.**

1. With $B=10{,}000$ and $n=20$, how many sample means are there? How many individual waits?
2. Which change halves the standard error, increasing $B$ from 100 to 10,000 or increasing $n$ from 5 to 20? Justify your choice.
3. Does a large sample size make individual waiting times normally distributed?

<details>
<summary>Check your reasoning after you answer</summary>

There are 10,000 sample means and 200,000 individual waits. Quadrupling n halves the standard error because the square root of n doubles. More repetitions improve the simulation estimate. Individual wait times still have the same right-skewed distribution.

</details>


## 5. Return to the help desk
Would an average above 15 minutes be more surprising for 5 or 80 visitors? In two sentences, use one numerical comparison and describe what happens to the shape. Explain whether your initial prediction changed.

Save your work and return to Canvas. Follow your instructor’s directions for any response. Opening or saving this activity does not submit your work to Canvas.


---

*Source credit.* The fair-die investigation builds on [El Camino College’s Sampling Distributions & Central Limit Theorem](https://ds-modules.github.io/ecc-textbook/sampling-distribution/) by the UC Berkeley Data Science Modules team. Professor Alice Martinez and developers James Geronimo, Mark Barranda and Rinrada Maneenop are credited in the original. This Shasta version adds a waiting-time model, adjustable simulations and new questions. [BSD 3-Clause notice](LICENSE-el-camino.txt).
