# Step 7. Reading the frontier: the numbers the dashboard reports

**Goal of this step.** Step 6 gave a short menu of efficient splits, the frontier, each summarised by just a mean and a standard deviation. Here we go back to the full outcome table $\mathbf V$ and read each split the way you'd actually judge it: *what do I get in a bad future, a typical one and a good one? How often do I beat simply leaving the money in CDI?* Then we pick a sensible default and check how precise all these numbers are.

**Running example.** As in Step 6: five products, R$40.000, 36 months, net of IR, in today's reais. The frontier has 8 points, from 100% Fibra IPCA+ (point 1) to 100% Fibra Pre (point 8).

---

## 7.1 From a split to its 2.000 outcomes

**Idea.** A split is a row of weights. On each future, its value is the weighted sum of the products' values on that future (Step 1). Doing this for all 2.000 futures gives the split its own cloud of 2.000 outcomes. Sort them from worst to best, and you can read any percentile directly: the 5% outcome is the 100th worst, the median the 1.000th, and so on.

Panel 1 does this for each of the 8 frontier splits, with the mix shown below each one. Three lines tell the story:

- **The median rises** from R$47,7k to R$49,9k as you move right. That's the reward for risk.
- **The best case (95%) rises much faster**, from R$48,1k to R$52,8k. The spread widens.
- **The bad case (5%, dashed) falls slowly**, from R$47,4k to R$47,0k. Moving right costs you a little in bad futures and gains a lot in good ones.

![Each frontier split as a band of outcomes, with its mix](img/step07-01.png)

**Formal.** For a split $x$, the outcome on future $m$ is

```math
W^{(m)}(x) = \sum_{i=1}^{n} x_i V^{(m)}_i,
\qquad W(x) = \mathbf V^{\top}x \in \mathbb R^{M}.
```

Sort them into **order statistics** $W_{(1)} \le W_{(2)} \le \dots \le W_{(M)}$. The dashboard's empirical $q$-quantile is the order statistic at the rounded position:

```math
\hat Q(q) = W_{(j)},\qquad j = \mathrm{round}\big(q\,(M-1)\big) + 1,
```

so with $M = 2.000$, $\hat Q(0{,}05) = W_{(101)}$, $\hat Q(0{,}5) = W_{(1001)}$ and $\hat Q(0{,}95) = W_{(1901)}$.

---

## 7.2 The tiles: one split, read five ways

**Idea.** Panel 2 is the full histogram of one split's 2.000 outcomes (the default from 7.4: 100% Fibra IPCA+). The dashboard's tiles are points on it:

- **Expected:** the average over all futures, R$47.748.
- **Bad case (5%):** only 1 future in 20 ends below this, R$47.439. Risk managers call this the 5% *Value at Risk* level.
- **Best case (95%):** only 1 future in 20 ends above it, R$48.056.
- **Expected shortfall:** the average of the worst 5% of futures (the dark tail), R$47.358. The bad case says where the tail *starts*. Expected shortfall says how deep it goes on average, so it is always lower than the bad case.
- **Chance of losing money:** the share of futures ending below the R$40.000 you put in. Here it's 0% at every frontier point, even in today's reais.

