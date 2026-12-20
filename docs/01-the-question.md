# Step 1. What exactly are we deciding, and what's uncertain?

**Goal of this step.** State the problem the whole method solves: what you choose, what is uncertain, and what we want to know. Step 2 then builds the centre line that every simulated future will wobble around, Steps 3 to 5 fill in the problem's table, and Steps 6 and 7 read it.

---

## 1.1 The table at the heart of the method

**Idea.** Picture a table with **your investments as columns** and **possible futures as rows**. Each cell holds one number: how much R$40.000 in that investment is worth at maturity (36 months), after IR, *if that future happens*.

Three things to notice:

- **What you choose:** how to split your money across the columns. That's the only decision.
- **What's uncertain:** which row actually happens.
- **What we want to know:** for a given split, how its final value spreads across the rows. That spread is its range of outcomes, and its risk.

Everything else is just a way to **build the table well** (realistic rows, Steps 2 to 5) and **read it well** (good splits, Steps 6 and 7).

![The decision table: investments as columns, futures as rows, a mix as a weighted sum of columns](img/step01-01.png)

**A mix is a weighted sum of columns, row by row.** Put 70% in Fibra Prefixado and 30% in Fibra IPCA+, and in future 1 you get 0,7 × 56,8 + 0,3 × 50,5 = 54,9. That's why each product needs valuing only once per future: after that, any split costs almost nothing to evaluate.

Notice also the grey columns. A prefixado gives the same number in every row, because its contract doesn't read the future at all (Step 5 builds on this).

**Formal.** With $n$ investments and $M$ futures, the table is a matrix $\mathbf V \in \mathbb R^{n\times M}$. (It is the picture turned on its side: in the formulas, investments are rows and futures are columns, matching Step 5.) A split is a vector of weights

```math
x \in \Delta_n = \Big\{x \in \mathbb R^n : x_i \ge 0,\ \sum_{i=1}^{n} x_i = 1\Big\},
```

the **simplex**: no negative amounts, and the whole R$40.000 invested. In future $m$, the mix is worth

```math
W^{(m)}(x) = \sum_{i=1}^{n} x_i\,V^{(m)}_i ,
\qquad\text{or, for all futures at once,}\qquad
W(x) = \mathbf V^{\top} x \in \mathbb R^{M}.
```

The vector $W(x)$, one value per future, *is* the mix's range of outcomes. Every risk number later (expected value, bad case, chance of beating CDI) is a statistic of this vector.

This works because each investment's final value is proportional to the money put in, tax included: the IR rate depends on how long the money was held, not on how much. Splitting the money splits the outcome in the same proportions.

---

## 1.2 Why a future is described by just two paths

**Idea.** Each product is a contract with a **payout formula** fixed on the day you buy:

- **prefixado:** your money × (1 + 14,3%) per year;
- **IPCA+:** your money × inflation × (1 + 7,7%) per year;
- **% of CDI:** your money × (1 + 108,1% of each month's CDI).

Held to maturity, the only unknowns in those formulas are **the CDI and the IPCA that actually happen**, month by month. So a row of the table, a "future", is fully described by two 36-month paths: one for CDI and one for IPCA.

Two conditions make that true, and each one removes an input:

- **Held to maturity.** Nobody asks what the contract is worth before the end, so market prices along the way don't matter (1.3).
- **Within the FGC limit** (R$250k per issuer). If the bank fails, the guarantee pays you, so "does the bank survive?" doesn't change your outcome. Above the limit, it would become a third input in every row.

**Formal.** For investment $i$ and future $m$, the final value is a function of the two paths only:

```math
V^{(m)}_i = g_i\big(c^{(m)}_{1:L},\ \pi^{(m)}_{1:L}\big),
```

where $c_{1:L}$ and $\pi_{1:L}$ are the monthly CDI and IPCA over the $L = 36$ months, and $g_i$ is the contract's payout formula net of IR (written out in Step 5). So the uncertainty to model is a pair of time series, and nothing else. Steps 2 to 4 build $M = 2.000$ realistic pairs.

---

## 1.3 Side trip: selling early and the "remaining promise"

**Idea.** If you sell before maturity, nobody pays you "the formula so far". A buyer pays what **the remaining promise** is worth to them on that day.

Say you put R$10.000 in a prefixado at 14,3% for 3 years. The bank promises **R$14.933 in December 2029**, and that number never changes. In December 2028 what you hold is a piece of paper saying "the bank will pay R$14.933, one year from now". A buyer asks: *how much would I need to invest elsewhere today to end up with R$14.933 in a year?* That depends on the 1-year rate that day (panel 1):

- rates unchanged at 14,3%: R$13.065, exactly what you had accrued;
- rates jumped to 20%: R$12.444, about R$600 less;
- rates fell to 10%: R$13.575, about R$500 more.

So selling early adds a new input to every row: **the market rate on the day you sell**. That's mark-to-market risk. Holding to maturity removes it, which is why the method doesn't model market rates at all.

**Far-away promises are much more sensitive** (panel 2). The pot is shrunk back once per year that separates it from today, so a small rate change is applied once for a 1-year pot and 40 times for a 40-year pot. That's why Tesouro Renda+ 2065 lost about 2% in one day on a 0,05-point move, while a 2029 title barely moved.

![Price of a fixed future amount against today's rate (left), and how sensitivity grows with distance (right)](img/step01-02.png)

**Formal.** Money grows by $(1+r)$ per year, so going back in time divides by $(1+r)$ per year. The **present value** of an amount $F$ due in $T$ years is

```math
PV = \frac{F}{(1+r)^{T}},
\qquad\text{e.g.}\quad \frac{14.933}{1{,}143} = 13.065 .
```

If each period has its own rate, divide by each step in turn: $PV = F \big/ \prod_{t=1}^{T}(1+r_t)$, the mirror image of how the dashboard compounds CDI forward.

For a small rate change $\delta$, take the logarithm and differentiate:

```math
\ln PV = \ln F - T\ln(1+r)
\quad\Rightarrow\quad
\frac{\Delta PV}{PV} \approx -\frac{T}{1+r}\,\delta .
```

The relative price change is proportional to $T$, the time to the pot. That factor $T/(1+r)$ is the **(modified) duration**: 40 × 0,05 points ≈ 2% for Renda+. A title with many payments is a sum of such terms, and its duration is the value-weighted average of the times to each payment.

---

### Check questions for Step 1 (with answers)

1. *Why can a future be described only by CDI and IPCA? What would you add if you planned to sell the prefixado in 2028?*
   Held to maturity and within the FGC, every payout formula's only unknowns are the CDI and IPCA paths. Selling in 2028 adds the market rate on the day of sale, which sets the price of the remaining promise.
2. *With 70% in one column and 30% in another, how do you get the mix's value in a row?*
   0,7 × that row's first cell + 0,3 × its second cell, row by row.
3. *Real rates jump in 2028 and you hold Tesouro IPCA+ 2029 to maturity: does your final value change? And if you sold in 2028?*
   It doesn't change at maturity, since only the formula matters. If you sold in 2028 you would get a lower price, because the remaining promise is discounted at the new, higher rate.
