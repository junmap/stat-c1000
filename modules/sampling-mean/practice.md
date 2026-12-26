# How Much Can an Average Vary?

**STAT C1000 · Shasta College · Interactive Learning Module**

*The Sampling Distribution of the Sample Mean and the Central Limit Theorem*

**Estimated time** · 30–45 minutes

## 1. Predict Before You Calculate

### How Busy Is the Starbucks in Our Library?

The Starbucks in the Shasta College Library is a popular gathering place for students. Imagine you’re studying nearby for your statistics exam. Two customers arrive just seconds apart. Then more than 30 minutes pass before anyone else shows up.

Suppose that during quieter afternoon hours, the time between arrivals averages **10 minutes**. Count a group of friends arriving together as one arrival. Each **waiting time** measures the gap from one arrival to the next.

Two students wonder whether business has slowed down. They independently record waiting times during comparable afternoon hours.

- **Student A** records 5 waiting times.
- **Student B** records 80 waiting times across several afternoons.

Both students report an average time between arrivals of **more than 15 minutes**.

**If the usual arrival rate hasn’t changed, which student’s result would surprise you more? Why?**

Record your prediction and one reason before examining the results.

### What Will You Learn?

By the end of this activity, you’ll be able to

- Explain how repeated samples produce a sampling distribution.
- Describe how sample size affects the center, spread, and shape of the distribution of sample means.
- Distinguish between taking larger samples and drawing more samples.
- Use the Central Limit Theorem and standard errors to interpret the Starbucks results.

**Text activity.** Use the fixed results below. Record your responses on paper or in a document.

## 2. Build the Distribution by Hand

Before we address the Starbucks question, let’s explore a simpler example to understand how a sampling distribution is formed.

Waiting times can take infinitely many possible values, making it impossible to list every possible sample. Instead, consider a small population of four quiz scores.

Four students scored 2, 4, 6, and 8 points on an eight-point quiz. Suppose we randomly select two scores from this population **with replacement**. This means that after selecting the first score, we return it to the population before selecting the second score.

Each score is equally likely to be selected on each draw, and the same score may be selected twice.

With only four possible scores, we can list all $4^2=16$ equally likely ordered samples of size $n=2$ and calculate their sample means.

For example, the ordered pair $(2,8)$ gives a sample mean of

$$
\bar{x}=\frac{2+8}{2}=5.
$$

Would $(8,2)$ give a different ordered sample? A different sample mean?

**Before checking**, list all ordered pairs that give a sample mean of 5. What fraction of the 16 equally likely ordered samples do they represent?

Understanding how these sample means form a sampling distribution will help us see what the computer is doing when we simulate thousands of samples later in this module.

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

**Why do different samples give the same mean?**

The ordered samples $(2,8)$ and $(8,2)$ differ because the scores appear in a different order. Their sum is the same, so both means equal 5.

Four ordered pairs give a mean of 5. They are $(2,8)$, $(4,6)$, $(6,4)$, and $(8,2)$. Each of the 16 ordered pairs is equally likely, so

$$
P(\bar X=5)=\frac{4}{16}=0.25.
$$

The **sampling distribution of the sample mean** gives the possible sample means and their probabilities for a fixed sample size $n$. We just found the exact distribution for $n=2$.

For $n=30$, there are $4^{30}$ ordered samples. How could we learn about their means without listing every sample?

## 3. Explore Different Populations

In the previous section, we constructed a sampling distribution by hand from a small population. However, as the sample size increases, listing every possible sample quickly becomes impractical.

By repeatedly drawing random samples and calculating their means, we can use computer simulations to approximate the sampling distribution without having to examine every possible sample.

We’ll also use simulations to explore a broader question.

**How does the shape of a population affect the distribution of sample means?**

We’ll investigate four different populations and observe what happens to the center, spread, and shape of their sampling distributions as the sample size increases.

### 3A. Explore the Sampling Distribution

