# Step 2. The expected path, our best guess of the future

**Goal of this step.** Step 1 reduced every future to two 36-month paths, one for CDI and one for IPCA. Here we build the centre line that every simulated future will wobble around.

---

## 2.1 Where the centre line comes from

**Idea.** Before making 2.000 realistic futures, we need a **centre** for them: the single most likely path of CDI and IPCA over the next 36 months. Every simulated future will wobble around this line.

We take it from the **Focus survey**, where about 100 economists send the Central Bank their forecasts every week. We use the **median** forecast (Focus of 7 December 2026):

- **Selic:** 13,75% today, 13,00% at the end of 2027, 11,00% at the end of 2028, 10,50% at the end of 2029. Between those points we draw **straight lines**, month by month: a ramp.
- **CDI** runs about 0,10 points below Selic, so we subtract that.
- **IPCA:** Focus gives one number per calendar year (5,32%, 4,02%, 4,00%), so inflation is **flat within each year**: a staircase.

Why Focus and not, say, the average of the last 10 years? History tells us how rates *move*, but not where they're *heading* from today. The last 10 years include Selic at 2% and at 15%. Economists' forecasts start from today's situation. The median keeps a single very optimistic or pessimistic economist from pulling the centre.

![The expected path (left) and what the sliders do to it (right)](img/step02-01.png)

This line is a guess about the **centre**, not about the **spread**. Focus says where economists expect things to go, and nothing about how far reality might stray. That spread is Step 3's job.

---

## 2.2 The sliders: "what if economists are wrong?"

**Idea.** The dashboard's two sliders shift a **whole line** up or down by the same amount in every month (panel 4): *CDI vs forecast* moves the ramp, *inflation vs forecast* moves the staircase. To see a world where economists are 1 point too optimistic about inflation, move the inflation slider to +1.

In reality the two would rarely move alone: if inflation came in higher, the Central Bank would probably keep Selic higher too. The sliders move each line separately so you can ask "what if" questions. How CDI and IPCA *actually* move together is learned from data in Step 3.

---

## 2.3 Formal: from yearly forecasts to a monthly path

Let month $t = 1,\dots,L$ (January 2027 is $t = 1$), with year index $y = \lfloor (t-1)/12 \rfloor$ and month within the year $k = (t-1) \bmod 12$. Write $S_0 = 13{,}75$ for today's Selic, $S_1, S_2, S_3$ for the Focus year-end Selic, and $I_1, I_2, I_3$ for the yearly IPCA (all in % a year).

**Selic** interpolates linearly from the previous anchor to the current year's anchor:

```math
\text{Selic}_t = S_{y} + \big(S_{y+1} - S_{y}\big)\,\frac{k+1}{12}.
```

**Annual CDI and IPCA** on the path, with the slider shifts $s_c$ and $s_\pi$ (in points):

```math
C^{\text{ann}}_t = \text{Selic}_t - 0{,}10 + s_c,
\qquad
\Pi^{\text{ann}}_t = I_{y+1} + s_\pi .
```

**Monthly rates.** The rest of the method compounds month by month, so each annual rate becomes the monthly rate that compounds to it over 12 months:

```math
\bar c_t = \Big(1 + \tfrac{C^{\text{ann}}_t}{100}\Big)^{1/12} - 1,
\qquad
\bar\pi_t = \Big(1 + \tfrac{\Pi^{\text{ann}}_t}{100}\Big)^{1/12} - 1 .
```

These $\bar c_t$ and $\bar\pi_t$ are the Focus path that Steps 3 and 4 use: each simulated future is $c_t = \bar c_t + d_{c,t}$ and $\pi_t = \bar\pi_t + d_{\pi,t}$, with the deviations $d_t$ supplied by Step 3's echo and surprises.

**The path's 3-year averages.** Compounding the monthly rates and annualising,

```math
\bar C = \Big(\prod_{t=1}^{L}(1+\bar c_t)\Big)^{12/L} - 1 \approx 11{,}9\%,
\qquad
\bar\Pi = \Big(\prod_{t=1}^{L}(1+\bar\pi_t)\Big)^{12/L} - 1 \approx 4{,}4\% .
```

These are the "CDI averages … and IPCA …" figures the dashboard shows for the forecast, and the centre of Step 4's cloud of 2.000 futures.

---

### Check questions for Step 2 (with answers)

1. *Why use the median of many economists, rather than the average CDI of the last 10 years, as the expected path?*
   History shows how rates move, not where they're heading from today, and the last decade spans very different regimes. Forecasts start from the present. The median is robust to outlier forecasts.
2. *If every economist turned out 1 point too optimistic about inflation, which control shows that world?*
   The inflation vs forecast slider at +1. Realistically you might nudge the CDI slider up too, since the Central Bank would likely respond, and that link is what Step 3 measures.
