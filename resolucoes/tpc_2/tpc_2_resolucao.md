# TPC 2 — Resolução

Redes aleatórias $G_{(n,k,p)}$ de Watts–Strogatz (WS).

> Enunciado: [tpc_2.md](../../documentos/enunciados/tpc_2.md) · Código: [tpc_2_resolucao.py](tpc_2_resolucao.py)
> Base teórica: slides `08-Small-World.pdf` da UC.

## Teoria usada

**Algoritmo (slide 13).** Parte-se de um círculo em que cada nó se liga aos $k/2$ vizinhos de cada lado. Cada aresta $\{u,v\}$ é depois substituída, com probabilidade $p$, por $\{u,w\}$, com $w$ escolhido uniformemente, sem lacetes nem repetições.

| | Distância média | Coeficiente de aglomeração |
|---|---|---|
| $p = 0$ (rede regular) | $\frac{n+2K-1}{4K}$, linear em $n$ | $\frac{3(K-1)}{2(2K-1)}$, não depende de $n$ |
| $p = 1$ (rede aleatória) | $\approx \frac{\ln n}{\ln k}$ | $\approx \frac{k}{n}$ |

**Atenção ao significado de $K$.** Nesta tabela, $K = k/2$ é o número de vizinhos *de cada lado*. Os slides 18 a 20 escrevem estas fórmulas com $k$, mas os exemplos dos mesmos slides só batem certo com $K = k/2$: para $k = 4$ obtém-se $cc = 1/2$ com $K = 2$, e $9/14$ se se usar 4. O cálculo exato em Python confirma esta leitura.

---

## Exercício 1 ($n = 10^4$, $k = 16$)

### 1. Interpretação da figura

A figura mostra, em escala logarítmica, a distância média $d(p)/d(0)$ e a aglomeração $c(p)/c(0)$, ambas divididas pelo valor da rede regular. As duas grandezas respondem de forma muito diferente à aleatoriedade:

- **Rede quase regular ($p$ até cerca de $10^{-5}$).** Ambas valem cerca de 1. A rede tem 80 000 arestas, logo o número esperado de atalhos é $80000 p$, que só chega a 1 em $p = 1.25 \times 10^{-5}$. Sem atalhos, a informação só avança de vizinho em vizinho.
- **Queda da distância ($p$ entre $10^{-5}$ e $10^{-2}$).** Poucos atalhos bastam para encurtar caminhos em toda a rede. O efeito é **global**: um atalho aproxima os seus dois extremos e também todos os vizinhos deles.
- **Aglomeração quase constante até $10^{-2}$.** O efeito de um atalho nos triângulos é **local**: só desfaz os que continham a aresta retirada. Um triângulo sobrevive se nenhuma das suas três arestas for trocada, o que dá $c(p)/c(0) \approx (1-p)^3$.
- **Rede aleatória ($p$ perto de 1).** A distância já estabilizou perto do mínimo e a aglomeração colapsa, porque a estrutura de vizinhança desaparece.

Em termos físicos, a rede passa de uma estrutura ordenada, como um cristal com propagação local, para uma desordenada. Entre as duas existe uma zona em que coexistem **ordem local** (grupos coesos) e **alcance global** (propagação rápida). É o caso de uma rede social: os nossos amigos conhecem-se entre si, mas alguns contactos distantes ligam-nos ao resto do mundo.

### 2. Verifica-se a propriedade de pequenos mundos em $]10^{-3}, 10^{-1}[$?

**Sim.** Simularam-se 8 redes independentes para cada $p$. Os valores de referência são $d(0) = 312.97$ e $cc(0) = 0.7$.

![Distância e aglomeração normalizadas em função de p](figuras/line_charts/01_pequenos_mundos.png)

| $p$ | Atalhos (média) | $d$ | $d(p)/d(0)$ | $cc(p)/cc(0)$ | $(1-p)^3$ |
|---|---|---|---|---|---|
| $10^{-5}$ | 1.5 | 254.66 | 0.814 | 1.000 | 1.000 |
| $10^{-4}$ | 7.5 | 124.47 | 0.398 | 1.000 | 1.000 |
| $10^{-3}$ | 77.4 | 27.73 | **0.089** | **0.997** | 0.997 |
| $10^{-2}$ | 817 | 8.76 | **0.028** | **0.970** | 0.970 |
| $10^{-1}$ | 7955 | 4.83 | **0.015** | **0.734** | 0.729 |
| 0.5 | 39 960 | 3.76 | 0.012 | 0.128 | 0.125 |
| 1 | 80 000 | 3.64 | 0.012 | 0.002 | 0 |

