# Step 4. Drawing 2.000 possible futures

**Goal of this step.** Step 3 gave us two ingredients learned from history: the **echo matrix** (how a deviation carries over and fades) and a **bag of ~200 real surprise pairs** (what new deviations look like). Here we use them to build many complete 36-month futures for CDI and IPCA, all centred on the Focus path.

**Method.** This step is a **Monte Carlo simulation**: we answer questions about an uncertain future by generating many random scenarios and reading statistics off them (averages, quantiles, probabilities). Its random input comes from a **bootstrap** of the historical surprises (4.2): each simulated month reuses a real month's surprise pair, picked at random. Together, this is known as a *residual bootstrap* simulation, or *filtered historical simulation* in risk management. Drawing the surprises from a fitted Gaussian instead would make it a *parametric* Monte Carlo (see the footnote in 4.2).

The word "bootstrap" originally meant resampling data to measure how uncertain an *estimate* is. Here the same resampling trick is used for a different purpose: to generate *future shocks*.

---

## 4.1 The recipe for one future

**Idea.** A future is built one month at a time, starting with no deviation from the Focus path:

1. **Pick a surprise.** Reach into the bag of historical months and pull one out at random. Take *both* of its surprises together: that month's CDI surprise and its IPCA surprise.
2. **Update the deviation.** Carry over last month's deviation through the echo matrix (CDI keeps 95% of it, IPCA about half, plus the small cross-effects), then add the surprise you just picked.
3. **Turn it into rates.** Add the deviation to the Focus path for that month.
4. **Repeat** for all 36 months, putting the month back in the bag each time, so the same historical month can be picked more than once.

The left panel shows five picks (the first five months of one future) inside the bag of ~200 surprise pairs. The right panel shows the whole future that results, for CDI and IPCA, against the Focus path.

![Building one future: random picks from the bag, then echo plus surprise added to the Focus path](img/step04-01.png)

Note how differently the two behave. CDI's deviation drifts slowly and stays on one side of the Focus path for months. IPCA jumps around it, because its surprises are large and fade fast. (Monthly IPCA looks especially jumpy here because each month's rate is shown annualised.)

**Formal.** Let $\hat\varepsilon_1,\dots,\hat\varepsilon_T$ be the fitted surprise pairs from Step 3 ($T \approx 200$). For each month $t = 1,\dots,L$:

```math
J_t \sim \text{Uniform}\{1,\dots,T\}\ \text{(independently)},\qquad
\varepsilon^{*}_t = \hat\varepsilon_{J_t},
```

```math
d_t = \Phi\, d_{t-1} + \varepsilon^{*}_t,\qquad d_0 = 0,
```

```math
c_t = \max\!\big(\bar c_t + d_{c,t},\ 0\big),\qquad
\pi_t = \max\!\big(\bar\pi_t + d_{\pi,t},\ -0{,}02\big).
```

The floors stop CDI from going negative and inflation from falling below −2% in a month. They are safety rails for extreme paths and almost never bind.

---

## 4.2 Why redraw real surprises instead of inventing them

**Idea.** We could have drawn surprises from a smooth bell curve (a Gaussian) with the same spread as the real ones\*. Instead we redraw the real ones. Two reasons:

- **Real shapes are kept.** Real surprises are not perfectly bell-shaped. The histogram of IPCA surprises has a lump in the middle and stray months far out in the tails, like July 2022, when tax cuts on fuel and electricity pushed inflation about 1,2 points below what the model expected. A Gaussian with the same spread almost never produces a month like that.
- **Pairs stay pairs.** Drawing a whole historical month keeps its CDI and IPCA surprises together, so whatever link they had in the same month is kept automatically, with no need to model it.

![Real IPCA surprises against a Gaussian with the same spread](img/step04-02.png)

This technique is called a **bootstrap** (Efron, 1979): treat the observed data as a stand-in for "all the surprises that could happen", and sample from it with replacement.

**Formal.** Redrawing uniformly from the fitted surprises means sampling from their **empirical distribution**, which puts probability $1/T$ on each observed pair:

```math
\hat F(\varepsilon) = \frac{1}{T}\sum_{s=1}^{T} \mathbf 1\{\hat\varepsilon_s \le \varepsilon\}.
```

The alternative would be $\varepsilon^{*}_t \sim \mathcal N(0,\Omega)$, using the covariance $\Omega$ from 3.6. Both have the same spread and the same correlation; only $\hat F$ keeps the real tails and shape.

<sub>\* This alternative is the one hinted at in the footnote of 3.6: take the sample covariance $\Omega$ of the surprise cloud, which is exactly what a maximum-likelihood fit of a zero-centred multivariate Gaussian gives, and draw each month's surprise pair from $\mathcal N(0,\Omega)$. That is a **parametric** simulation (sample from a fitted shape), whereas the bootstrap is **non-parametric** (sample from the data itself). Since the fitted correlation is close to zero, the Gaussian version would draw CDI and IPCA surprises almost independently. A common middle ground in finance is a fat-tailed fit, such as a multivariate Student-t, which stays smooth but allows more extreme months.</sub>

---

## 4.3 From one future to 2.000