| Population | What a single draw represents | Mean | SD |
|---|---|---:|---:|
| Quiz scores | One of four equally likely scores | 5 | $\sqrt{5}$ |
| Waiting times | Minutes between Starbucks arrivals, exponential with a long right tail | 10 | 10 |
| Normal | A value from a symmetric bell-shaped distribution | 0 | 1 |
| Bimodal | A value from a distribution with two peaks | 0 | 1 |

#### Understanding the Simulation

Before you begin, let's distinguish between three important terms:

- **An observation** is a single value drawn from a population.
- **A sample** is a collection of $n$ observations drawn from a population.
- **A sample mean** is the average of the $n$ observations in a sample.

In the simulation:

- **Sample size $n$** is the number of observations in each sample.
- **Repetitions $B$** is the number of random samples drawn. Each sample produces one sample mean.

**Example.** If $n=5$ and $B=1{,}000$, the simulation draws 1,000 random samples, each containing 5 observations. This produces 1,000 sample means from a total of 5,000 individual observations.

#### Explore on Your Own

Choose a population and a sample size $n$. Each row summarizes $B=10{,}000$ sample means. Try all four populations in any order. No written responses are required in this section.

- **Center** — Compare the simulated mean with the theoretical mean $\mu_{\bar X}$.
- **Spread** — Compare the simulated SD with the theoretical SD $\sigma_{\bar X}$.
- **Shape** — Use the descriptions below to compare the means with the original population.

For another comparison, look at the two runs in Section 4A to see how the results vary with the number of repetitions.

#### Quiz scores

At $n=1$, the four scores are equally likely. At $n=2$, the means form a triangular pattern. At $n=30$, the overall shape is roughly bell-shaped.

| n | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD |
|---:|---:|---:|---:|---:|
| 1 | 5.010 | 5.000 | 2.221 | 2.236 |
| 2 | 5.003 | 5.000 | 1.557 | 1.581 |
| 5 | 5.001 | 5.000 | 1.002 | 1.000 |
| 10 | 4.996 | 5.000 | 0.703 | 0.707 |
| 30 | 4.998 | 5.000 | 0.407 | 0.408 |

#### Waiting times

At $n=1$, most waits are short and a long tail extends to the right. The means at $n=5$ still have a right tail. At $n=30$, the means are more symmetric.

| n | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD |
|---:|---:|---:|---:|---:|
| 1 | 10.159 | 10.000 | 10.167 | 10.000 |
| 2 | 10.021 | 10.000 | 7.062 | 7.071 |
| 5 | 10.009 | 10.000 | 4.446 | 4.472 |
| 10 | 10.000 | 10.000 | 3.104 | 3.162 |
| 30 | 9.989 | 10.000 | 1.812 | 1.826 |

#### Normal

The bell shape persists at every sample size. The distribution narrows as each average includes more observations.

| n | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD |
|---:|---:|---:|---:|---:|
| 1 | 0.011 | 0.000 | 1.004 | 1.000 |
| 2 | 0.012 | 0.000 | 0.713 | 0.707 |
| 5 | 0.010 | 0.000 | 0.452 | 0.447 |
| 10 | 0.004 | 0.000 | 0.318 | 0.316 |
| 30 | -0.001 | 0.000 | 0.183 | 0.183 |

#### Bimodal

**Something to try.** Compare $n=1$, 5, 30 and 80 with $B=10{,}000$. What happens to the two peaks in the distribution of sample means? Does the original population change?

At $n=1$, there are two peaks. At $n=2$, a central peak appears between two smaller ones. By $n=30$, the means form a single central mound. At $n=80$, that mound is narrower. The original population still has two peaks.

| n | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD |
|---:|---:|---:|---:|---:|
| 1 | 0.012 | 0.000 | 0.999 | 1.000 |
| 2 | 0.002 | 0.000 | 0.704 | 0.707 |
| 5 | 0.003 | 0.000 | 0.446 | 0.447 |
| 10 | -0.001 | 0.000 | 0.314 | 0.316 |
| 30 | 0.001 | 0.000 | 0.181 | 0.183 |
| 80 | 0.000 | 0.000 | 0.112 | 0.112 |

