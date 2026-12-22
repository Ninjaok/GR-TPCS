# TPC 2: Grafos e Redes · Teoria

[English](theory.md)

> Relatório: [solution.pt.md](solution.pt.md)
> Os números de slide referem-se aos slides do capítulo 08.

## Formulário usado (slide 08)

Seja $K = k/2$ o número de vizinhos de cada lado do círculo.

| Grandeza | Fórmula | Slide |
|---|---|---|
| Nº de ligações (não muda com $p$) | $m = \frac{nk}{2}$ | 13 |
| Nº esperado de ligações substituídas | $\frac{nk}{2} p$ | 13 |
| Distância média, rede regular | $\overline{d}(0) = \frac{n+2K-1}{4K}$ | 19 |
| Aglomeração, rede regular | $cc(0) = \frac{3(K-1)}{2(2K-1)}$ | 18 |
| Distância média, rede aleatória | $\overline{d}(1) \cong \frac{\ln n}{\ln k}$ | 20 |
| Aglomeração, rede aleatória | $cc(1) \cong \frac{k}{n}$ | 20 |
| Ponto de cruzamento | $p_c$ : $\overline{d}(p)/\overline{d}(0) = cc(p)/cc(0)$ | 22 |

> **Nota sobre a notação.** Os slides 18 a 20 escrevem estas fórmulas com $k$, mas os exemplos dos mesmos slides só batem certo com $K = k/2$: para $k = 4$ obtém-se $cc = 1/2$ com $K = 2$. O cálculo exato em Python confirma esta leitura.

**Algoritmo (slide 13)**

1. **Passo 1:** colocar os $n$ nós num círculo e ligar cada um aos $K$ vizinhos de cada lado.
2. **Passo 2:** para cada ligação $\{u,v\}$, gerar $r \sim U(0,1)$; se $r < p$, trocá-la por $\{u,w\}$, com $w$ escolhido ao acaso, sem lacetes nem ligações repetidas.
3. **Passo 3:** parar quando todas as ligações tiverem sido consideradas uma vez (função `generate_ws`).
