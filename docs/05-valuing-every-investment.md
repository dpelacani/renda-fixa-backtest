# Step 5. Valuing every investment on every future

**Goal of this step.** Step 4 gave us 2.000 possible futures, each a 36-month path of CDI and IPCA. Here we take each investment and ask, on each future: *how many reais do I end up with?* The answer is a table of 2.000 numbers per investment. Everything in Steps 6 and 7 (the expected value, the bad case, the frontier) is read off that table.

**Running example.** Five of the investments from a Nubank list, R$40.000 up front, held 36 months, net of IR:

| Investment | Type | Rate | IR |
|---|---|---|---|
| Fibra Prefixado | prefixado | 14,3% a year | taxed |
| LCA BV Prefixado | prefixado | 11,2% a year | exempt |
| Ouribank | % of CDI | 108,1% of CDI | taxed |
| LCA Agrolend | % of CDI | 89,5% of CDI | exempt |
| Fibra IPCA+ | IPCA + fixed | IPCA + 7,7% a year | taxed |

The point of this step is a single idea: **an investment's contract is a rule that turns a rate path into money.** Different rules read different parts of the path, so they react to the same future in different ways.

---

## 5.1 From a rate path to money: each contract reads the path differently

**Idea.** Every month, each investment multiplies your balance by a **growth factor**. The contract only decides *what that factor reads*:

- **% of CDI** reads the CDI of that month. 108,1% of CDI means: take that month's CDI and scale it by 1,081.
- **Prefixado** reads nothing. Its factor is fixed on the day you buy it, the same in every month and in every future.
- **IPCA+** reads that month's inflation, and adds a fixed real rate on top.

Multiply the 36 monthly factors together and you get how much each real invested has become by maturity.

Below is one future picked from the 2.000 (left), in which CDI averaged 13,6% and IPCA 5,9% a year, both above Focus. On the right is what R$40.000 grows into under each contract. The prefixado lines are perfectly smooth, since they ignore the path. The CDI lines bend with CDI's hump around month 15. The IPCA+ line takes on IPCA's jumps.

![One future and what each contract makes of it](img/step05-01.png)

**Formal.** Write $c_t$ and $\pi_t$ for the monthly CDI and IPCA on a path (decimals per month, as in Step 4), and $r$ or $p$ for the contracted rate. The monthly growth factor $f_{i,t}$ of investment $i$ is

```math
f_{i,t} =
\begin{cases}
1 + p\,c_t & \text{\% of CDI (}p = 1{,}081\text{ for 108,1\%)}\\[2pt]
(1+r)^{1/12} & \text{prefixado at } r \text{ a year}\\[2pt]
(1+\pi_t)\,(1+r)^{1/12} & \text{IPCA} + r\\[2pt]
(1+c_t)\,(1+r)^{1/12} & \text{CDI} + r
\end{cases}
```

and the gross growth over the $L$ months is the product

```math
G_i = \prod_{t=1}^{L} f_{i,t}, \qquad V^{\text{gross}}_i = A\,G_i,
```

with $A$ = R$40.000. For a prefixado, $G_i = (1+r)^{L/12}$ is the same number on every path. That single fact drives most of what follows.

---

## 5.2 Tax: IR takes a slice of the gain, not of the balance

**Idea.** IR is charged when you redeem, only on the **gain** (what you end with minus what you put in), and the rate falls the longer the money stayed in: 22,5% up to 6 months, 20% up to 12, 17,5% up to 24, and 15% after that. Held 36 months, every taxed investment here pays 15% of its gain. The LCAs are exempt, so they keep the whole gain.

This is why a lower rate can still compete. On this future, LCA Agrolend at 89,5% of CDI ends at R$56,3k with no tax, close to Fibra IPCA+ (R$56,5k after tax), and ahead of what Agrolend's lower rate alone would suggest.

![Gross gain split into what you keep and what IR takes, on the same future](img/step05-02.png)

**Formal.** With $\tau(n)$ the IR rate for money held $n$ months,