### 3B. Watch the Sampling Distribution Develop

In 3A you saw the distribution of sample means. How does a single sample contribute to that graph?

**Follow one sample.** Imagine the population at the top, a number line in the middle and a frequency graph at the bottom. With $n=2$, scores 2 and 8 land on the line. They move to their average, 5. The bar at 5 gains **one count**. We need at least two sample means to calculate their sample SD.

**Build the distribution.** Follow the first five samples of an illustrative sequence. Each pair is drawn with replacement. Predict the next bar before checking the last column.

| Sample | Scores | Sample mean | Updated count for this mean |
|---:|---|---:|---|
| 1 | 2, 8 | 5 | 1 at 5 |
| 2 | 4, 4 | 4 | 1 at 4 |
| 3 | 6, 8 | 7 | 1 at 7 |
| 4 | 4, 6 | 5 | 2 at 5 |
| 5 | 2, 4 | 3 | 1 at 3 |

The five samples contain ten observations and contribute five means. Which mean occurs most often? The next 995 samples are simulated. Each column labeled 2 through 8 counts occurrences of that sample mean. Compare the counts below with the 16 ordered pairs in Section 2.

| Repetitions | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 1 | 1 | 2 | 0 | 1 | 0 |
| 10 | 0 | 3 | 3 | 2 | 1 | 1 | 0 |
| 100 | 6 | 8 | 27 | 22 | 20 | 12 | 5 |
| 1000 | 60 | 129 | 178 | 242 | 199 | 127 | 65 |

**Explore freely.** Return to the four tables in 3A. Compare one observation per sample with 5 or 30. How would the bottom graph change? The top graph still describes the same population.

**Key idea.** Each sample contributes one mean to the bottom graph. As more means accumulate, the graph gives us a clearer picture of the sampling distribution.

## 4. Change One Thing at a Time

### Modeling Customer Arrivals at Starbucks

Return to the library. Start a timer when a customer or group arrives and stop it at the next arrival. That gap is one observation. Five gaps in a row require six arrivals. Only measure gaps within an observation session, so an overnight break never counts as a wait.

For this simulation, we model arrivals as independent events occurring at a constant average rate of six per hour. The gaps between arrivals then follow a right-skewed **exponential distribution** with population mean $\mu=10$ minutes and population standard deviation $\sigma=10$ minutes.

This rate is hypothetical. Actual traffic may change when classes let out or friends meet for coffee.

In Part A, change the number of repetitions $B$ while keeping the sample size fixed. In Part B, change the sample size $n$ while keeping the number of repetitions fixed. Each table summarizes **sample means** in minutes.

### A. Change the Number of Repetitions $B$

**Keep $n=5$ waiting times per sample.** Each sample produces one average. Look at the first 100 averages, then the first 1,000, then all 10,000 from the same simulation.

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

**Observe**

For Run 1, record the simulated mean and standard deviation for each value of $B$.

**Explore**

Compare Run 1 with Run 2.

1. For which value of $B$ does the simulated mean change most? What about the simulated standard deviation?
2. Which theoretical values stay fixed?
3. At 10,000 repetitions, compare the distance from P10 to the median with the distance from the median to P90. What do these distances suggest about right skewness?

**Explain**

Why does increasing the number of repetitions generally give us a more accurate picture of the sampling distribution while its theoretical mean and standard deviation stay the same?

### B. Change the Sample Size $n$

**Keep $B=10{,}000$ samples.** Each panel contains the same number of averages. Each average now uses 1, 5, 30 or 80 waiting times.

**Predict.** What will happen to the spread of the averages as each one includes more waiting times?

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

