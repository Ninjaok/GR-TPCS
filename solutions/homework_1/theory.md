# Homework 1: Graphs and Networks · Theory

[Português](theory.pt.md)

> Report: [solution.md](solution.md)
> The slide numbers refer to the course slides of chapter 07.

## Formulas used (slide 07)

For an ER network $G(n,p)$ with $n$ nodes and link probability $p$, let $N=\binom{n}{2}=\frac{n(n-1)}{2}$:

| Quantity | Formula | Slide |
|---|---|---|
| Expected number of edges | $\langle m\rangle = N p$ | 20 |
| Mean degree | $\langle k\rangle = p (n-1)$ | 22 |
| Degree distribution | $\mathbb{P}[\delta(v)=k]=\binom{n-1}{k}p^k(1-p)^{n-1-k} \approx \text{Poisson}(\langle k\rangle)$ | 22, 34 |
| Mean path length | $\overline{d}\cong \dfrac{\ln n}{\ln\langle k\rangle}$ | 25 |
| Clustering coefficient | $cc\big(G_{(n,p)}\big)=p\cong \dfrac{\langle k\rangle}{n}$ | 28 |
| Density | $\rho=\dfrac{2m}{n(n-1)}$ | 24 |

**Phase thresholds** (slides 38–42), with critical probability $p_c = 1/n$. For $n=50$: $p_c = 0.0200$, $\ln(n)/n \approx 0.0782$, $\ln(n)\approx 3.912$.