```math
\tau(n)=\begin{cases}0{,}225 & n\le 6\\ 0{,}20 & n\le 12\\ 0{,}175 & n\le 24\\ 0{,}15 & n>24\end{cases}
\qquad (\tau \equiv 0 \text{ if exempt}),
```

the value you receive is

```math
V_i = V^{\text{gross}}_i - \tau(L)\,\max\!\big(V^{\text{gross}}_i - A,\ 0\big).
```

**With monthly contributions** (the dashboard's optional field), each deposit $a_j$ made at month $j$ is its own little investment: it grows only over the months after it, and is taxed by its own age. So the formula becomes a sum over deposits:

```math
V_i = \sum_{j=0}^{L-1}\Big[a_j\,G_i(j,L) \;-\; \tau(L-j)\,\max\!\big(a_j\,G_i(j,L) - a_j,\ 0\big)\Big],
\qquad G_i(j,L)=\prod_{t=j+1}^{L} f_{i,t}.
```

A deposit made 5 months before maturity pays 22,5% on its (small) gain, even though the first deposit pays 15%.

---

## 5.3 Doing it 2.000 times: each investment becomes a cloud of outcomes

**Idea.** Repeat 5.1 and 5.2 on every one of the 2.000 futures. Each investment now has 2.000 possible final values instead of one. Plotting them as dots, one row per investment, gives its **spread of outcomes** (panel 3). The black tick is the median and the black bar runs from the 5% to the 95% outcome.

Read panel 3 row by row:

- **Prefixados are a single point.** The contract ignores the path, so every future gives the same R$56,8k (Fibra) or R$55,0k (LCA BV). In reais, they carry no risk at all.
- **CDI products spread the most** (standard deviation about R$3,4k for Ouribank). CDI's deviations are persistent (Step 3's echo of 0,95), so a future that starts high tends to stay high for years, and the differences compound.
- **IPCA+ spreads about half as much** (about R$1,8k). IPCA's surprises are bigger month to month, but they fade fast (echo about 0,5), so over 36 months they partly cancel out. Step 4's averages showed the same thing: ±1,3 points for IPCA against ±2,4 for CDI.