**Reading the graphs in words.** The dashed line marks the population mean of 10 minutes. The solid line marks the 15-minute threshold. In Run 1, the counts of sample means above 15 minutes out of 10,000 were 2,291 for $n=1$, 1,325 for $n=5$, 71 for $n=30$, and 0 for $n=80$.

**Observe**

1. **Center.** Where are the means centered for all four sample sizes?
2. **Spread.** Compare the theoretical SD at 5 and 80 waiting times. By what factor does it shrink?
3. **Shape.** Compare the right tail at 1, 30 and 80 waiting times. Which distribution is becoming more symmetric? What happens to the distribution of individual waits?
4. **Back to Starbucks.** Use the counts above to compare the proportion of sample means above 15 minutes as $n$ increases.

**Explore**

Compare Run 1 and Run 2 at each sample size. Use the interval from P10 to P90 to compare spread and the distances on either side of the median to assess symmetry. Do your observations about center, spread, and shape remain consistent?

**Explain**

Why does the sampling distribution of the sample mean have less variability when $n=80$ than when $n=5$, even though both simulations use 10,000 repetitions?

## 5. Connect the Simulation to Theory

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

Here $N(\mu,\sigma/\sqrt{n})$ lists the mean first and the standard deviation second.

$$\bar X\ \overset{\text{approx.}}{\sim}\ N\!\left(\mu,\frac{\sigma}{\sqrt{n}}\right)$$

### What Changes as Sample Size Increases?

| Property | Effect of increasing $n$ |
|---|---|
| Center of the sample means | Stays at $\mu$ |
| Spread of the sample means | The standard error decreases as $\sigma/\sqrt{n}$ |
| Shape of the sampling distribution | Becomes more nearly normal, or stays normal if the population is normal |
| Original population | Stays the same |

**Check yourself before reading the explanation**

1. If $B=10{,}000$ and $n=20$, how many sample means and individual waits are generated?
2. Which change halves the standard error, increasing $B$ from 100 to 10,000 or increasing $n$ from 5 to 20?
3. Does increasing $n$ make individual waits normally distributed?

<details>
<summary>Show the explanation</summary>

### Check Your Reasoning

**1. How many sample means and individual waits are generated?**

- **10,000 sample means.** Each of the $B=10{,}000$ samples produces one mean.
- **200,000 individual waits.** Each sample contains $n=20$ gaps between arrivals, so $10{,}000 \times 20 = 200{,}000$.

**2. Which change halves the standard error?**

**Increase the sample size from 5 to 20.** The standard error is $\sigma/\sqrt{n}$, and the population standard deviation is 10 minutes.

| Waiting times per sample | Standard error (minutes) |
|---:|---:|
| 5 | $10/\sqrt{5} \approx 4.47$ |
| 20 | $10/\sqrt{20} \approx 2.24$ |

Quadrupling $n$ doubles $\sqrt{n}$, so the standard error is cut in half. Increasing $B$ from 100 to 10,000 generally makes the simulation estimates more stable. The theoretical standard error stays the same.

**3. Does increasing the sample size make individual waits normally distributed?**

**No.** Individual gaps between arrivals remain right-skewed. As $n$ grows, the distribution of the **sample means** becomes more nearly normal.

</details>

## 6. Return to Starbucks

At the beginning of this module, two students independently investigated whether business at the Starbucks in the Shasta College Library had slowed down.

Both students reported an average time between arrivals of **more than 15 minutes**.

- **Student A** recorded 5 waiting times.
- **Student B** recorded 80 waiting times.

Suppose the population mean and standard deviation are both 10 minutes. Revisit your original prediction using what you have learned about sampling distributions and the Central Limit Theorem.

1. **Interpretation.** Which student’s result surprises you more? Why?

2. **Spread.** How does the standard error change when the sample size increases from 5 to 80? Support your answer with a numerical comparison.

