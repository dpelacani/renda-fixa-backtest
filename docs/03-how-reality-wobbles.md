# Step 3. How reality wobbles around the forecast

**Goal of this step.** The Focus forecast (Step 2) gives us the *centre* of the future. Here we learn, from history, the *style* of the wobbles around it: how long a surprise lingers, whether CDI and inflation drag each other along, and what fresh surprises look like. We don't use history for levels, only for movement.

---

## 3.1 The data

**Idea.** For every month since 2000 we have two numbers: that month's CDI and that month's IPCA, in % a month. Using 2010–2026 (the chosen period), that is about 200 months.

**Formal.** A sequence of pairs

```math
y_t = \begin{pmatrix} c_t \\ \pi_t \end{pmatrix}, \qquad t = 1,\dots,T,
```

with $c_t$ = CDI and $\pi_t$ = IPCA in month $t$.

---

## 3.2 One variable: does last month predict this month?

**Idea.** Plot one dot per month: last month's CDI across, this month's CDI up. The dots lie almost on a straight line close to the diagonal, because CDI barely changes from one month to the next. We draw the line that fits them best: the one that makes the vertical gaps between dots and line as small as possible overall.

![CDI: this month against last month](img/step03-01.png)

**Formal.** The fitted line is the **echo rule**, an AR(1) model (autoregressive, one month back):

```math
c_t = a + b\,c_{t-1} + \varepsilon_t
```

- $b$: slope of the line (here 0,95)
- $a$: intercept, where the line crosses the vertical axis (here 0,043)
- $\varepsilon_t$: the vertical gap for month $t$, that month's **surprise**

"Best fit" means least squares:

```math
\min_{a,b}\ \sum_t \big(c_t - a - b\,c_{t-1}\big)^2
\quad\Rightarrow\quad
b = \frac{\mathrm{Cov}(c_{t-1}, c_t)}{\mathrm{Var}(c_{t-1})},\qquad a = \bar c_t - b\,\bar c_{t-1}.
```

The slope is "how much consecutive months move together" divided by "how much last month moves on its own".

---

## 3.3 What the slope means

**Idea.** Apply the rule repeatedly: start from a value, read off next month on the line, use that as the new "last month", and repeat. You walk a staircase towards the point where the line crosses the diagonal, the **resting level**, where this month equals last month. The slope decides how fast you get there:

- slope 1: the line *is* the diagonal, nothing pulls back, a deviation never fades;
- slope 0: the line is flat, you're back at rest after one month;
- slope 0,95 (CDI): a gentle pull, half of any gap gone after about 13 months.

![The rule applied month after month](img/step03-02.png)

The dots are chained: each dot's height ("this month") is the next dot's horizontal position ("last month"). That's why the series can travel along the diagonal over the years, through many small steps.

**Formal.** The resting level $\mu$ solves "this = last" with no surprise:

```math
\mu = a + b\,\mu \quad\Rightarrow\quad \mu = \frac{a}{1-b}\qquad(\text{CDI: } \approx 0{,}82\% \text{ a month}).
```

Subtracting it from the rule gives the same rule written as **deviations from rest**:

```math
(c_t - \mu) = b\,(c_{t-1} - \mu) + \varepsilon_t .
```

With no new surprises a deviation is multiplied by $b$ every month, so by $b^k$ after $k$ months. Half is gone when

```math
b^{k} = \tfrac12 \quad\Rightarrow\quad k_{1/2} = \frac{\ln(1/2)}{\ln b}\qquad(\text{CDI}: \approx 13\text{–}14\ \text{months}).
```

---

## 3.4 Inflation behaves differently

**Idea.** The same plot for IPCA is much more scattered, and its best line is much flatter (slope about 0,53). Last month's inflation is a weak guide to this month's, and about half of any surprise is gone within a month. Its surprises are also large compared with its typical values.

![IPCA: this month against last month](img/step03-03.png)

**Formal.** Same model, different numbers:

```math
\pi_t = a_\pi + b_\pi\,\pi_{t-1} + \varepsilon^{\pi}_t,\qquad b_\pi \approx 0{,}53,\quad k_{1/2} \approx 1\ \text{month}.
```

How much each line explains is measured by $R^2$, the share of the dots' vertical spread captured by the line: about 0,90 for CDI and 0,28 for IPCA.

---

## 3.5 Two variables: a plane instead of a line

**Idea.** Now let *both* last month's CDI and last month's IPCA help predict this month's CDI. With two inputs the scatter plot becomes 3D, and instead of a line we fit a tilted **plane**. The gap for each dot is still its vertical distance to the plane, measured along the "this month" axis, exactly as with the line. Its slope along the CDI direction is CDI's own echo (0,95). Its slope along the IPCA direction is the **cross-echo**: does last month's inflation push CDI? In our data the plane is almost flat in that direction (0,036), so the push is small. We fit a second plane for IPCA the same way.

![This month's CDI as a plane over last month's CDI and IPCA](img/step03-04.png)

