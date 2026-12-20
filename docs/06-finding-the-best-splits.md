# Step 6. Finding the best splits: the efficient frontier

**Goal of this step.** Step 5 left us with the outcome table $\mathbf V$: 2.000 possible final values for each investment, all computed on the same futures. Now we use it to answer the decision from Step 1: **how should the money be split?** There's no single best answer, because "best" trades off two things: a higher outcome on average, and a narrower spread. This step finds every split that makes that trade-off efficiently. Step 7 then reads each one in plain terms (bad case, chance of beating CDI) and picks a default.

**Running example.** Same five products and R$40.000 as Step 5, measured **in today's reais** (the dashboard's Real toggle). Section 6.5 explains why the nominal view gives a trivial answer here.

---

## 6.1 A mix's average is simple. Its risk is not.

**Idea.** For any split, two numbers summarise its cloud of 2.000 outcomes:

- **its expected outcome**, which is just the weighted average of the products' expected outcomes. 50/50 of two products lands exactly halfway between their averages.
- **its risk**, the standard deviation of the mix's outcome. This is *not* the weighted average of the products' risks. It depends on **how the two move together** (5.5).

Panel 1 draws every split of three pairs in the plane of risk (across) against expected outcome (up). Each curve runs from 100% of one product to 100% of the other.

- **Fibra Pre + Fibra IPCA+: a straight line (correlation 1,00).** In real terms both depend on one thing only, the price level $D$ (5.4): a high-inflation future hurts both, in proportion. So mixing them doesn't cancel anything. It only dials how much inflation risk you carry: halfway in money is halfway in risk.
- **Fibra Pre + Ouribank: bows to the left (correlation 0,52).** In some futures one does well while the other doesn't, so part of their swings cancel. The mix is less risky than the straight line between them would suggest. That bow is **diversification**.

![Risk and expected outcome of every split between two investments](img/step06-01.png)

**Formal.** Let $\mu \in \mathbb R^n$ and $\Sigma \in \mathbb R^{n\times n}$ be the means and covariance of the outcomes from Step 5. A split $x \in \Delta_n$ has

```math
\mathbb E[W(x)] = \mu^{\top}x = \sum_i x_i\,\mu_i,
\qquad
\mathrm{Var}[W(x)] = x^{\top}\Sigma\,x = \sum_i\sum_k x_i x_k \Sigma_{ik}.
```

The mean is linear in $x$. The variance is quadratic, and its cross terms $x_i x_k\Sigma_{ik}$ are where co-movement enters. For two products with weight $w$ on the first,

```math
\sigma^2(w) = w^2\sigma_1^2 + (1-w)^2\sigma_2^2 + 2w(1-w)\,\rho\,\sigma_1\sigma_2 .
```

With $\rho = 1$ this is a perfect square, $\sigma(w) = w\sigma_1 + (1-w)\sigma_2$: a straight line. With $\rho \lt  1$ the cross term is smaller, so $\sigma(w)$ lies below that line, and the curve bows left. The lower $\rho$, the bigger the bow.

---

## 6.2 The efficient frontier: the upper-left edge of all splits

**Idea.** With five products there are infinitely many splits. Panel 2 shows 6.000 random ones as grey dots. A split is **efficient** if no other split gives a higher expected outcome for the same risk (or equivalently, less risk for the same expected outcome). Graphically: it sits on the **upper-left edge** of the cloud. Nothing reaches above or to the left of that edge. That edge is the **efficient frontier** (pink).

Every split off the frontier is beaten by one on it, so the frontier is the only menu worth looking at. Moving along it is a pure trade: each step to the right buys more expected outcome with more risk.

Here the frontier is just the straight line from 100% Fibra IPCA+ to 100% Fibra Pre (panel 3 shows the shares along it). The other three never appear:

- **Ouribank and LCA Agrolend** have lower averages than Fibra Pre *and* about twice its risk. Their diversification bow (6.1) helps, but not enough to make up for starting so far down and to the right.
- **LCA BV Pre** has about the same risk as Fibra Pre with a lower average. Being exempt from IR doesn't make up for a rate 3,1 points lower.

![Random splits, the efficient frontier, and the shares along it](img/step06-02.png)

**Formal.** For a risk budget $s$, the efficient split is

```math
x^{\star}(s) = \arg\max_{x\in\Delta_n}\ \mu^{\top}x
\quad\text{subject to}\quad x^{\top}\Sigma x \le s^2,
```

and the frontier is the curve $s \mapsto \big(s,\space \mu^{\top}x^{\star}(s)\big)$ for $s$ between the least risky split and the riskiest one worth having. This is **Markowitz's mean-variance problem** (1952), with the constraints of the simplex: no borrowing or short-selling, all the money invested.

---

## 6.3 Tracing the frontier with a risk-aversion dial

**Idea.** Rather than solve the constrained problem for each $s$, give each split a **score** that rewards expected outcome and penalises risk, with a dial $\lambda$ for how much you dislike risk:

