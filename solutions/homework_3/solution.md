# Homework 3: Graphs and Networks · Solution (Python)

**MSc in Applied Mathematics for Industry, ISEL**
Exercises 1 and 2: scale-free networks, Barabási–Albert (BA) and Dorogovtsev–Mendes.

> Assignment: [homework_3.md](../../docs/assignments/homework_3.md)
> Code: [`solution.py`](solution.py) · run with `python solution.py` (see [How to run](#how-to-run))

The whole solution follows the course slides **`09-Redes-Livres-de-Escala.pdf`** (in Portuguese). Computations were done in Python (NetworkX + NumPy + SciPy) with fixed seeds, so **the figures and numbers here are reproducible**. Figures follow the [shared theme](../../docs/plot_theme.md).

---

## Formulas used (slide 09)

| Quantity | Formula | Slide |
|---|---|---|
| Preferential attachment | $P_t[u] = \delta_t(u) / \sum_w \delta_t(w)$ | 19 |
| Power law | $P[\delta(v)=k] = c k^{-\alpha}$ | 5 |
| Expected maximum degree | $k_{max} \cong k_{min} n^{1/(\alpha-1)}$ | 15 |
| Exponent of generalised BA | $\alpha = 2 + \frac{1}{1+2a}$ | 26 |
| Clustering (estimate) | $cc \cong (\ln n)^2 / n$ | 29 |
| Mean distance, $2 < \alpha < 3$ | $\overline{d} \cong \ln(\ln n) / \ln(\alpha-1)$ | 34 |

| Exponent | Mean distance | Name |
|---|---|---|
| $2 < \alpha < 3$ | $\sim \ln(\ln n)$ | ultra-small worlds |
| $\alpha = 3$ | $\sim \ln n / \ln(\ln n)$ | classic BA |
| $\alpha > 3$ | $\sim \ln n$ | small worlds |

---

## Exercise 1

### a) Type of network and algorithm

It is a **Barabási–Albert random network** with $n_0 = 3$ and $m = 3$.

| What the figure shows | Model property |
|---|---|
| one node arrives at a time | **growth** |
| each new node brings 3 edges | fixed $m = 3$ |
| old edges never change | no rewiring |
| old nodes keep gaining edges | compatible with **preferential attachment** |

**Algorithm** (slide 19)

1. **Step 1:** start with 3 nodes in a triangle, figure (a).
2. **Step 2:** at each time $t$, add a new node $v_t$.
3. **Step 3:** link $v_t$ to 3 distinct nodes, chosen one at a time with probability $P_t[u]$.
4. **Step 4:** repeat steps 2 and 3 until the network has $n$ nodes.

So $n(t) = 3 + t$ and $m(t) = 3 + 3t$: the figure has 3, 6, 9, 12 and 15 edges ✔

### b) Implementation and sixth step

The program runs the algorithm with successive seeds until it matches the figure (seed 1797) and **continues the same run** to the sixth step.

![Reproduction of the figure and sixth step](figures/networks/01_ba_sequence.png)

| Step | New node | Joins | Probability (preferential) | Probability (uniform) |
|---|---|---|---|---|
| (b) | 4 | 1, 2, 3 | 1 | 1 |
| (c) | 5 | 2, 3, 4 | 0.250 | 0.250 |
| (d) | 6 | 2, 3, 5 | 0.105 | 0.100 |
| (e) | 7 | 1, 2, 5 | 0.047 | 0.050 |
| **(f)** | **8** | **2, 5, 6** | 0.035 | 0.029 |

> **What the figure cannot show.** The probability of the sequence (b)–(e) is 0.00124 with preferential attachment and 0.00125 with uniform choice. They are practically equal: five steps are not enough to tell the two rules apart. The identification as BA rests on growth with fixed $m$, the structure of the model.

Before the sixth step the sum of degrees is 30:

| Node | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Degree | 4 | 6 | 5 | 4 | 5 | 3 | 3 |
| $P[u]$ | 0.133 | 0.200 | 0.167 | 0.133 | 0.167 | 0.100 | 0.100 |

**Proposed solution:** node 8 joins nodes **2, 5 and 6**, giving 8 nodes and 18 edges. It is *one* possible solution among the $\binom{7}{3} = 35$ sets of three nodes.

---

## Exercise 2: $G_{(12,6,3)}$ with $a = 2$

### a) Iterations

**Generalised BA algorithm** (slide 26)

1. **Step 1:** start with $n_0 = 6$ nodes and **no edges**.
2. **Step 2:** add a new node with $m = 3$ preferential edges.
3. **Step 3:** add $a \cdot m = 6$ edges between unlinked old nodes, with probability proportional to $\delta(u)\delta(w)$.
4. **Step 4:** repeat steps 2 and 3 until there are 12 nodes.

That is 6 iterations of 9 edges each, **54** in total.

> **Convention.** At the start all degrees are zero and the probabilities are 0/0. In those cases the choice is uniform. Degrees are updated after each edge.

![Iterations from t = 0 to t = 6](figures/networks/02_iterations.png)

| $t$ | New node | Joins | Internal edges | Total |
|---|---|---|---|---|
| 1 | 7 | 3, 5, 6 | 3-6, 5-6, 3-5, 1-6, 1-5, 1-3 | 9 |
| 2 | 8 | 1, 5, 6 | 1-7, 4-5, 1-4, 4-6, 3-4, 4-7 | 18 |
| 3 | 9 | 1, 6, 7 | 7-8, 4-8, 3-8, 2-5, 2-8, 2-3 | 27 |
| 4 | 10 | 5, 7, 8 | 8-9, 2-6, 1-2, 3-9, 2-9, 5-9 | 36 |
| 5 | 11 | 1, 5, 7 | 2-10, 2-7, 1-10, 4-9, 2-4, 3-10 | 45 |
| 6 | 12 | 3, 4, 7 | 6-10, 9-10, 4-10, 4-11, 2-11, 9-11 | 54 |

### b) Degree distribution

It is a **power law** with parameter

$$\alpha = 2 + \frac{1}{1+2a} = 2 + \frac{1}{5} = 2.2$$

**Where this value comes from.** At each time $m(1+a)$ edges arrive, so the sum of degrees is about $2m(1+a)t$. A node of degree $k$ can receive edges from the new node and from the internal ones:

$$\frac{dk}{dt} \approx \frac{m(1+2a) k}{2m(1+a) t} = \beta \frac{k}{t}, \qquad \beta = \frac{1+2a}{2(1+a)} = \frac{5}{6}$$

and therefore $\alpha = 1 + 1/\beta = 2.2$ ✔

<table>
  <tr>
    <td width="50%"><img src="figures/bar_charts/03_degrees_12_nodes.png" alt="Degrees in the 12-node network" width="100%"></td>
    <td width="50%"><img src="figures/line_charts/04_degrees_large_network.png" alt="Degrees in networks with 10,000 nodes" width="100%"></td>
  </tr>
</table>

| Node | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Degree | 10 | 10 | 10 | 11 | 10 | 9 | 11 | 9 | 10 | 9 | 6 | 3 |

**Theory and sampled network**

| Quantity | Theory (large network) | 12-node network |
|---|---|---|
| Mean degree | $2m(1+a) = 18$ | 9.00 |
| Maximum degree | $\approx 23.8$ | 11 (largest possible) |
| Clustering | $(\ln 12)^2/12 \approx 0.51$ | 0.921 |
| Density | tends to 0 | 0.818 |

**Comments**

- **No power law is visible.** The network has 54 of the 66 possible edges and almost every node has high degree.
- **The formulas are asymptotic.** A mean degree of 18 is impossible with 12 nodes.
- **The age effect shows:** nodes 11 and 12, the last to arrive, have the lowest degrees.

**Check with $n = 10^4$** (3 networks). The tail is heavy and almost straight on logarithmic scales:

| Minimum degree considered | 3 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|
| Estimated $\alpha$ | 1.92 | 1.96 | 1.98 | 2.01 | 2.07 |

The exponent approaches 2.2 when only the tail is considered but stays **below** it. This may be due to finite size and to forbidding repeated edges; which weighs more was not checked.

### c) Mean path length

The estimate of slide 34 is

$$\overline{d} \approx \frac{\ln(\ln 12)}{\ln 1.2} \approx 4.99$$

but the **measured** value is $\overline{d} = 1.18$, with diameter 2. By hand, there are 54 pairs at distance 1 and 12 at distance 2:

$$\overline{d} = \frac{54 \cdot 1 + 12 \cdot 2}{66} = 1.18 \quad ✔$$

Over 500 networks the mean is also 1.18. **For this network the measured value should be used:** the formula only describes how the distance grows when $n$ is large.

### d) Ultra-small worlds

**Theoretical justification** (slide 35): $\alpha = 2.2 \in ]2, 3[$, so $\overline{d}$ grows like $\ln(\ln n)$. The reason is the **hubs**, through which most short paths pass.

**Numerical check.** The property concerns *growth* with $n$, so we compared with Erdős–Rényi (ER) networks with the same number of nodes and edges:

| $n$ | $\overline{d}$ (BA, $a = 2$) | $\overline{d}$ (ER) | $\ln(\ln n)$ | $\ln n$ | Maximum degree (BA) |
|---|---|---|---|---|---|
| 100 | 2.02 | 1.87 | 1.53 | 4.61 | 51 |
| 1000 | 2.63 | 2.70 | 1.93 | 6.91 | 180 |
| 10,000 | 2.94 | 3.52 | 2.22 | 9.21 | 700 |

![Growth of the mean distance](figures/line_charts/05_mean_distance.png)

- In the ER network, each tenfold increase of $n$ raises the distance by about 0.8, as expected from $\ln n$.
- In generalised BA the rise **slows down**: 0.61 and then 0.31.

With three sizes this is **compatible** with the theoretical result but does not prove it. In the 12-node network the distance is short mostly because it is very dense.

---

## Summary

| Network | $n$ | Edges | Theoretical $\alpha$ | $\overline{d}$ | Conclusion |
|---|---|---|---|---|---|
| Exercise 1, after step 6 | 8 | 18 | 3 | - | BA with $m = 3$ |
| Exercise 2 | 12 | 54 | 2.2 | 1.18 | ultra-small world by the model |

**Comparison of the three models** (slide 41)

| Model | Degree distribution | Clustering | Mean distance |
|---|---|---|---|
| Erdős–Rényi (Homework 1) | binomial or Poisson | $p$ | $\ln n / \ln\langle k\rangle$ |
| Watts–Strogatz (Homework 2) | concentrated at $k$ | high for small $p$ | $\ln n / \ln\langle k\rangle$ |
| Barabási–Albert (Homework 3) | $k^{-\alpha}$ | $(\ln n)^2/n$ | $\ln n / \ln(\ln n)$ |

---

## How to run

```bash
# from the repository root
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python solutions/homework_3/solution.py
```

The program prints the numeric report and saves the figures in `figures/`.