The IPCA plane looks very different. It rises along the IPCA direction (own echo about 0,52, much flatter than CDI's), barely moves along the CDI direction (cross-echo about −0,08: a slightly higher CDI last month means slightly lower inflation now), and many dots sit far above or below it, because inflation surprises are large.

![This month's IPCA as a plane over last month's CDI and IPCA](img/step03-05.png)

**Formal.** Two equations, each a plane fitted by least squares:

```math
\begin{aligned}
c_t   &= a_c   + \phi_{cc}\,c_{t-1} + \phi_{c\pi}\,\pi_{t-1} + \varepsilon^{c}_t
\\ \pi_t &= a_\pi + \phi_{\pi c}\,c_{t-1} + \phi_{\pi\pi}\,\pi_{t-1} + \varepsilon^{\pi}_t
\end{aligned}
```

Stacked, this is a **VAR(1)** (vector autoregression):

```math
y_t = a + \Phi\, y_{t-1} + \varepsilon_t,
\qquad
\Phi = \begin{pmatrix}\phi_{cc} & \phi_{c\pi}\\ \phi_{\pi c} & \phi_{\pi\pi}\end{pmatrix}
\approx \begin{pmatrix}0{,}95 & 0{,}04\\ -0{,}08 & 0{,}52\end{pmatrix}.
```

$\Phi$ is the **echo matrix**: a rule for *moving* a point (this month's deviation) to next month.

---

## 3.6 Surprises come in pairs

**Idea.** Each month now leaves two gaps, one per plane: a CDI surprise and an IPCA surprise. Plot all ~200 pairs and you get the **cloud of fresh surprises**. Its width shows how big CDI surprises are, its height how big IPCA surprises are, and its tilt whether they tend to arrive together. In 2010–2026 the cloud is not tilted at all: in the same month, CDI and IPCA surprises are unrelated.

![Cloud of monthly surprise pairs](img/step03-06.png)

We keep the actual dots, not just the ellipse, so the simulation reuses real surprises, odd ones included.

**Formal.** The cloud's shape is the covariance matrix of the surprises\*:

```math
\Omega = \begin{pmatrix}\sigma_c^2 & \rho\,\sigma_c\sigma_\pi\\ \rho\,\sigma_c\sigma_\pi & \sigma_\pi^2\end{pmatrix},
\qquad \rho \approx 0{,}00 \ (2010\text{–}2026).
```

Note the difference: $\Phi$ *moves* points from one month to the next, while $\Omega$ *describes the shape* of a cloud.

<sub>\* $\Omega$ is the plain sample covariance of the ~200 surprise pairs (averages of squared and cross-multiplied deviations from the mean), not the result of fitting a distribution. It equals what a maximum-likelihood fit of a multivariate Gaussian would give (up to dividing by $N$ instead of $N-1$), and the ellipses in the figure are that Gaussian's 1 and 2 standard-deviation contours. The simulation, however, uses neither: it redraws the actual surprise pairs, so features a Gaussian would smooth away, such as the inflation surprise near $-1{,}2$, are kept.</sub>

---

## 3.7 What we keep and what we drop

**Idea.** Each fitted plane carries three ingredients:

- its **height** (the intercept), which together with the tilts sets where the rates settle when left alone: the historical resting level;
- its **tilts** (the echo matrix $\Phi$), which say how a deviation carries over from one month to the next and how fast it fades;
- the **gaps** (the surprise pairs), which say what new deviations look like.

The resting level is a summary of the *past*. Over 2010–2026 it sits at about 10,3% a year for CDI and 5,6% for IPCA; over 2000–2026, at about 11,8% and 6,0%. If we simulated with the intercepts, every future would drift towards those historical averages, whatever the economy looks like today. But we already have a better answer for *where* rates are heading: the Focus path from Step 2.

So we split the job in two:

- **Focus decides the centre**: where rates are expected to be, month by month.
- **History decides the wobbles**: we keep only the tilts and the surprises, and apply them to the *deviation* from the Focus path, never to the rate itself.

A simulated future is then built in two moves. First, a deviation starts at zero and is pushed each month by a surprise, while the echo matrix pulls it back towards zero ("back on forecast"); with CDI's slow echo, a push lingers for a year or more. Second, that deviation is added to the Focus path. The left panel shows six deviation paths for CDI; the right panel shows the same six added to the Focus path, which is what a few simulated futures look like.

![Deviation paths, and the simulated futures they produce around the Focus path](img/step03-07.png)

The month-to-month jitter in these paths is partly the calendar noise mentioned in 3.8; over a 3-year window it averages out.

**Formal.** Let $d_t$ be the deviation of the simulated rates from the Focus path $(\bar c_t,\bar\pi_t)$:

```math
d_t = \begin{pmatrix} c_t - \bar c_t \\ \pi_t - \bar\pi_t \end{pmatrix}.
```

Starting from the fitted model $y_t = a + \Phi\thinspace y_{t-1} + \varepsilon_t$, we drop $a$ and apply the same tilts and surprises to deviations:

```math
d_t = \Phi\, d_{t-1} + \varepsilon^{*}_t,\qquad d_0 = 0,
\qquad\qquad
\begin{pmatrix} c_t\\ \pi_t\end{pmatrix} = \begin{pmatrix} \bar c_t\\ \bar\pi_t\end{pmatrix} + d_t ,
```

where $\varepsilon^{*}_t$ is one of the historical surprise pairs, drawn at random (Step 4).

Two properties follow:

- **The centre is Focus.** The surprises average to zero, so the deviations average to zero, and the simulated rates average to the Focus path.
- **The fading is history's.** With no new surprises, a deviation $k$ months later is $\Phi^{k}$ times today's, the two-variable version of $b^{k}$ from 3.3.

For comparison, keeping the intercept would make the rates rest at the historical level $\mu$, the point where "this month = last month":

```math
\mu = a + \Phi\,\mu \quad\Rightarrow\quad \mu = (I-\Phi)^{-1} a ,
```

which is exactly the pull towards the past that we want to avoid.

---

## 3.8 What this step assumes

- Relationships are straight lines (planes).
- Only last month matters directly.
- The echo matrix and the surprise cloud stay the same throughout the period you choose, and into the future.
- Part of the monthly CDI "surprise" is really calendar noise (months with fewer business days pay less). It averages out over 3 years.

---

## Exercise: which wanders further over 3 years?

**Question.** Over a 3-year window, which do you expect to stray further from its forecast *on average*, CDI or IPCA? Use two facts from this step: how big each one's monthly surprises are (3.6), and how long each one's surprises linger (3.3 and 3.4).

**Worked solution.**

**Step 1: compare the sizes.** IPCA's monthly surprises are not double CDI's but about **3,4 times** larger (typical size 0,31 vs 0,09 pp per month). So in the first months IPCA is far ahead (panel 1).

**Step 2: follow three effects in turn.**

1. **One surprise, then nothing new** (panel 1). IPCA's big push fades within a few months; CDI's small push is still visible after three years.
2. **A new surprise every month** (panel 2). Deviations pile up: today's deviation is the sum of all past surprises, each shrunk by its age. IPCA's old surprises vanish, so its deviation levels off almost immediately. CDI's old surprises are still there, so its deviation keeps growing for years. Even so, month by month, IPCA's deviation is still *larger* at 36 months.
3. **Averaged over the window** (panel 3). This is what matters for a 3-year investment, because your result depends on the *average* rate over the window. IPCA's deviations flip sign within weeks, so its ups and downs cancel in the average. CDI's deviation stays on the same side of the forecast for many months, so nothing cancels. Over 36 months CDI's average strays about **1,8 times** further than IPCA's.

![Three effects: fading, piling up, and averaging](img/step03-08.png)

**Answer: CDI.** **persistent deviations don't cancel when you average them**, while short-lived ones do.

**Formal.**

With echo $b$ and typical surprise size $\sigma$ (both per month):

**Panel 1, one surprise fading:**

```math
\text{left after } k \text{ months} = \sigma\, b^{k}.
```

**Panel 2, surprises piling up.** Today's deviation is a weighted sum of all past surprises, $d_n = \sum_{j=0}^{n-1} b^{j}\thinspace \varepsilon_{n-j}$. Independent surprises add in variance:

```math
\mathrm{sd}(d_n) = \sigma\sqrt{\frac{1-b^{2n}}{1-b^{2}}} \;\xrightarrow{\;n\to\infty\;}\; \frac{\sigma}{\sqrt{1-b^{2}}}
\qquad
\begin{cases}\text{CDI: } 0{,}09/\sqrt{1-0{,}95^2} \approx 0{,}29\\[2pt] \text{IPCA: } 0{,}31/\sqrt{1-0{,}52^2} \approx 0{,}36\end{cases}
```

The factor $1/\sqrt{1-b^2}$ is how much persistence amplifies: about 3,2 for CDI but only 1,2 for IPCA.

**Panel 3, the average over $n$ months.** Once the window is much longer than the half-life, a deviation behaves like a surprise that counts $1/(1-b)$ times, and averaging $n$ months divides by $\sqrt n$:

```math
\mathrm{sd}\!\Big(\tfrac{1}{n}\textstyle\sum_{t=1}^{n} d_t\Big) \;\approx\; \frac{\sigma}{(1-b)\sqrt n}.
```

- IPCA ($1/(1-b) \approx 2$): $0{,}31/(0{,}48\cdot 6) \approx 0{,}11$, matching panel 3.
- CDI ($1/(1-b) = 20$): the formula gives about 0,30, but 36 months is not yet "much longer" than CDI's 13-month half-life, so the simulated value is lower (about 0,18). It is still well above IPCA's.

The contrast in that last formula is the whole answer: CDI's small $\sigma$ is multiplied by 20, IPCA's large $\sigma$ only by 2.