```math
\text{score}(x) = \text{expected outcome} - \tfrac{\lambda}{2}\times\text{variance}.
```

On the simplex, the score is a **landscape** with a single hilltop (panels 4 and 5, for three products, lighter = higher). The best split for that $\lambda$ is the hilltop.

- **Small $\lambda$ (panel 4):** risk barely counts, so the landscape tilts towards the highest-average corner. The hilltop is 100% Fibra Pre.
- **Large $\lambda$ (panel 5):** the variance penalty curves the landscape and pulls the hilltop toward low-risk splits. At $\lambda = 3$ it sits at about 52% Fibra Pre and 48% Fibra IPCA+, on the bottom edge (no Ouribank).

Turning the dial from small to large slides the hilltop along the frontier, from the highest-average end to the lowest-risk end. The dashboard turns it through 45 settings and keeps every hilltop it finds.

![Score landscape on the simplex of three products, for a low and a high risk aversion](img/step06-03.png)

**Formal.** For each $\lambda \gt  0$, solve

```math
x^{\star}_{\lambda} = \arg\max_{x\in\Delta_n}\ \Big(\mu^{\top}x - \tfrac{\lambda}{2}\,x^{\top}\Sigma\,x\Big).
```

The objective is concave (because $\Sigma$ is positive semi-definite) and the simplex is convex, so there's one hilltop and no false peaks. Each $x^\star_\lambda$ is efficient: if another split had the same variance and a higher mean, it would have a higher score. As $\lambda$ runs from 0 to $\infty$, $x^{\star}_\lambda$ traces the frontier from the highest-mean corner to the minimum-variance split. (This is the Lagrangian form of 6.2, with $\lambda/2$ as the multiplier on the risk budget.)

**Interpreting $\lambda/2$: a shadow price.** A *shadow price* is how much the best achievable result would improve if a constraint were loosened by one unit. Nobody sells that extra unit, so it has no market price, but the optimisation reveals what it would be worth. In Step 6 the constraint is the risk budget (variance $\le s^2$), and $\lambda/2$ is its shadow price: how much expected outcome one more unit of allowed variance would buy. It changes along the frontier, like a suitcase's weight limit: the second extra kilo (for a pair of shoes) is worth more to you than the fifth (for a third jumper). It's high at the low-risk end, where a little risk buys a lot, and low at the high-risk end. Formally, if $\mu^{\star}(s^2)$ is the best expected outcome for a variance budget $s^2$, then

```math
\frac{d\mu^{\star}}{d(s^2)} = \frac{\lambda}{2},
```

the slope of the frontier when variance is on the horizontal axis.

The dashboard uses $\lambda_k = 10^{-2+0{,}15k}$ for $k = 0,\dots,44$, a log-spaced sweep from 0,01 to about 40.000.

---

## 6.4 How the computer climbs the hill

**Why climb at all? Isn't there a formula?** Partly. If the only rule were "shares sum to 100%" (negative shares allowed, which means short-selling), setting the gradient of the score to zero gives a closed form:

```math
x^{\star}(\lambda) = \frac{\Sigma^{-1}\mathbf 1}{\mathbf 1^{\top}\Sigma^{-1}\mathbf 1} + \frac{1}{\lambda}\,\Sigma^{-1}\big(\mu - m\,\mathbf 1\big),
\qquad m = \frac{\mathbf 1^{\top}\Sigma^{-1}\mu}{\mathbf 1^{\top}\Sigma^{-1}\mathbf 1}.
```

That's the minimum-variance split plus a fixed tilt scaled by $1/\lambda$, so every frontier split is a blend of the same two splits (Merton, 1972). Two things break it here:

1. **No negative shares.** At the optimum each product is either in (positive share) or out (exactly zero). For the products that are in, the formula above holds, restricted to them. But which ones are in is unknown in advance, and it changes along the frontier: there are $2^n - 1$ candidate subsets. The exact method, Markowitz's *critical line algorithm*, walks along the frontier and recomputes the formula each time a product enters or leaves. The result is one formula per stretch of frontier.
2. **$\Sigma$ is often not invertible.** In real terms Fibra Pre and Fibra IPCA+ are perfectly correlated, and so are Ouribank and Agrolend (5.5). In nominal terms the prefixados have zero variance. Any of these makes $\Sigma$ singular, so $\Sigma^{-1}$ doesn't exist without special handling.

An iterative climb sidesteps both: zero shares and a singular $\Sigma$ need no special cases, for any set of products. The price is accuracy only to within 400 iterations and 45 values of $\lambda$, an error far smaller than the Monte Carlo noise from using 2.000 futures.

**Idea.** Start at the equal split (the centre of the triangle) and repeat two moves (the arrows in panels 4 and 5):

1. **Step uphill.** Move a little in the direction the score rises fastest (the gradient).
2. **Snap back onto the triangle.** The step may leave the simplex: a negative share, or shares no longer summing to 100%. Replace it with the **nearest valid split**. In practice this subtracts the same amount from every share and sets any that go negative to zero.

