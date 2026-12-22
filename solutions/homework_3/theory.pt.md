# TPC 3: Grafos e Redes · Teoria

[English](theory.md)

> Relatório: [solution.pt.md](solution.pt.md)
> Os números de slide referem-se aos slides do capítulo 09.

## Formulário usado (slide 09)

| Grandeza | Fórmula | Slide |
|---|---|---|
| Ligação preferencial | $P_t[u] = \delta_t(u) / \sum_w \delta_t(w)$ | 19 |
| Lei de potência | $P[\delta(v)=k] = c k^{-\alpha}$ | 5 |
| Grau máximo esperado | $k_{max} \cong k_{min} n^{1/(\alpha-1)}$ | 15 |
| Expoente no BA generalizado | $\alpha = 2 + \frac{1}{1+2a}$ | 26 |
| Aglomeração (estimativa) | $cc \cong (\ln n)^2 / n$ | 29 |
| Distância média, $2 < \alpha < 3$ | $\overline{d} \cong \ln(\ln n) / \ln(\alpha-1)$ | 34 |

| Expoente | Distância média | Designação |
|---|---|---|
| $2 < \alpha < 3$ | $\sim \ln(\ln n)$ | ultra-pequenos mundos |
| $\alpha = 3$ | $\sim \ln n / \ln(\ln n)$ | caso do BA clássico |
| $\alpha > 3$ | $\sim \ln n$ | pequenos mundos |

## De onde vem o expoente $\alpha = 2 + \frac{1}{1+2a}$

Em cada instante entram $m(1+a)$ ligações, logo a soma dos graus é cerca de $2m(1+a)t$. Um nó de grau $k$ pode receber ligações do nó novo e das internas:

$$\frac{dk}{dt} \approx \frac{m(1+2a) k}{2m(1+a) t} = \beta \frac{k}{t}, \qquad \beta = \frac{1+2a}{2(1+a)} = \frac{5}{6}$$

e portanto $\alpha = 1 + 1/\beta = 2.2$ ✔