![The 2.000 outcomes per investment, in nominal reais (left) and in today's reais (right)](img/step05-03.png)

**Formal.** For future $m = 1,\dots,M$ (with $M = 2.000$), applying 5.1 and 5.2 to that future's path $(c^{(m)}_t, \pi^{(m)}_t)$ gives one number $V^{(m)}_i$. Stacking them gives the **outcome matrix**

```math
\mathbf V = \big[V^{(m)}_i\big] \in \mathbb R^{\,n \times M},
```

one row per investment ($n = 5$ here) and one column per future. Each row is the empirical distribution of that investment's outcome. Everything in Steps 6 and 7 is computed from $\mathbf V$ alone.

---

## 5.4 Nominal or real: the measuring stick decides what is "risky"

**Idea.** R$56,8k in 2029 buys less than R$56,8k today. How much less depends on inflation over the three years, which is different in every future. To measure in today's reais, divide each outcome by how much prices rose on *that same* future. The dashboard's **Real** toggle does exactly this.

Panel 4 is panel 3 after that division, and the ranking of riskiness flips:

- **Prefixados now spread** (about R$1,8k). Their reais are fixed, but what those reais buy depends on inflation. The futures with high inflation are the ones where the prefixado loses.
- **IPCA+ collapses to almost a point** (about R$0,2k). It pays inflation plus 7,7%, so dividing by inflation leaves the fixed 7,7% part. It's the investment that's "safe" in real terms, the way the prefixado is safe in nominal terms.
- **CDI products stay the most spread out**, because CDI and IPCA barely move together in these futures (Step 4), so dividing by inflation doesn't cancel CDI's swings.

Neither view is "correct". They answer different questions. Nominal asks: *will I have R$X to pay a fixed bill in 2029?* Real asks: *how much will my money buy?* For a future purchase whose price tends to follow inflation, the real view is usually the relevant one.

**Why the IPCA+ dot is not exactly a point.** IR is charged on the *nominal* gain, inflation included. So in high-inflation futures you pay tax on gains that only kept up with prices. That small leak is the only thing left that varies.

**Formal.** The price level over the window is

```math
D^{(m)} = \prod_{t=1}^{L}\big(1+\pi^{(m)}_t\big), \qquad
V^{(m),\text{real}}_i = \frac{V^{(m)}_i}{D^{(m)}}.
```

For a taxed IPCA$+r$ held $L$ months, $V^{\text{gross}} = A\thinspace D\thinspace (1+r)^{L/12}$, so

```math
\frac{V}{D} = \frac{A D (1+r)^{L/12} - \tau\,\big(A D (1+r)^{L/12} - A\big)}{D}
= \underbrace{A(1+r)^{L/12}(1-\tau)}_{\text{same on every path}} \;+\; \underbrace{\frac{\tau A}{D}}_{\text{the only random part}}.
```

With $\tau A = 0{,}15 \times 40.000 = $ R$6.000, the random part moves only by about R$0,2k as $D$ varies across futures. That's the thin green sliver in panel 4.

---

## 5.5 Investments move together because they share the same future

**Idea.** Every investment is valued on the *same* 2.000 futures, so their outcomes are linked: future number 358 is the same path for all of them. Plot one investment's outcome against another's, one dot per future, and the cloud's tilt shows how they move together.

- **Panel 5 (nominal), Ouribank vs Fibra IPCA+: no tilt (correlation −0,04).** One reads CDI, the other IPCA, and Step 4 found the two barely related. A high-CDI future says nothing about inflation.
- **Panel 6 (real), Ouribank vs Fibra Prefixado: clear tilt (correlation 0,52).** Once both are divided by the same inflation, they share a common factor: a high-inflation future hurts both at once.

This is what makes **mixing** useful (Step 6). Two investments that don't fall together protect each other. Two that fall together don't.

![How pairs of investments move together across the 2.000 futures](img/step05-04.png)

**Formal.** From the outcome matrix, the mean of investment $i$ and the covariance of $i$ and $k$ are

```math
\mu_i = \frac1M\sum_{m=1}^{M} V^{(m)}_i,
\qquad
\Sigma_{ik} = \frac{1}{M-1}\sum_{m=1}^{M}\big(V^{(m)}_i-\mu_i\big)\big(V^{(m)}_k-\mu_k\big),
```

with correlation $\rho_{ik} = \Sigma_{ik}/\sqrt{\Sigma_{ii}\Sigma_{kk}}$. The vector $\mu$ and the matrix $\Sigma$ are this step's output, along with $\mathbf V$ itself. Step 6 uses $\mu$ and $\Sigma$ to find the best mixes, and the full $\mathbf V$ for the bad-case quantiles.

**Summary of the running example (R$, net of IR, 2.000 futures):**

| Investment | Nominal mean | Nominal sd | Real mean | Real sd | Real 5% case |
|---|---|---|---|---|---|
| Fibra Prefixado 14,3% | 56.771 | 0 | 49.901 | 1.804 | 46.976 |
| LCA BV Prefixado 11,2% | 55.001 | 0 | 48.345 | 1.748 | 45.511 |
| Ouribank 108,1% CDI | 55.071 | 3.441 | 48.410 | 3.551 | 42.693 |
| LCA Agrolend 89,5% CDI | 54.195 | 3.149 | 47.640 | 3.315 | 42.241 |
| Fibra IPCA+ 7,7% | 54.385 | 1.753 | 47.748 | 191 | 47.439 |

Look at the last two columns together. In real terms the prefixado has the higher average, but IPCA+ has the better bad case. That tension between "best on average" and "best when things go wrong" is exactly what Step 6 resolves.

*These five products and rates are for illustration. The dashboard applies the same calculation to whatever you have added.*