![The default split's 2.000 outcomes, with the reported numbers marked](img/step07-02.png)

**Formal.** With $K = \mathrm{round}(0{,}05\thinspace M) = 100$ and $A$ the amount invested:

```math
\widehat{\mathbb E}[W] = \frac1M\sum_{m=1}^M W^{(m)},
\qquad
\widehat{\mathrm{ES}}_{5\%} = \frac1K\sum_{j=1}^{K} W_{(j)},
\qquad
\widehat P(\text{loss}) = \frac1M\sum_{m=1}^M \mathbf 1\{W^{(m)} < A\}.
```

---

## 7.3 Beating 100% CDI: compare on the same future

**Idea.** "Would I have done better just leaving it in CDI?" can only be answered future by future. Each future gives one value for your split and one for 100% CDI (taxed, the benchmark). Panel 3 plots that pair as one dot. Above the diagonal, your split wins on that future. Below, CDI wins. The **chance of beating CDI** is the share of dots above the diagonal: 58% for the default, rising to 83% for 100% Fibra Pre.

Comparing the two clouds' averages would miss the point. What matters is that the *same* future decides both: a high-CDI future helps the benchmark and barely moves IPCA+, so those are the futures where CDI wins (the blue dots on the right).

![Each future gives one value for the split and one for 100% CDI](img/step07-03.png)

The dashboard's **"top in X%"** label on each product works the same way, across products instead of against CDI. It's the share of futures where that product ends ahead of all the others: Fibra Pre 64%, Ouribank 29%, Fibra IPCA+ 7%, the two LCAs 0%. It counts *wins*, not *margins*. Ouribank wins often in high-CDI futures, but it loses badly in low-CDI ones, so it never enters the frontier (6.2). That is why "top in" and the optimiser can disagree.

**Formal.** With $B^{(m)}$ the benchmark's value on future $m$,

```math
\widehat P(\text{beat CDI}) = \frac1M\sum_{m=1}^{M}\mathbf 1\big\{W^{(m)}(x) > B^{(m)}\big\},
\qquad
\widehat P(i \text{ on top}) = \frac1M\sum_{m=1}^{M}\mathbf 1\Big\{V^{(m)}_i = \max_k V^{(m)}_k\Big\}.
```

---

## 7.4 The default: the split with the best bad case

**Idea.** The frontier still leaves a choice, from cautious to bold. The dashboard opens on the split whose **bad case is highest**: *of all efficient splits, which one leaves me best off in the 1-in-20 bad future?* That's a cautious, goal-oriented rule, well suited to money with a purpose such as savings for a known future purchase. Here it picks point 1, 100% Fibra IPCA+ (bad case R$47.439). Every step right gains in the median but loses a little in the bad case (panel 1). The slider lets you move along the frontier if you'd accept a worse bad case for a better typical one.

**Why it lands at the cautious end here.** If the cloud of outcomes is roughly bell-shaped, the 5% outcome is about 1,645 standard deviations below the mean:

```math
\hat Q(0{,}05) \approx \mu - 1{,}645\,\sigma .
```

So moving right along the frontier improves the bad case only if each extra real of standard deviation buys *more* than R$1,645 of expected outcome. Here the frontier is a straight line with slope about R$1,33 per real of risk (Step 6's table: R$2.153 more on average for R$1.613 more risk). That's below 1,645, so every step right worsens the bad case, and the best is the far left. With a steeper frontier, the default would move right, to where the frontier's slope falls to 1,645.

**Formal.** The default is

```math
k^{\star} = \arg\max_{k\,\in\,\text{frontier}}\ \hat Q_k(0{,}05).
```

Under normality, maximising $\mu - z\sigma$ along a concave frontier $\mu^\star(\sigma)$ gives the tangency condition $d\mu^\star/d\sigma = z$, with $z = 1{,}645$ for 5%. The dashboard uses the empirical quantile rather than this approximation, so it stays right when the cloud is skewed. It searches only the frontier, which is enough when the clouds are close to bell-shaped.

---

## 7.5 How precise are these numbers?

**Idea.** Every number in this step comes from 2.000 random futures. A different random seed would give slightly different futures and slightly different numbers. To measure that wobble, panel 4 reruns the whole simulation 30 times with different seeds, for several sizes $M$, and plots the default's bad case each time.

- At $M = 100$ the estimates spread by about ±R$36 (one standard deviation). At $M = 2.000$, about ±R$8.
- The spread shrinks like $1/\sqrt M$: **four times more futures halves the noise.**
- For the expected outcome the noise at $M = 2.000$ is about ±R$4.

These are tiny next to the differences between frontier points, so 2.000 futures are plenty for this decision.

![30 reruns with different seeds: the bad-case estimate settles as M grows](img/step07-04.png)

**What this does *not* measure.** This is only *simulation* noise: how well 2.000 draws represent the model. It says nothing about whether the model itself is right. If Focus is wrong, if 2010–2026 is a poor guide to the next three years, or if a regime change breaks the echo structure, all these numbers shift together, by far more than ±R$8. The sliders (Step 2) and the choice of data period are there to probe that.

**Formal.** For the mean, the standard error is

```math
\mathrm{se}\big(\widehat{\mathbb E}[W]\big) = \frac{\sigma_W}{\sqrt M} \approx \frac{191}{\sqrt{2.000}} \approx \text{R\$}4{,}3,
```

matching the reruns. For a quantile, the classical approximation is

```math
\mathrm{se}\big(\hat Q(q)\big) \approx \frac{\sqrt{q(1-q)}}{f\big(Q(q)\big)\,\sqrt M},
```

where $f$ is the density of outcomes at that quantile. Tails are thinner than the middle (small $f$), so a 5% quantile is noisier than the median for the same $M$. Both shrink like $1/\sqrt M$.

---

## The whole method in one view

1. **The question** (Step 1): a table of investments × futures. A split is a weighted sum of columns.
2. **The centre** (Step 2): the Focus path for CDI and IPCA.
3. **The wobble** (Step 3): from history, how deviations echo (the matrix $\Phi$) and a bag of real surprise pairs.
4. **The futures** (Step 4): 2.000 paths, each built by echo plus a redrawn surprise, added to the centre.
5. **The table** (Step 5): each contract turns each path into money, net of IR, nominal or real.
6. **The menu** (Step 6): the mean-variance frontier, traced with a risk-aversion dial and projected gradient ascent.
7. **The reading** (Step 7): quantiles, expected shortfall and chances read from the full table, the best-bad-case default, and a check of simulation noise.

*These five products and rates are for illustration. The dashboard applies the same steps to whatever you have added.*
