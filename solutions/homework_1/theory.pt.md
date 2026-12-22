# TPC 1: Grafos e Redes · Teoria

[English](theory.md)

> Relatório: [solution.pt.md](solution.pt.md)
> Os números de slide referem-se aos slides do capítulo 07.

## Formulário usado (slide 07)

Para $G(n,p)$ de ER com $n$ nós e probabilidade de ligação $p$, seja $N=\binom{n}{2}=\frac{n(n-1)}{2}$:

| Grandeza | Fórmula | Slide |
|---|---|---|
| Nº esperado de ligações (tamanho médio) | $\langle m\rangle = N p = \frac{n(n-1)}{2} p$ | 20 |
| Grau médio | $\langle k\rangle = p (n-1)$ | 22 |
| Distribuição dos graus | $\mathbb{P}[\delta(v)=k]=\binom{n-1}{k}p^k(1-p)^{ n-1-k}$ ~ $\text{Poisson}(\langle k\rangle)$ | 22, 34 |
| Comprimento médio de caminhos | $\overline{d}\cong \dfrac{\ln n}{\ln\langle k\rangle}$ | 25 |
| Coef. de aglomeração (clustering) | $cc\big(G_{(n,p)}\big)=p\cong \dfrac{\langle k\rangle}{n}$ | 28 |
| Densidade | $\rho=\dfrac{2m}{n(n-1)}$ | 24 |

**Limiares de fase** (slides 38–42), com probabilidade crítica $p_c = 1/n$:

Para $n=50$: $p_c = 1/n = 0.0200$, $\ln(n)/n \approx 0.0782$, $\ln(n)\approx 3.912$.