After 400 rounds the point has settled on the hilltop. That's **projected gradient ascent**.

Two details make it reliable for any set of products:

- **Rescaling.** Outcomes are in reais, so $\mu$ is in the tens of thousands and $\Sigma$ in the millions. Both are divided by a typical spread $\kappa$ first, so the same step size and $\lambda$ grid suit any amount invested.
- **Step size.** The step $\eta = 1/(\lambda\thinspace \mathrm{tr}\thinspace \Sigma' + 1)$ shrinks as the landscape gets more curved (large $\lambda$), so the climb never overshoots the hilltop.

Finally the 45 hilltops, plus the 100% highest-average split, are sorted by risk, and any that doesn't improve the expected outcome over the previous one is dropped. What remains is the frontier the dashboard draws. Here it has 8 points, listed in the table at the end.

**Formal.** Rescale with $\kappa = \sqrt{\mathrm{tr}\thinspace \Sigma/n}$, so that $\mu' = \mu/\kappa$ and $\Sigma' = \Sigma/\kappa^2$. The gradient of the score is

```math
\nabla\!\left(\mu'^{\top}x - \tfrac{\lambda}{2}x^{\top}\Sigma'x\right) = \mu' - \lambda\,\Sigma' x .
```

From $x^{(0)} = (1/n,\dots,1/n)$, iterate $j = 0,\dots,399$:

```math
x^{(j+1)} = \Pi_{\Delta}\!\Big(x^{(j)} + \eta\,\big(\mu' - \lambda\Sigma' x^{(j)}\big)\Big),
\qquad \eta = \frac{1}{\lambda\,\mathrm{tr}\,\Sigma' + 1}.
```

$\Pi_\Delta$ is the Euclidean projection onto the simplex, the nearest point in $\Delta_n$:

```math
\Pi_\Delta(y) = \max(y - \theta\,\mathbf 1,\ 0),
```

with the threshold $\theta$ chosen so the result sums to 1. Sort $y$ in decreasing order as $u_1 \ge \dots \ge u_n$, find the largest $\rho$ with $u_\rho - \frac{1}{\rho}\big(\sum_{j\le\rho}u_j - 1\big) \gt  0$, and set $\theta = \frac{1}{\rho}\big(\sum_{j\le\rho}u_j - 1\big)$ (Duchi et al., 2008).

Rescaling doesn't change the solutions: maximising $\mu'^\top x - \frac{\lambda}{2}x^\top\Sigma' x$ is the same as maximising $\mu^\top x - \frac{\lambda}{2\kappa}x^\top\Sigma x$, so it only relabels the dial.

---

## 6.5 In nominal reais the frontier collapses to one point

**Idea.** Switch the measuring stick to nominal reais and the answer is immediate. Fibra Pre has the **highest** expected outcome (R$56,8k) and **zero** risk, since it pays the same reais in every future (5.3). It beats every other split on both counts, so the whole frontier is the single point "100% Fibra Pre".

That's not a bug. It's the honest answer to the nominal question: *if what matters is a fixed number of reais in 2029, a prefixado that pays the most reais is unbeatable*. The real view is the one where the trade-off appears, because there the prefixado carries inflation risk and IPCA+ doesn't.

**Formal.** If some product $i$ has $\Sigma_{ii} = 0$ and $\mu_i = \max_k \mu_k$, then for any split $x$, $\mu^\top x \le \mu_i$ and $x^\top\Sigma x \ge 0 = \Sigma_{ii}$, so the corner $e_i$ is efficient and dominates everything else.

---

**The frontier in the running example (real, R$ of today, 2.000 futures):**

| Point | Fibra Pre | Fibra IPCA+ | Expected | Risk (sd) |
|---|---|---|---|---|
| 1 (lowest risk) | 0% | 100% | 47.748 | 191 |
| 2 | 3% | 97% | 47.802 | 231 |
| 3 | 8% | 92% | 47.929 | 327 |
| 4 | 17% | 83% | 48.109 | 461 |
| 5 | 29% | 71% | 48.363 | 651 |
| 6 | 45% | 55% | 48.722 | 920 |
| 7 | 69% | 31% | 49.228 | 1.300 |
| 8 (highest expected) | 100% | 0% | 49.901 | 1.804 |

**What mean-variance leaves out.** Standard deviation treats a pleasant surprise the same as an unpleasant one, and summarises the whole cloud by its width. The frontier only tells you which splits are worth considering. To choose among them, Step 7 goes back to the full table $\mathbf V$ and reads each frontier split's actual bad case, its range and its chance of beating 100% CDI.

*References: Markowitz, H. (1952), "Portfolio Selection", Journal of Finance. Merton, R. C. (1972), "An analytic derivation of the efficient portfolio frontier", Journal of Financial and Quantitative Analysis. Duchi, J., Shalev-Shwartz, S., Singer, Y. and Chandra, T. (2008), "Efficient projections onto the ℓ1-ball for learning in high dimensions", ICML.*
