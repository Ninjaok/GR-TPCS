# Homework 2: Graphs and Networks · Solution (Python)

**MSc in Applied Mathematics for Industry, ISEL**
Exercises 1 and 2: Watts–Strogatz (WS) random networks $G_{(n,k,p)}$.

> Assignment: [homework_2.md](../../docs/assignments/homework_2.md)
> Code: [`solution.py`](solution.py) · run with `python solution.py` (see [How to run](#how-to-run))

The whole solution follows the course slides **`08-Small-World.pdf`** (in Portuguese). Computations were done in Python (NetworkX + NumPy + SciPy) with a fixed seed (`SEED = 42`), so **the figures and numbers here are reproducible**. Figures follow the [shared theme](../../docs/plot_theme.md).

---

## Formulas used (slide 08)

Let $K = k/2$ be the number of neighbours on each side of the ring.

| Quantity | Formula | Slide |
|---|---|---|
| Number of edges (does not change with $p$) | $m = \frac{nk}{2}$ | 13 |
| Expected number of rewired edges | $\frac{nk}{2} p$ | 13 |
| Mean distance, regular network | $\overline{d}(0) = \frac{n+2K-1}{4K}$ | 19 |
| Clustering, regular network | $cc(0) = \frac{3(K-1)}{2(2K-1)}$ | 18 |
| Mean distance, random network | $\overline{d}(1) \cong \frac{\ln n}{\ln k}$ | 20 |
| Clustering, random network | $cc(1) \cong \frac{k}{n}$ | 20 |
| Crossing point | $p_c$ : $\overline{d}(p)/\overline{d}(0) = cc(p)/cc(0)$ | 22 |

> **On notation.** Slides 18 to 20 write these formulas with $k$, but the examples on the same slides only agree with $K = k/2$: for $k = 4$ one gets $cc = 1/2$ with $K = 2$. The exact computation in Python confirms this reading.

**Algorithm (slide 13)**

1. **Step 1:** place the $n$ nodes on a ring and link each to its $K$ neighbours on each side.
2. **Step 2:** for each edge $\{u,v\}$, draw $r \sim U(0,1)$; if $r < p$, replace it by $\{u,w\}$, with $w$ chosen at random, without self-loops or repeated edges.
3. **Step 3:** stop when every edge has been considered once (function `generate_ws`).

---

## Exercise 1: $n = 10^4$, $k = 16$

### 1.1 Interpreting the figure

The figure shows, on logarithmic scales, the mean distance $\overline{d}(p)/\overline{d}(0)$ and the clustering $cc(p)/cc(0)$, divided by the regular network values. There are four zones:

| Zone | Distance | Clustering | Physical meaning |
|---|---|---|---|
| $p < 10^{-5}$ | unchanged | unchanged | no shortcuts yet: information passes neighbour to neighbour |
| $10^{-5} < p < 10^{-2}$ | falls a lot | almost unchanged | **a few shortcuts shrink the whole network** |
| $10^{-2} < p < 0.5$ | keeps falling slowly | starts to fall | neighbourhoods begin to break up |
| $p > 0.5$ | stable, at the minimum | collapses | practically random network |

**Why do the two curves react so differently?**

- A shortcut has a **global** effect on distance: it brings together its two ends and their neighbours.
- Its effect on clustering is only **local**: only triangles using the removed edge are lost.
- A triangle survives if none of its three edges is rewired, so $cc(p)/cc(0) \approx (1-p)^3$.

In a social network, this is when our friends know each other, yet a few distant contacts link us to the rest of the world.

### 1.2 Are there small worlds on $]10^{-3}, 10^{-1}[$?

**Yes.** First the extremes were checked:

| Case | Quantity | Theory | Simulation | |
|---|---|---|---|---|
| $p = 0$ | $\overline{d}$ | 312.97 | 312.97 | ✔ |
| $p = 0$ | $cc$ | 0.7000 | 0.7000 | ✔ |
| $p = 1$ | $\overline{d}$ | 3.32 | 3.64 | ✔ (same order) |
| $p = 1$ | $cc$ | 0.0016 | 0.0015 | ✔ |

Then **8 independent networks** were simulated for each of 31 values of $p$:

![Normalised distance and clustering versus p](figures/line_charts/01_small_world.png)

| $p$ | Shortcuts (mean) | $\overline{d}$ | $\overline{d}(p)/\overline{d}(0)$ | $cc(p)/cc(0)$ | $(1-p)^3$ |
|---|---|---|---|---|---|
| $10^{-5}$ | 1.5 | 254.66 | 0.814 | 1.000 | 1.000 |
| $10^{-4}$ | 7.5 | 124.47 | 0.398 | 1.000 | 1.000 |
| $10^{-3}$ | 77.4 | 27.73 | **0.089** | **0.997** | 0.997 |
| $10^{-2}$ | 817 | 8.76 | **0.028** | **0.970** | 0.970 |
| $10^{-1}$ | 7955 | 4.83 | **0.015** | **0.734** | 0.729 |
| 0.5 | 39,960 | 3.76 | 0.012 | 0.128 | 0.125 |
| 1 | 80,000 | 3.64 | 0.012 | 0.002 | 0 |

**Justification** (definition on slide 22): there is an interval $]p_1, p_2[$, with $p_2 < p_c$, where

- the distance **falls**: from 27.7 to 4.8 steps, already near the 3.64 of the random network ✔
- clustering stays **high**: between 73% and 99.7% of the regular value ✔
- $p_2 = 0.1 < p_c$ ✔

### 1.3 Estimate of $p_c$

Interpolating the crossing of the two curves in each of the 8 simulations:

$$p_c \approx 0.79 \quad (0.787 \pm 0.002)$$

**Analytic check.** At the crossing, $\overline{d}(p)/\overline{d}(0) \approx 0.0117$. Solving $(1-p)^3 = 0.0117$ gives $p \approx 0.77$, very close ✔

**Comparison with the assignment figure.** There the crossing reads $p \approx 0.5$. Clustering falls faster: about 0.55 at $p = 0.1$, close to $(1-p)^6 = 0.53$ rather than $(1-p)^3 = 0.73$. One compatible explanation is that each edge had **two** chances of being rewired in that simulation, one per end. Our crossing would then move to $1 - \sqrt{1 - 0.787} \approx 0.54$. This is a hypothesis, since the assignment does not say how the figure was made.

### 1.4 Difficulties in obtaining the values

| Difficulty | Why | How it was handled |
|---|---|---|
| Computational cost | the exact distance needs a search from each of the $10^4$ nodes | estimated from 64 nodes per network |
| Fluctuations at small $p$ | at $p = 10^{-6}$ only 0.08 shortcuts are expected | 8 networks per $p$, with a min–max band |
| Many orders of magnitude | $p$ goes from $10^{-7}$ to 1 | logarithmic scale and extra points near 1 |
| Sensitive crossing | it happens near 0.01, where $cc$ changes very fast | logarithmic interpolation |
| No formula for $0 < p < 1$ | there is no simple closed form for $\overline{d}$ | numerical simulation |
| Condition $n \gg k \gg \ln n$ | here $k = 16$ and $\ln n = 9.2$, only weakly met | taken into account when interpreting |

---

## Exercise 2: $n = 40$, $k = 6$

### 2.1 Building the networks

All have $m = nk/2 = 120$ edges. One network per value of $p$, with shortcuts in orange:

<table>
  <tr>
    <td width="50%"><img src="figures/networks/02_network_p0.png" alt="Network with p = 0" width="100%"></td>
    <td width="50%"><img src="figures/networks/03_network_p002.png" alt="Network with p = 0.02" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figures/networks/04_network_p02.png" alt="Network with p = 0.2" width="100%"></td>
    <td width="50%"><img src="figures/networks/05_network_p1.png" alt="Network with p = 1" width="100%"></td>
  </tr>
</table>

| $p$ | Expected rewirings $120p$ | Obtained | $\overline{d}$ | Diameter | $cc$ | Degree min–max |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 3.769 | 7 | 0.600 | 6–6 |
| 0.02 | 2.4 | 1 | 3.578 | 7 | 0.586 | 5–7 |
| 0.2 | 24 | 22 | 2.467 | 5 | 0.385 | 4–8 |
| 1 | 120 | 120 | 2.146 | 4 | 0.089 | 4–9 |

**Means of 500 networks** (± standard deviation), all connected:

| $p$ | $\overline{d}$ | $cc$ |
|---|---|---|
| 0 | 3.769 ± 0.000 | 0.600 ± 0.000 |
| 0.02 | 3.287 ± 0.251 | 0.569 ± 0.020 |
| 0.2 | 2.412 ± 0.069 | 0.353 ± 0.043 |
| 1 | 2.183 ± 0.017 | 0.134 ± 0.023 |

### 2.2 Degree distribution

<table>
  <tr>
    <td width="50%"><img src="figures/bar_charts/06_degrees_p0.png" alt="Degrees with p = 0" width="100%"></td>
    <td width="50%"><img src="figures/bar_charts/07_degrees_p002.png" alt="Degrees with p = 0.02" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figures/bar_charts/08_degrees_p02.png" alt="Degrees with p = 0.2" width="100%"></td>
    <td width="50%"><img src="figures/bar_charts/09_degrees_p1.png" alt="Degrees with p = 1" width="100%"></td>
  </tr>
</table>

We go from a **single degree** ($p = 0$) to an increasingly spread distribution around 6. The mean degree is always $k = 6$, since no edge is created or destroyed.

> **Note on slide 29.** The formula there gives $P[\delta(v) = j] = 0$ for $j < k$. That matches a variant in which shortcuts are *added*. In the algorithm of slide 13 edges are *replaced*, so some nodes have degree 4 or 5. Degree never falls below $K = 3$.

### 2.3 Characterisation of each network

- **$p = 0$, regular network.** Every node has degree 6. $cc = 0.6$ as predicted ($K = 3$) ✔ and $\overline{d} = 3.77$ is near the theoretical 3.75 ✔. **Not a small world.**
- **$p = 0.02$, almost regular.** On average clustering falls 5% and distance 13%. A single shortcut already shows.
- **$p = 0.2$, small world.** $\overline{d} = 2.41$ is near the random network (2.18) and $cc = 0.35$ is still 2.6 times larger. **The best trade-off of the four.**
- **$p = 1$, random network.** $\overline{d}$ approaches $\ln n / \ln k = 2.06$ ✔ and $cc = 0.134$ is of the order of $k/n = 0.15$ ✔.

**Limitation.** With $n = 40$ the condition $n \gg k \gg \ln n$ does not hold. The distance can only fall from 3.77 to 2.18, so the effect is much weaker than in Exercise 1.

---

## Summary

| Network | Clustering | Mean distance | Small world? |
|---|---|---|---|
| Regular ($p = 0$) | high | high | no |
| Intermediate | high | low | **yes** |
| Random ($p = 1$) | low | low | no |

- **A few shortcuts** are enough to shorten distances; destroying clustering needs many rewirings.
- In Exercise 1 the property holds on $]10^{-3}, 10^{-1}[$ and $p_c \approx 0.79$.
- **Limitation of the model** (slide 33): degrees vary little and there are no hubs, the subject of Homework 3.

---

## How to run

```bash
# from the repository root
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python solutions/homework_2/solution.py
```

The program prints the numeric report and saves the figures in `figures/`.
