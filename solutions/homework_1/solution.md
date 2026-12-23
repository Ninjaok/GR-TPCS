# Homework 1: Graphs and Networks · Solution (Python)

[Português](solution.pt.md)

**MSc in Applied Mathematics for Industry, ISEL**
Exercise 1: Erdős–Rényi (ER) random networks $G(n,p)$, with $n = 50$ nodes.

> Assignment: [homework_1.md](../../docs/assignments/homework_1.md)
> Theory and formulas: [theory.md](theory.md)
> Code: [`solution.py`](solution.py) · run with `python solution.py` (see [How to run](#how-to-run))
> PDF version: [solution.pdf](solution.pdf)

The whole solution follows the course slides **`07-Redes-Aleatorias.pdf`** (in Portuguese). Computations were done in Python (NetworkX + NumPy + SciPy) with a fixed seed (`SEED = 42`), so **the figures and numbers here are reproducible**. Figures follow the [shared theme](../../docs/figures/plot_theme.md).

---

## 1. Building the networks

The networks are built with the algorithm of **slide 15**: start with $n$ isolated nodes and, for each of the $\binom{n}{2}$ pairs $(u,v)$, draw $r\sim U(0,1)$ and add the edge if $r \le p$ (function `generate_gnp`). The values of $p$ were chosen so that $\langle k\rangle$ falls clearly inside each regime:

| Regime | $p$ | $\langle k\rangle = p(n-1)$ | Why this regime |
|---|---|---|---|
| **Subcritical** | 0.01 | 0.49 | $\langle k\rangle<1$ and $p<p_c=0.02$ |
| **Critical** | 0.02 | 0.98 ≈ 1 | $\langle k\rangle = 1$ and $p = p_c = 1/n$ |
| **Supercritical** | 0.05 | 2.45 | $\langle k\rangle>1$ and $p_c<p<\ln(n)/n$ |
| **Connected** | 0.12 | 5.88 | $\langle k\rangle>\ln(n)$ and $p>\ln(n)/n$ |

<table>
  <tr>
    <td width="50%"><img src="../../docs/figures/en/homework_1/networks/01_network_subcritical.png" alt="Network: subcritical" width="100%"></td>
    <td width="50%"><img src="../../docs/figures/en/homework_1/networks/02_network_critical.png" alt="Network: critical" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="../../docs/figures/en/homework_1/networks/03_network_supercritical.png" alt="Network: supercritical" width="100%"></td>
    <td width="50%"><img src="../../docs/figures/en/homework_1/networks/04_network_connected.png" alt="Network: connected" width="100%"></td>
  </tr>
</table>

We see the passage from **isolated nodes and small trees** (subcritical) to the appearance of a **giant cluster** (critical and supercritical) and then a **fully connected network**.

---

## 2. Analysis of each network

### 2a) Topological regime

| Regime | $\langle k\rangle$ | $p$ vs thresholds | Components | Largest $N_\mathcal{G}$ | Theory $N_\mathcal{G}$ |
|---|---|---|---|---|---|
| Subcritical | 0.49 | $p<p_c$ | 37 | **4 / 50** | $\ln n \approx 3.9$ |
| Critical | 0.98 | $p=p_c$ | 25 | **13 / 50** | $n^{2/3}\approx 13.6$ |
| Supercritical | 2.45 | $p_c<p<\frac{\ln n}{n}$ | 5 | **45 / 50** | $(p-p_c) n$ † |
| Connected | 5.88 | $p>\frac{\ln n}{n}$ | 1 | **50 / 50** | $n=50$ |

The observed values **agree with slides 39–42**:

- **Subcritical** (slide 39): no giant component, only isolated clusters, the largest of order $\ln n$. We got 37 components and a largest one of 4. ✔
- **Critical** (slide 40): transition point; the largest cluster has order $n^{2/3}$. We got 13 ($50^{2/3}\approx 13.6$). ✔
- **Supercritical** (slide 41): a **single** giant component with cycles appears but **does not absorb every node** ($\langle k\rangle<\ln n$). We got 45/50. ✔
  † The estimate $(p-p_c)n$ only holds *near* $\langle k\rangle=1$; at $\langle k\rangle=2.45$ it underestimates a lot.
- **Connected** (slide 42): $\langle k\rangle>\ln n$ gives a single component, $N_\mathcal{G}=n$. The network is indeed connected. ✔

The **phase transition** curve (fraction $N_\mathcal{G}/n$ versus $\langle k\rangle$, as on slide 38) places the four chosen points:

![Phase transition](../../docs/figures/en/homework_1/line_charts/09_phase_transition.png)

The jump of the giant component happens at $\langle k\rangle=1$ (yellow line) and saturation ($N_\mathcal{G}/n\to 1$) from $\langle k\rangle=\ln n$ (green line).

### 2b) Degree distribution

Degrees follow a **binomial** $\text{Bin}(n-1,p)$ (slide 22), well approximated by **Poisson**$(\langle k\rangle)$ when $p$ is small (slides 33–36).

<table>
  <tr>
    <td width="50%"><img src="../../docs/figures/en/homework_1/bar_charts/05_degrees_subcritical.png" alt="Degree distribution: subcritical" width="100%"></td>
    <td width="50%"><img src="../../docs/figures/en/homework_1/bar_charts/06_degrees_critical.png" alt="Degree distribution: critical" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="../../docs/figures/en/homework_1/bar_charts/07_degrees_supercritical.png" alt="Degree distribution: supercritical" width="100%"></td>
    <td width="50%"><img src="../../docs/figures/en/homework_1/bar_charts/08_degrees_connected.png" alt="Degree distribution: connected" width="100%"></td>
  </tr>
</table>

**Conclusions**

- The empirical histogram follows the theoretical binomial in all regimes.
- In the **subcritical and critical** regimes (very small $p$) binomial and Poisson are practically **indistinguishable**.
- In the **connected** regime ($p=0.12$ is no longer small) they **separate** slightly: the condition $np<5$ of the approximation no longer holds.
- In every case degrees concentrate around $\langle k\rangle$, with no very high degree nodes. The standard deviation is $\sigma_k=\sqrt{(n-1)p(1-p)}$, and the relative spread $\sigma_k/\langle k\rangle\approx 1/\sqrt{\langle k\rangle}$ decreases as the mean degree grows.

### 2c) Mean path length

In a disconnected network the distance between components is infinite, so the mean length is computed **on the giant component**. The estimate $\overline{d}\cong \ln n/\ln\langle k\rangle$ (slide 25) only makes sense for $\langle k\rangle>1$.

| Regime | Empirical $\overline{d}$ (giant) | Theoretical $\ln n/\ln\langle k\rangle$ |
|---|---|---|
| Subcritical | 1.67 | not defined ($\langle k\rangle<1$) |
| Critical | 3.56 | not defined ($\langle k\rangle\le 1$) |
| Supercritical | 3.34 | 4.37 |
| Connected | **2.24** | **2.21** |

**Relation between the values:** as $\langle k\rangle$ **grows** (denser network), the mean length **falls** (slides 25–27). In the connected regime the empirical (2.24) and theoretical (2.21) values practically **coincide**: this is the *small-world* property $\overline{d}\sim\ln n$, about 2 steps between any two of the 50 nodes. In the supercritical regime the formula overestimates because the giant does not yet cover the network.

### 2d) Clustering coefficient

By the proof on **slide 28**, $cc\big(G_{(n,p)}\big)=p\cong\langle k\rangle/n$.

| Regime | Empirical $cc$ | Theoretical $cc=p$ | $\langle k\rangle/n$ |
|---|---|---|---|
| Subcritical | 0.000 | 0.010 | 0.010 |
| Critical | 0.000 | 0.020 | 0.020 |
| Supercritical | 0.043 | 0.050 | 0.049 |
| Connected | 0.150 | 0.120 | 0.118 |

**Interpretation**

- The empirical $cc$ is **close to $p$** and therefore **small**, confirming the theorem.
- In the sparse regimes $cc=0$: the clusters are **trees**, with no triangles (slides 39–40).
- For fixed $\langle k\rangle$, $cc\cong\langle k\rangle/n$ **decreases with $n$** and is **independent of the node degree**. This is the main limitation of the ER model against real networks, whose clustering is much higher than their density (slide 32).

---

## Summary

| Regime | $p$ | $\langle k\rangle$ | $m$ | Comp. | Giant | $\overline{d}$ emp. | $\overline{d}$ th. | $cc$ emp. | $cc$ th. |
|---|---|---|---|---|---|---|---|---|---|
| Subcritical | 0.01 | 0.49 | 13 | 37 | 4 | 1.67 | - | 0.000 | 0.010 |
| Critical | 0.02 | 0.98 | 25 | 25 | 13 | 3.56 | - | 0.000 | 0.020 |
| Supercritical | 0.05 | 2.45 | 69 | 5 | 45 | 3.34 | 4.37 | 0.043 | 0.050 |
| Connected | 0.12 | 5.88 | 166 | 1 | 50 | 2.24 | 2.21 | 0.150 | 0.120 |

As $p$ grows, edges and density increase, components merge into a **giant** that absorbs the whole network, the **mean length falls** and **clustering rises** with $p$.

---

## How much do the results depend on the sample?

A single 50-node network varies a lot. Over 1000 networks per regime (mean ± standard deviation):

| Regime | Largest component | Fraction connected | $\overline{d}$ (giant) | $cc$ |
|---|---|---|---|---|
| Subcritical | 4.9 ± 2.0 | 0.000 | 1.83 ± 0.49 | 0.001 ± 0.007 |
| Critical | 12.5 ± 6.0 | 0.000 | 3.18 ± 0.94 | 0.005 ± 0.013 |
| Supercritical | 44.5 ± 3.4 | 0.016 | 3.95 ± 0.47 | 0.036 ± 0.026 |
| Connected | 49.9 ± 0.3 | 0.911 | 2.38 ± 0.09 | 0.116 ± 0.025 |

- The networks analysed above are typical, but the match in the critical regime (13 vs 13.6) is partly luck: the standard deviation is 6 nodes.
- In the "connected" regime about 9% of networks still have some separated node. The threshold $\ln(n)/n$ only guarantees connectivity as $n$ becomes large.
- In the sparse regimes $cc$ is below $p$ because nodes of degree 0 or 1 count as zero.

---

## How to run

```bash
# from the repository root
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python solutions/homework_1/solution.py
```

The program prints the numeric report and saves the figures in `docs/figures/en/homework_1/`.

---

## References

1. **Erdős, P. and Rényi, A.** (1959). On random graphs I. *Publicationes Mathematicae Debrecen*, 6, 290-297.
2. **Hagberg, A. A., Schult, D. A. and Swart, P. J.** (2008). Exploring network structure, dynamics, and function using NetworkX. *Proceedings of the 7th Python in Science Conference (SciPy 2008)*, 11-15.
3. **Rocha, J. L. and Carvalho, S.** *Grafos e Redes*: lecture slides, chapter 07 (random networks, in Portuguese). ISEL, Department of Mathematics.