3. **Standardization.** Using 15 minutes as a common reference point, calculate the z-score for $\bar{x}=15$ for each sample size. What do these z-scores tell you about how unusual an average of 15 minutes would be for each student?

4. **Shape.** How does the shape of the sampling distribution change as the sample size increases? What happens to the distribution of individual waiting times?

**Reflect.** Has your thinking changed since your opening prediction? Explain what you learned from the simulation.

<details>
<summary>Show the explanation</summary>

### Check Your Reasoning

**1. Interpretation. Which result is more surprising?**

**Student B’s.** If arrivals still average six per hour, an average gap above 15 minutes is much more unusual across 80 waits than across 5.

**2. Spread. How much does the standard error change?**

Both sampling distributions have a mean of 10 minutes. Their spreads differ.

| Student | Waiting times per sample | Standard error (minutes) |
|---|---:|---:|
| A | 5 | $10/\sqrt{5} \approx 4.47$ |
| B | 80 | $10/\sqrt{80} \approx 1.12$ |

Student B’s sample is 16 times as large, so its standard error is **one-fourth** as large. A single long gap has less influence on an average of 80 waits.

**3. Standardization. How unusual is each sample mean?**

Use the standard error of the sample mean to calculate its z-score.

$$
z=\frac{\bar{x}-\mu}{\sigma/\sqrt{n}}
$$

For this comparison, use the 15-minute threshold for both students.

**Student A** ($n=5$)

$$
z_A=\frac{15-10}{10/\sqrt{5}}\approx 1.12
$$

**Student B** ($n=80$)

$$
z_B=\frac{15-10}{10/\sqrt{80}}\approx 4.47
$$

In both cases, 15 minutes is 5 minutes above the population mean. That difference puts Student A’s average **1.12 standard errors** above the mean and Student B’s average **4.47 standard errors** above it.

Under the assumed model, an average of 15 minutes is much more unusual for Student B. Student B’s report of an average above 15 minutes gives stronger evidence that arrivals may have slowed.

In the first run of Section 4B, none of the 10,000 averages for $n=80$ exceeded 15 minutes. A result can be rare enough to be missing from a simulation and still be possible.

A z-score measures distance in standard errors. For $n=5$, the sampling distribution is still right-skewed, so a standard normal table would give an unreliable estimate of the tail probability.

**4. Shape. How does the distribution change?**

For $n=5$, the sample means still have a noticeable right tail. For $n=80$, the distribution of sample means is more nearly bell-shaped, as the Central Limit Theorem predicts. **Individual waiting times remain right-skewed.**

</details>

### Exit Question

A classmate says, “If I simulate 10,000 samples of size 5, the sample means must be normally distributed.” How would you respond? Use the Starbucks example to explain the different roles of $B$ and $n$.

<details>
<summary>Show the explanation</summary>

**One possible response**

Drawing 10,000 samples gives a clearer picture of the sampling distribution for $n=5$. Each average still uses only five waits, so the right tail remains visible. Increasing the number of waits **in each sample** makes the distribution of the averages more nearly normal.

</details>

Save your responses. If you’re using Canvas, follow your instructor’s submission directions. This activity does not submit answers automatically.

---

### Development and Acknowledgments

Redesigned and expanded by Jun Ma, Ph.D.  
Department of Mathematics, Shasta College

The Shasta College redesign connects a campus Starbucks investigation with an exact calculation using quiz scores, four population models, adjustable simulations, an animated sampling demonstration, and guided questions with worked explanations.

This module builds on [El Camino College’s Sampling Distributions & Central Limit Theorem](https://ds-modules.github.io/ecc-textbook/sampling-distribution/) by the UC Berkeley Data Science Modules team. The original activity credits Professor Alice Martinez and developers James Geronimo, Mark Barranda, and Rinrada Maneenop.

Original materials © 2025 Berkeley Data Science Modules. [BSD 3-Clause license and notice](LICENSE-el-camino.txt).

*STAT C1000 · Version 2.2.4 · Spring 2027*
