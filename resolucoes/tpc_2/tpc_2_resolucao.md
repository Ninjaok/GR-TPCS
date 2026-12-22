# TPC 2 — Grafos e Redes · Resolução (Python)

**Mestrado em Matemática Aplicada para a Indústria — ISEL**
Exercícios 1 e 2 — Redes aleatórias $G_{(n,k,p)}$ de Watts–Strogatz (WS).

> Enunciado: [tpc_2.md](../../documentos/enunciados/tpc_2.md)
> Código: [`tpc_2_resolucao.py`](tpc_2_resolucao.py) · correr com `python tpc_2_resolucao.py` (ver [Como correr](#como-correr))

Toda a resolução segue o slide da UC **`08-Small-World.pdf`**. As contas foram feitas em Python (NetworkX + NumPy + SciPy) com semente fixa (`SEED = 42`), por isso **as figuras e os números deste documento são reprodutíveis**. O estilo das figuras segue o [tema comum](../../documentos/temas_graficos.md).

---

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
3. **Passo 3:** parar quando todas as ligações tiverem sido consideradas uma vez (função `gerar_ws`).

---

## Exercício 1 — $n = 10^4$, $k = 16$

### 1.1 Interpretação da figura

A figura do enunciado mostra, em escala logarítmica, a distância média $\overline{d}(p)/\overline{d}(0)$ e a aglomeração $cc(p)/cc(0)$, divididas pelo valor da rede regular. Podem distinguir-se quatro zonas:

| Zona | O que acontece à distância | O que acontece à aglomeração | Significado físico |
|---|---|---|---|
| $p < 10^{-5}$ | não muda | não muda | ainda não há atalhos: a informação passa de vizinho em vizinho |
| $10^{-5} < p < 10^{-2}$ | cai muito | quase não muda | **poucos atalhos encurtam toda a rede** |
| $10^{-2} < p < 0.5$ | continua a descer, devagar | começa a cair | as vizinhanças começam a desfazer-se |
| $p > 0.5$ | estável, no mínimo | colapsa | rede praticamente aleatória |

**Porque é que as duas curvas reagem de forma tão diferente?**

- Um atalho tem um efeito **global** na distância: aproxima os dois extremos e também os vizinhos de ambos.
- O efeito na aglomeração é apenas **local**: só se perdem os triângulos que usavam a ligação retirada.
- Um triângulo sobrevive se nenhuma das suas três ligações for trocada, donde $cc(p)/cc(0) \approx (1-p)^3$.

Numa rede social, é a situação em que os nossos amigos se conhecem entre si, mas alguns contactos distantes nos ligam ao resto do mundo.

### 1.2 Há pequenos mundos em $]10^{-3}, 10^{-1}[$?

**Sim.** Primeiro, confirmaram-se os extremos:

| Caso | Grandeza | Teoria | Simulação | |
|---|---|---|---|---|
| $p = 0$ | $\overline{d}$ | 312.97 | 312.97 | ✔ |
| $p = 0$ | $cc$ | 0.7000 | 0.7000 | ✔ |
| $p = 1$ | $\overline{d}$ | 3.32 | 3.64 | ✔ (mesma ordem) |
| $p = 1$ | $cc$ | 0.0016 | 0.0015 | ✔ |

Depois, simularam-se **8 redes independentes** para cada um de 31 valores de $p$:

![Distância e aglomeração normalizadas em função de p](figuras/line_charts/01_pequenos_mundos.png)

| $p$ | Atalhos (média) | $\overline{d}$ | $\overline{d}(p)/\overline{d}(0)$ | $cc(p)/cc(0)$ | $(1-p)^3$ |
|---|---|---|---|---|---|
| $10^{-5}$ | 1.5 | 254.66 | 0.814 | 1.000 | 1.000 |
| $10^{-4}$ | 7.5 | 124.47 | 0.398 | 1.000 | 1.000 |
| $10^{-3}$ | 77.4 | 27.73 | **0.089** | **0.997** | 0.997 |
| $10^{-2}$ | 817 | 8.76 | **0.028** | **0.970** | 0.970 |
| $10^{-1}$ | 7955 | 4.83 | **0.015** | **0.734** | 0.729 |
| 0.5 | 39 960 | 3.76 | 0.012 | 0.128 | 0.125 |
| 1 | 80 000 | 3.64 | 0.012 | 0.002 | 0 |

**Justificação** (definição do slide 22): existe um intervalo $]p_1, p_2[$, com $p_2 < p_c$, em que

- a distância **decresce**: de 27.7 para 4.8 passos, já perto dos 3.64 da rede aleatória ✔
- a aglomeração mantém-se **alta**: entre 73% e 99.7% do valor da rede regular ✔
- $p_2 = 0.1 < p_c$ ✔

### 1.3 Estimativa de $p_c$

Interpolando o cruzamento das duas curvas em cada uma das 8 simulações:

$$p_c \approx 0.79 \quad (0.787 \pm 0.002)$$

**Confirmação analítica.** No cruzamento, $\overline{d}(p)/\overline{d}(0) \approx 0.0117$. Resolvendo $(1-p)^3 = 0.0117$ vem $p \approx 0.77$, muito próximo ✔

**Comparação com a figura do enunciado.** Lá, o cruzamento lê-se em $p \approx 0.5$. A aglomeração cai mais depressa: vale cerca de 0.55 em $p = 0.1$, perto de $(1-p)^6 = 0.53$ e não de $(1-p)^3 = 0.73$. Uma explicação compatível é que, nessa simulação, cada ligação tenha tido **duas** oportunidades de troca, uma por extremo. O nosso cruzamento passaria então para $1 - \sqrt{1 - 0.787} \approx 0.54$. É uma hipótese, porque o enunciado não diz como a figura foi gerada.

### 1.4 Dificuldades na obtenção dos valores

| Dificuldade | Porquê | Como se tratou |
|---|---|---|
| Custo computacional | a distância exata pede uma procura a partir de cada um dos $10^4$ nós | estimou-se a partir de 64 nós por rede |
| Flutuações com $p$ pequeno | em $p = 10^{-6}$ esperam-se só 0.08 atalhos | 8 redes por valor de $p$, com banda mínimo–máximo |
| Muitas ordens de grandeza | $p$ vai de $10^{-7}$ a 1 | escala logarítmica e pontos extra perto de 1 |
| Cruzamento sensível | ocorre perto de 0.01, onde $cc$ varia muito depressa | interpolação logarítmica |
| Sem fórmula para $0 < p < 1$ | não há expressão fechada simples para $\overline{d}$ | simulação numérica |
| Condição $n \gg k \gg \ln n$ | aqui $k = 16$ e $\ln n = 9.2$, só satisfeita de forma fraca | tem-se em conta na interpretação |

---

## Exercício 2 — $n = 40$, $k = 6$

### 2.1 Construção das redes

Todas têm $m = nk/2 = 120$ ligações. Escolheu-se uma rede por valor de $p$, com os atalhos a laranja:

<table>
  <tr>
    <td width="50%"><img src="figuras/redes/02_rede_p0.png" alt="Rede com p = 0" width="100%"></td>
    <td width="50%"><img src="figuras/redes/03_rede_p002.png" alt="Rede com p = 0.02" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figuras/redes/04_rede_p02.png" alt="Rede com p = 0.2" width="100%"></td>
    <td width="50%"><img src="figuras/redes/05_rede_p1.png" alt="Rede com p = 1" width="100%"></td>
  </tr>
</table>

| $p$ | Trocas esperadas $120p$ | Trocas obtidas | $\overline{d}$ | Diâmetro | $cc$ | Grau mín–máx |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 3.769 | 7 | 0.600 | 6–6 |
| 0.02 | 2.4 | 1 | 3.578 | 7 | 0.586 | 5–7 |
| 0.2 | 24 | 22 | 2.467 | 5 | 0.385 | 4–8 |
| 1 | 120 | 120 | 2.146 | 4 | 0.089 | 4–9 |

**Médias de 500 redes** (± desvio-padrão), todas conexas:

| $p$ | $\overline{d}$ | $cc$ |
|---|---|---|
| 0 | 3.769 ± 0.000 | 0.600 ± 0.000 |
| 0.02 | 3.287 ± 0.251 | 0.569 ± 0.020 |
| 0.2 | 2.412 ± 0.069 | 0.353 ± 0.043 |
| 1 | 2.183 ± 0.017 | 0.134 ± 0.023 |

### 2.2 Distribuição dos graus

<table>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/06_graus_p0.png" alt="Graus com p = 0" width="100%"></td>
    <td width="50%"><img src="figuras/bar_charts/07_graus_p002.png" alt="Graus com p = 0.02" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/08_graus_p02.png" alt="Graus com p = 0.2" width="100%"></td>
    <td width="50%"><img src="figuras/bar_charts/09_graus_p1.png" alt="Graus com p = 1" width="100%"></td>
  </tr>
</table>

Vê-se a passagem de um **único grau** ($p = 0$) para uma distribuição cada vez mais espalhada à volta de 6. O grau médio é sempre $k = 6$, porque nenhuma ligação é criada nem destruída.

> **Nota sobre o slide 29.** A fórmula aí apresentada dá $P[\delta(v) = j] = 0$ para $j < k$. Isso corresponde a uma variante em que os atalhos são *acrescentados*. No algoritmo do slide 13 as ligações são *substituídas*, e por isso há nós com grau 4 ou 5. O grau nunca desce abaixo de $K = 3$.

### 2.3 Caracterização de cada rede

- **$p = 0$ — rede regular.** Todos os nós têm grau 6. $cc = 0.6$ é o previsto pela fórmula ($K = 3$) ✔ e $\overline{d} = 3.77$ fica junto dos 3.75 teóricos ✔. **Não é um pequeno mundo.**
- **$p = 0.02$ — quase regular.** Em média, a aglomeração desce 5% e a distância 13%. Já se nota o efeito de um só atalho.
- **$p = 0.2$ — pequeno mundo.** $\overline{d} = 2.41$ fica perto da rede aleatória (2.18) e $cc = 0.35$ é ainda 2.6 vezes maior. **É o melhor compromisso dos quatro.**
- **$p = 1$ — rede aleatória.** $\overline{d}$ aproxima-se de $\ln n / \ln k = 2.06$ ✔ e $cc = 0.134$ é da ordem de $k/n = 0.15$ ✔.

**Limitação.** Com $n = 40$ não se cumpre $n \gg k \gg \ln n$. A distância só pode descer de 3.77 para 2.18, pelo que o efeito é muito menos marcado do que no Exercício 1.

---

## Resumo

| Rede | Aglomeração | Distância média | Pequeno mundo? |
|---|---|---|---|
| Regular ($p = 0$) | alta | alta | não |
| Intermédia | alta | baixa | **sim** |
| Aleatória ($p = 1$) | baixa | baixa | não |

- Bastam **poucos atalhos** para reduzir a distância; destruir a aglomeração exige trocar muitas ligações.
- No Exercício 1, a propriedade verifica-se em $]10^{-3}, 10^{-1}[$ e $p_c \approx 0.79$.
- **Limitação do modelo** (slide 33): os graus são pouco variados e não surgem hubs, que são o tema do TPC 3.

---

## Como correr

```bash
# na raiz do repositório
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd resolucoes/tpc_2 && python tpc_2_resolucao.py
```

O programa imprime o relatório numérico na consola e grava as figuras em `figuras/`.
