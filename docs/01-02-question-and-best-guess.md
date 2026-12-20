# Steps 1 and 2. The question, and the best guess of the future

**What these two steps do.** Step 1 states the problem the whole method solves: what you choose, what is uncertain, and what we want to know. Step 2 builds the centre line that every simulated future will wobble around. Steps 3 to 5 then fill in the problem's table, and Steps 6 and 7 read it.

---

# Step 1. What exactly are we deciding, and what's uncertain?

## 1.1 The table at the heart of the method

**Idea.** Picture a table with **your investments as columns** and **possible futures as rows**. Each cell holds one number: how much R$40.000 in that investment is worth at maturity (36 months), after IR, *if that future happens*.

Three things to notice:

- **What you choose:** how to split your money across the columns. That's the only decision.
- **What's uncertain:** which row actually happens.
- **What we want to know:** for a given split, how its final value spreads across the rows. That spread is its range of outcomes, and its risk.

Everything else is just a way to **build the table well** (realistic rows, Steps 2 to 5) and **read it well** (good splits, Steps 6 and 7).

![The decision table: investments as columns, futures as rows, a mix as a weighted sum of columns](img/step01-02-01.png)

**A mix is a weighted sum of columns, row by row.** Put 70% in Fibra Prefixado and 30% in Fibra IPCA+, and in future 1 you get 0,7 × 56,8 + 0,3 × 50,5 = 54,9. That's why each product needs valuing only once per future: after that, any split costs almost nothing to evaluate.

Notice also the grey columns. A prefixado gives the same number in every row, because its contract doesn't read the future at all (Step 5 builds on this).

**Formal.** With $n$ investments and $M$ futures, the table is a matrix $\mathbf V \in \mathbb R^{n\times M}$. (It is the picture turned on its side: in the formulas, investments are rows and futures are columns, matching Step 5.) A split is a vector of weights

$$
x \in \Delta_n = \Big\{x \in \mathbb R^n : x_i \ge 0,\ \sum_{i=1}^{n} x_i = 1\Big\},
$$

the **simplex**: no negative amounts, and the whole R$40.000 invested. In future $m$, the mix is worth

$$
W^{(m)}(x) = \sum_{i=1}^{n} x_i\,V^{(m)}_i ,
\qquad\text{or, for all futures at once,}\qquad
W(x) = \mathbf V^{\top} x \in \mathbb R^{M}.
$$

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

$$
V^{(m)}_i = g_i\big(c^{(m)}_{1:L},\ \pi^{(m)}_{1:L}\big),
$$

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