A definição do slide 22 pede um intervalo $]p_1, p_2[$, com $p_2 < p_c$, em que a distância decresce e a aglomeração se mantém relativamente alta. É o que acontece aqui:

- a distância desce de 27.7 para 4.8 passos e fica já próxima do valor da rede aleatória (3.64);
- a aglomeração conserva entre 73% e 99.7% do valor da rede regular;
- $p_2 = 0.1$ é menor do que $p_c$ (alínea seguinte).

### 3. Estimativa de $p_c$

$p_c$ é o ponto em que as duas curvas normalizadas se cruzam (slide 22). Interpolando em cada uma das 8 simulações:

$$p_c \approx 0.79 \quad (0.787 \pm 0.002)$$

**Confirmação analítica.** Perto do cruzamento, $d(p)/d(0) \approx 0.0117$. Resolvendo $(1-p)^3 = 0.0117$ vem $p \approx 0.77$, um pouco abaixo porque a aproximação despreza os triângulos criados ao acaso.

**Comparação com a figura do enunciado.** Na figura, o cruzamento lê-se em $p \approx 0.5$, e não em 0.79. A aglomeração cai lá mais depressa: vale cerca de 0.55 em $p = 0.1$, o que se aproxima de $(1-p)^6 = 0.53$ e não de $(1-p)^3 = 0.73$. Uma explicação compatível é que, nessa simulação, cada aresta tenha tido **duas** oportunidades de troca, uma por extremo. A probabilidade efetiva seria então $1-(1-p)^2$ e o nosso cruzamento passaria para $1 - \sqrt{1 - 0.787} \approx 0.54$. É uma hipótese: o enunciado não descreve como a figura foi gerada.

Em resumo, $p_c \approx 0.79$ com o algoritmo dos slides e $p_c \approx 0.5$ por leitura da figura.

### 4. Dificuldades na obtenção dos valores numéricos

1. **Custo computacional.** A distância média exata exige uma procura a partir de cada um dos $10^4$ nós, para cada $p$ e cada rede. Aqui estimou-se a partir de 64 nós de partida por rede.
2. **Flutuações para $p$ pequeno.** Em $p = 10^{-6}$ esperam-se 0.08 atalhos, logo cerca de 92% das redes são iguais à regular. Nas restantes, a posição do atalho altera muito a distância. Em $p = 10^{-5}$ o desvio-padrão de $d(p)/d(0)$ é ainda 0.15, pelo que uma única rede não chega.
3. **Escolha dos valores de $p$.** São precisas sete ordens de grandeza, em escala logarítmica, mas o cruzamento ocorre numa zona estreita perto de 1, que exige pontos adicionais.
4. **Valores muito pequenos no cruzamento.** As curvas cruzam-se perto de 0.01, onde a aglomeração varia muito depressa. Pequenos erros relativos e pormenores do algoritmo deslocam $p_c$.
5. **Falta de uma fórmula exata.** Para $0 < p < 1$ não há expressão fechada simples para a distância, e $p_c$ depende de $n$ e $k$.
6. **Condições do modelo.** A hipótese $n \gg k \gg \ln n$ só é satisfeita de forma fraca, porque $k = 16$ e $\ln n = 9.2$. Se a rede ficasse desconexa, haveria distâncias infinitas.

---

## Exercício 2 ($n = 40$, $k = 6$)

<table>
  <tr>
    <td width="50%"><img src="figuras/redes/02_rede_p0.png" alt="Rede de WS: p0" width="100%"></td>
    <td width="50%"><img src="figuras/redes/03_rede_p002.png" alt="Rede de WS: p002" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figuras/redes/04_rede_p02.png" alt="Rede de WS: p02" width="100%"></td>
    <td width="50%"><img src="figuras/redes/05_rede_p1.png" alt="Rede de WS: p1" width="100%"></td>
  </tr>
</table>

**Redes representadas**

| $p$ | Trocas | $d$ | Diâmetro | $cc$ | Grau mín–máx |
|---|---|---|---|---|---|
| 0 | 0 | 3.769 | 7 | 0.600 | 6–6 |
| 0.02 | 1 | 3.578 | 7 | 0.586 | 5–7 |
| 0.2 | 22 | 2.467 | 5 | 0.385 | 4–8 |
| 1 | 120 | 2.146 | 4 | 0.089 | 4–9 |

Todas têm 120 arestas e são conexas. **Médias de 500 redes** (± desvio-padrão):

| $p$ | Trocas | $d$ | $cc$ |
|---|---|---|---|
| 0 | 0 | 3.769 | 0.600 |
| 0.02 | 2.5 | 3.287 ± 0.251 | 0.569 ± 0.020 |
| 0.2 | 24.1 | 2.412 ± 0.069 | 0.353 ± 0.043 |
| 1 | 120 | 2.183 ± 0.017 | 0.134 ± 0.023 |

<table>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/06_graus_p0.png" alt="Graus na rede de WS: p0" width="100%"></td>
    <td width="50%"><img src="figuras/bar_charts/07_graus_p002.png" alt="Graus na rede de WS: p002" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/08_graus_p02.png" alt="Graus na rede de WS: p02" width="100%"></td>
    <td width="50%"><img src="figuras/bar_charts/09_graus_p1.png" alt="Graus na rede de WS: p1" width="100%"></td>
  </tr>
</table>

**Caracterização**

- **$p = 0$: rede regular.** Todos os nós têm grau 6. A aglomeração é a máxima do modelo, $cc = 0.6$ (fórmula com $K = 3$), e a distância também: 3.77, contra 3.75 da fórmula aproximada. Não é um pequeno mundo.
- **$p = 0.02$: quase regular.** Esperam-se apenas 2.4 trocas. A aglomeração média desce 5% e a distância média 13%. A rede desenhada só teve uma troca, por isso a sua distância desceu menos do que a média.
- **$p = 0.2$: pequeno mundo.** A distância (2.41) fica perto da rede aleatória (2.18), enquanto a aglomeração (0.35) é ainda 2.6 vezes superior. É o melhor compromisso dos quatro casos.
- **$p = 1$: rede aleatória.** A distância está próxima de $\ln n / \ln k = 2.06$ e a aglomeração média (0.134) é da ordem de $k/n = 0.15$. Ao contrário de uma rede de ER, nenhum nó pode ter grau inferior a $k/2 = 3$, porque cada nó conserva um extremo das suas 3 arestas iniciais.

**Limitação.** Com $n = 40$ as condições $n \gg k \gg \ln n$ não se cumprem ($\ln n = 3.7$). A distância só pode descer de 3.77 para 2.18, pelo que o efeito de pequeno mundo é muito menos marcado do que no Exercício 1.
