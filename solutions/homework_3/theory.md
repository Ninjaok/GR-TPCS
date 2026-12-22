# Homework 3: Graphs and Networks · Theory

[Português](theory.pt.md)

> Report: [solution.md](solution.md)
> The slide numbers refer to the course slides of chapter 09.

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

## Where the exponent $\alpha = 2 + \frac{1}{1+2a}$ comes from

At each time $m(1+a)$ edges arrive, so the sum of degrees is about $2m(1+a)t$. A node of degree $k$ can receive edges from the new node and from the internal ones:

$$\frac{dk}{dt} \approx \frac{m(1+2a) k}{2m(1+a) t} = \beta \frac{k}{t}, \qquad \beta = \frac{1+2a}{2(1+a)} = \frac{5}{6}$$

and therefore $\alpha = 1 + 1/\beta = 2.2$ ✔