![Price of a fixed future amount against today's rate (left), and how sensitivity grows with distance (right)](img/step01-02-02.png)

**Formal.** Money grows by $(1+r)$ per year, so going back in time divides by $(1+r)$ per year. The **present value** of an amount $F$ due in $T$ years is

$$
PV = \frac{F}{(1+r)^{T}},
\qquad\text{e.g.}\quad \frac{14.933}{1{,}143} = 13.065 .
$$

If each period has its own rate, divide by each step in turn: $PV = F \big/ \prod_{t=1}^{T}(1+r_t)$, the mirror image of how the dashboard compounds CDI forward.

For a small rate change $\delta$, take the logarithm and differentiate:

$$
\ln PV = \ln F - T\ln(1+r)
\quad\Rightarrow\quad
\frac{\Delta PV}{PV} \approx -\frac{T}{1+r}\,\delta .
$$

The relative price change is proportional to $T$, the time to the pot. That factor $T/(1+r)$ is the **(modified) duration**: 40 × 0,05 points ≈ 2% for Renda+. A title with many payments is a sum of such terms, and its duration is the value-weighted average of the times to each payment.

---

### Check questions for Step 1 (with answers)

1. *Why can a future be described only by CDI and IPCA? What would you add if you planned to sell the prefixado in 2028?*
   Held to maturity and within the FGC, every payout formula's only unknowns are the CDI and IPCA paths. Selling in 2028 adds the market rate on the day of sale, which sets the price of the remaining promise.
2. *With 70% in one column and 30% in another, how do you get the mix's value in a row?*
   0,7 × that row's first cell + 0,3 × its second cell, row by row.
3. *Real rates jump in 2028 and you hold Tesouro IPCA+ 2029 to maturity: does your final value change? And if you sold in 2028?*
   It doesn't change at maturity, since only the formula matters. If you sold in 2028 you would get a lower price, because the remaining promise is discounted at the new, higher rate.

---

# Step 2. The expected path, our best guess of the future

## 2.1 Where the centre line comes from

**Idea.** Before making 2.000 realistic futures, we need a **centre** for them: the single most likely path of CDI and IPCA over the next 36 months. Every simulated future will wobble around this line.

We take it from the **Focus survey**, where about 100 economists send the Central Bank their forecasts every week. We use the **median** forecast (Focus of 7 December 2026):

- **Selic:** 13,75% today, 13,00% at the end of 2027, 11,00% at the end of 2028, 10,50% at the end of 2029. Between those points we draw **straight lines**, month by month: a ramp.
- **CDI** runs about 0,10 points below Selic, so we subtract that.
- **IPCA:** Focus gives one number per calendar year (5,32%, 4,02%, 4,00%), so inflation is **flat within each year**: a staircase.

Why Focus and not, say, the average of the last 10 years? History tells us how rates *move*, but not where they're *heading* from today. The last 10 years include Selic at 2% and at 15%. Economists' forecasts start from today's situation. The median keeps a single very optimistic or pessimistic economist from pulling the centre.

![The expected path (left) and what the sliders do to it (right)](img/step01-02-03.png)

This line is a guess about the **centre**, not about the **spread**. Focus says where economists expect things to go, and nothing about how far reality might stray. That spread is Step 3's job.

---

## 2.2 The sliders: "what if economists are wrong?"

**Idea.** The dashboard's two sliders shift a **whole line** up or down by the same amount in every month (panel 4): *CDI vs forecast* moves the ramp, *inflation vs forecast* moves the staircase. To see a world where economists are 1 point too optimistic about inflation, move the inflation slider to +1.

In reality the two would rarely move alone: if inflation came in higher, the Central Bank would probably keep Selic higher too. The sliders move each line separately so you can ask "what if" questions. How CDI and IPCA *actually* move together is learned from data in Step 3.

---

## 2.3 Formal: from yearly forecasts to a monthly path

Let month $t = 1,\dots,L$ (January 2027 is $t = 1$), with year index $y = \lfloor (t-1)/12 \rfloor$ and month within the year $k = (t-1) \bmod 12$. Write $S_0 = 13{,}75$ for today's Selic, $S_1, S_2, S_3$ for the Focus year-end Selic, and $I_1, I_2, I_3$ for the yearly IPCA (all in % a year).

**Selic** interpolates linearly from the previous anchor to the current year's anchor:

$$
\text{Selic}_t = S_{y} + \big(S_{y+1} - S_{y}\big)\,\frac{k+1}{12}.
$$

**Annual CDI and IPCA** on the path, with the slider shifts $s_c$ and $s_\pi$ (in points):

$$
C^{\text{ann}}_t = \text{Selic}_t - 0{,}10 + s_c,
\qquad
\Pi^{\text{ann}}_t = I_{y+1} + s_\pi .
$$

**Monthly rates.** The rest of the method compounds month by month, so each annual rate becomes the monthly rate that compounds to it over 12 months:

$$
\bar c_t = \Big(1 + \tfrac{C^{\text{ann}}_t}{100}\Big)^{1/12} - 1,
\qquad
\bar\pi_t = \Big(1 + \tfrac{\Pi^{\text{ann}}_t}{100}\Big)^{1/12} - 1 .
$$

These $\bar c_t$ and $\bar\pi_t$ are the Focus path that Steps 3 and 4 use: each simulated future is $c_t = \bar c_t + d_{c,t}$ and $\pi_t = \bar\pi_t + d_{\pi,t}$, with the deviations $d_t$ supplied by Step 3's echo and surprises.

**The path's 3-year averages.** Compounding the monthly rates and annualising,

$$
\bar C = \Big(\prod_{t=1}^{L}(1+\bar c_t)\Big)^{12/L} - 1 \approx 11{,}9\%,
\qquad
\bar\Pi = \Big(\prod_{t=1}^{L}(1+\bar\pi_t)\Big)^{12/L} - 1 \approx 4{,}4\% .
$$

These are the "CDI averages … and IPCA …" figures the dashboard shows for the forecast, and the centre of Step 4's cloud of 2.000 futures.

---

### Check questions for Step 2 (with answers)

1. *Why use the median of many economists, rather than the average CDI of the last 10 years, as the expected path?*
   History shows how rates move, not where they're heading from today, and the last decade spans very different regimes. Forecasts start from the present. The median is robust to outlier forecasts.
2. *If every economist turned out 1 point too optimistic about inflation, which control shows that world?*
   The inflation vs forecast slider at +1. Realistically you might nudge the CDI slider up too, since the Central Bank would likely respond, and that link is what Step 3 measures.
