# Homework 2: Graphs and Networks · Theory

[Português](theory.pt.md)

> Report: [solution.md](solution.md)
> The slide numbers refer to the course slides of chapter 08.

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