**Idea.** Repeat the recipe 2.000 times, each time with fresh random picks. Plotting all of them for CDI gives a **fan** around the Focus path: narrow at the start, since today is known, and widening with time as surprises pile up (Step 3's exercise). Half of the futures stay inside the darker band, and 90% inside the lighter one.

Each future can also be summarised by two numbers: its **3-year average CDI** and **3-year average IPCA**. That turns every future into one dot, and 2.000 futures into a cloud. This is the "cloud of possible futures" from the risk pictures, now built for real.

![Fan of 2.000 CDI paths, and the cloud of their 3-year averages](img/step04-03.png)

What the cloud shows, for 2010–2026 dynamics:

- it is centred on the Focus forecast: average CDI 11,9% and IPCA 4,4% a year, the same as the Focus path;
- it is about twice as wide as it is tall (the right panel uses the same scale on both axes): the standard deviation (spread) of the 3-year average is 2,4 points for CDI and 1,3 points for IPCA (the exercise in Step 3 explains why);
- it has no tilt: the two averages are essentially unrelated (correlation −0,04).

**Formal.** We draw $M = 2.000$ independent paths $m = 1,\dots,M$, each giving monthly rates $(c^{(m)}_t, \pi^{(m)}_t)$. The 3-year averages are the compounded annual rates:

```math
\bar c^{(m)} = \Big(\prod_{t=1}^{L} \big(1 + c^{(m)}_t\big)\Big)^{12/L} - 1,
\qquad
\bar \pi^{(m)} = \Big(\prod_{t=1}^{L} \big(1 + \pi^{(m)}_t\big)\Big)^{12/L} - 1.
```

**How many paths are enough?** Every number we read from the simulation carries some sampling noise, which shrinks as $1/\sqrt M$. For example, the average of the 2.000 CDI averages is uncertain by about

```math
\frac{\text{spread}}{\sqrt{M}} \approx \frac{2{,}4}{\sqrt{2000}} \approx 0{,}05 \text{ points.}
```

Tail numbers are noisier, because only about $0{,}05 \times 2000 = 100$ paths fall in the worst 5%. That is enough for a stable 5% quantile but not for, say, the worst 0,1%.

### Where "the future is less certain" shows up

**Idea.** Uncertainty is not an input anywhere in the model. Nobody tells it "month 30 is less certain than month 3". It **emerges** from two facts in the recipe:

- every path starts from the same point, a deviation of zero, because today's rates are known;
- each month adds a fresh surprise on top of what the echo keeps from earlier ones.

It is **measured** by looking across the 2.000 paths at a given month and asking how spread out they are: the standard deviation of the deviation at month $t$. That is exactly the width of the fan in panel 3. Plotted month by month, CDI's spread keeps growing for years, while IPCA's jumps up in the first 3–4 months and then stays flat, because its old surprises fade as fast as new ones arrive.

![Spread across the 2.000 paths at each month, measured and predicted](img/step04-04.png)

**Formal.** At month $t$ the deviation is a sum of all surprises so far, each shrunk by its age:

```math
d_t = \sum_{j=0}^{t-1} \Phi^{\,j}\,\varepsilon^{*}_{t-j}.
```

The model's uncertainty at month $t$ is the spread of $d_t$ across paths, estimated directly from the simulation:

```math
\widehat{\mathrm{sd}}(d_{c,t}) = \sqrt{\frac{1}{M-1}\sum_{m=1}^{M}\big(d^{(m)}_{c,t}-\bar d_{c,t}\big)^2 }.
```

Ignoring the small cross-echoes, it also has a closed form (the lines in the figure), from Step 3's exercise:

```math
\mathrm{sd}(d_t) = \sigma\sqrt{\frac{1-b^{2t}}{1-b^{2}}},
```

which starts at $\sigma$ in month 1 and levels off at $\sigma/\sqrt{1-b^2}$: quickly when the echo $b$ is small (IPCA), slowly when it is close to 1 (CDI).

---

## 4.4 The same 2.000 futures every time

**Idea.** "Random" picks on a computer come from a recipe that produces numbers which look random. Starting the recipe from the same number (the **seed**) gives exactly the same sequence every time. We fix the seed, so:

- the charts don't jitter when you move a slider or redraw the page;
- comparisons are fair: when you change the investments or the amount, they face the same 2.000 futures;
- anyone can reproduce the results.

Changing the seed would give a different but statistically equivalent set of futures; with 2.000 paths the conclusions barely move.

**Formal.** A linear congruential generator:

```math
z_{k+1} = (1664525\, z_k + 1013904223) \bmod 2^{32},\qquad z_0 = 20261219,\qquad u_k = z_k / 2^{32} \in [0,1),
```

and the month picked is $J = \lfloor u_k \cdot T \rfloor + 1$.

---

## 4.5 What this step assumes

- **Months are picked independently.** Real surprises sometimes come in clusters (several large inflation surprises in a row in 2015 and 2021–22). The bootstrap shuffles months, so it keeps how big surprises are but not how they bunch together. The echo matrix carries some of that, not all.
- **Only surprises seen in history can happen.** A shock larger than anything between 2010 and 2026 cannot appear. Choosing an earlier start year adds the 2000s shocks to the bag.
- **The bag doesn't change.** The future is assumed to produce surprises like the chosen past period.
- **Calendar noise is included.** Part of the monthly CDI surprises is the varying number of business days (3.8); it averages out over a 3-year window.
