# TPC 1 — Grafos e Redes · Resolução (Python)

**Mestrado em Matemática Aplicada para a Indústria — ISEL**
Exercício 1 — Redes aleatórias $G(n,p)$ de Erdős–Rényi (ER), com $n = 50$ nós.

> Enunciado: [tpc_1.md](../../documentos/enunciados/tpc_1.md)
> Código: [`tpc_1_resolucao.py`](tpc_1_resolucao.py) · correr com `python tpc_1_resolucao.py` (ver [Como correr](#como-correr))

Toda a resolução segue o slide da UC **`07-Redes-Aleatorias.pdf`**. O estilo das figuras segue o [tema comum](../../documentos/temas_graficos.md). As contas foram
feitas em Python (NetworkX + NumPy + SciPy) com semente fixa (`SEED = 42`), por isso
**as figuras e os números deste documento são reprodutíveis**.

---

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

---

## 1. Construção das redes (alínea 1)

As redes são construídas pelo algoritmo do **slide 15** (Passo 1–3): começar com $n$
nós isolados e, para cada um dos $\binom{n}{2}$ pares $(u,v)$, gerar $r\sim U(0,1)$ e
adicionar a ligação se $r \le p$ (ver função `gerar_gnp`). Escolheram-se os valores de
$p$ de modo a que $\langle k\rangle = p(n-1)$ caia claramente em cada regime:

| Regime | $p$ | $\langle k\rangle = p(n-1)$ | Porquê este regime |
|---|---|---|---|
| **Subcrítico** | 0.01 | 0.49 | $\langle k\rangle<1$ e $p<p_c=0.02$ |
| **Crítico** | 0.02 | 0.98 ≈ 1 | $\langle k\rangle = 1$ e $p = p_c = 1/n$ |
| **Supercrítico** | 0.05 | 2.45 | $\langle k\rangle>1$ e $p_c<p<\ln(n)/n$ |
| **Conexo** | 0.12 | 5.88 | $\langle k\rangle>\ln(n)$ e $p>\ln(n)/n$ |

<table>
  <tr>
    <td width="50%"><img src="figuras/redes/01_rede_subcritico.png" alt="Rede: subcritico" width="100%"></td>
    <td width="50%"><img src="figuras/redes/02_rede_critico.png" alt="Rede: critico" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figuras/redes/03_rede_supercritico.png" alt="Rede: supercritico" width="100%"></td>
    <td width="50%"><img src="figuras/redes/04_rede_conexo.png" alt="Rede: conexo" width="100%"></td>
  </tr>
</table>

Vê-se a passagem de **nós isolados + pequenas árvores** (subcrítico) → aparecimento do
**aglomerado gigante** (crítico/supercrítico) → **rede totalmente ligada** (conexo).

---

## 2. Análise de cada rede

### 2a) Caracterização do regime topológico

| Regime | $\langle k\rangle$ | $p$ vs limiares | Nº comp. | Maior aglomerado $N_\mathcal{G}$ | Teoria $N_\mathcal{G}$ |
|---|---|---|---|---|---|
| Subcrítico | 0.49 | $p<p_c$ | 37 | **4 / 50** | $\ln n \approx 3.9$ |
| Crítico | 0.98 | $p=p_c$ | 25 | **13 / 50** | $n^{2/3}\approx 13.6$ |
| Supercrítico | 2.45 | $p_c<p<\frac{\ln n}{n}$ | 5 | **45 / 50** | $(p-p_c) n$ † |
| Conexo | 5.88 | $p>\frac{\ln n}{n}$ | 1 | **50 / 50** | $N_\mathcal{G}=n=50$ |

Os valores empíricos **confirmam a teoria dos slides 39–42**:

- **Subcrítico** (slide 39): não há componente gigante — só aglomerados isolados, e o
  maior é uma árvore de ordem $\approx\ln n$. Obtivemos 37 componentes e maior = 4 ($\ln 50\approx 3.9$). ✔
- **Crítico** (slide 40): ponto de transição; o maior aglomerado tem ordem $\approx n^{2/3}$.
  Obtivemos 13 ($50^{2/3}\approx 13.6$). ✔
- **Supercrítico** (slide 41): surge **uma única** componente gigante com ciclos que ainda
  **não absorve todos os nós** (porque $\langle k\rangle<\ln n$). Obtivemos 45/50. ✔
  † A estimativa $(p-p_c)n$ só vale *numa vizinhança* de $\langle k\rangle=1$; em $\langle k\rangle=2.45$ já subestima bastante.
- **Conexo** (slide 42): $\langle k\rangle>\ln n$ ⇒ componente única sem nós isolados, $N_\mathcal{G}=n$.
  A rede obtida é de facto **conexa** (1 componente, 50/50). ✔

A curva da **transição de fases** (fração $N_\mathcal{G}/n$ em função de $\langle k\rangle$,
reproduzindo o slide 38) situa os quatro pontos escolhidos:

![Transição de fases](figuras/line_charts/09_transicao_de_fases.png)

O "salto" da componente gigante dá-se em $\langle k\rangle=1$ (linha amarela) e a
saturação ($N_\mathcal{G}/n\to 1$) a partir de $\langle k\rangle=\ln n$ (linha verde).

### 2b) Distribuição dos graus

A distribuição dos graus segue uma **binomial** $\text{Bin}(n-1, p)$ (slide 22) e é bem
aproximada pela **Poisson**$(\langle k\rangle)$ quando $p$ é pequeno (slides 33–36).

<table>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/05_graus_subcritico.png" alt="Distribuição dos graus: subcritico" width="100%"></td>
    <td width="50%"><img src="figuras/bar_charts/06_graus_critico.png" alt="Distribuição dos graus: critico" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/07_graus_supercritico.png" alt="Distribuição dos graus: supercritico" width="100%"></td>
    <td width="50%"><img src="figuras/bar_charts/08_graus_conexo.png" alt="Distribuição dos graus: conexo" width="100%"></td>
  </tr>
</table>

**Conclusões:**

- O histograma empírico acompanha de perto a binomial teórica em todos os regimes.
- Nos regimes **subcrítico/crítico** ($p$ muito pequeno) a binomial e a Poisson são
  praticamente **indistinguíveis** — é a aproximação binomial→Poisson da matéria.
- No regime **conexo** ($p=0.12$ já não é pequeno) nota-se a binomial e a Poisson a
  **separarem-se** ligeiramente: a condição $np<5$ da aproximação deixa de valer.
- Em todos os casos os graus concentram-se à volta de $\langle k\rangle$, sem nós de grau muito
  elevado. O desvio-padrão é $\sigma_k=\sqrt{(n-1)p(1-p)}$, e a dispersão relativa
  $\sigma_k/\langle k\rangle\approx 1/\sqrt{\langle k\rangle}$ diminui quando o grau médio aumenta.

### 2c) Comprimento médio de caminhos

Numa rede desconexa a distância entre componentes é infinita, por isso o comprimento
médio calcula-se **sobre a componente gigante**. A estimativa teórica
$\overline{d}\cong \ln(n)/\ln\langle k\rangle$ (slide 25) só faz sentido para $\langle k\rangle>1$.

| Regime | $\overline{d}$ empírico (gigante) | $\overline{d}$ teórico $\ln n/\ln\langle k\rangle$ |
|---|---|---|
| Subcrítico | 1.67 | — ($\langle k\rangle<1$) |
| Crítico | 3.56 | — ($\langle k\rangle\le 1$) |
| Supercrítico | 3.34 | 4.37 |
| Conexo | **2.24** | **2.21** |

**Relação entre os valores:** à medida que $\langle k\rangle$ **aumenta** (rede mais densa),
o comprimento médio **diminui** (slides 25–27). No regime conexo o empírico (2.24) e o
teórico (2.21) praticamente **coincidem** — é a propriedade *small-world* $\overline{d}\sim\ln n$:
mesmo com 50 nós bastam ~2 passos entre dois nós quaisquer. No supercrítico a fórmula
sobrestima um pouco (a gigante ainda não cobre toda a rede).

### 2d) Coeficiente de aglomeração (clustering)

Pela demonstração do **slide 28**, $cc\big(G_{(n,p)}\big)=p\cong\langle k\rangle/n$.

| Regime | $cc$ empírico | $cc$ teórico $=p$ | $\langle k\rangle/n$ |
|---|---|---|---|
| Subcrítico | 0.000 | 0.010 | 0.010 |
| Crítico | 0.000 | 0.020 | 0.020 |
| Supercrítico | 0.043 | 0.050 | 0.049 |
| Conexo | 0.150 | 0.120 | 0.118 |

**Interpretação:**

- O $cc$ empírico **é próximo de $p$** e, portanto, **pequeno** — confirma o teorema.
- Nos regimes esparsos (subcrítico/crítico) $cc=0$: os aglomerados são **árvores**, não
  têm triângulos (slides 39–40).
- Para $\langle k\rangle$ fixo, $cc=p\cong\langle k\rangle/n$ **decresce com $n$**; e é
  **independente do grau** do nó. É esta a grande limitação do modelo ER face às redes
  reais, cujo clustering é bem mais elevado do que a densidade (slide 32).

---

## Resumo

| Regime | $p$ | $\langle k\rangle$ | $m$ | comp. | gigante | $\overline{d}$ emp. | $\overline{d}$ teo. | $cc$ emp. | $cc$ teo. |
|---|---|---|---|---|---|---|---|---|---|
| Subcrítico | 0.01 | 0.49 | 13 | 37 | 4 | 1.67 | — | 0.000 | 0.010 |
| Crítico | 0.02 | 0.98 | 25 | 25 | 13 | 3.56 | — | 0.000 | 0.020 |
| Supercrítico | 0.05 | 2.45 | 69 | 5 | 45 | 3.34 | 4.37 | 0.043 | 0.050 |
| Conexo | 0.12 | 5.88 | 166 | 1 | 50 | 2.24 | 2.21 | 0.150 | 0.120 |

À medida que $p$ (e logo $\langle k\rangle$) cresce: o nº de ligações e a densidade
aumentam, as componentes fundem-se numa **gigante** que acaba por absorver toda a rede, o
**comprimento médio diminui** (small-world) e o **clustering sobe** acompanhando $p$.

---

## Quanto dependem os resultados da rede sorteada?

Uma única rede de 50 nós flutua bastante. Em 1000 redes por regime (média ± desvio-padrão):

| Regime | Maior aglomerado | Fração de redes conexas | $\overline{d}$ (gigante) | $cc$ |
|---|---|---|---|---|
| Subcrítico | 4.9 ± 2.0 | 0.000 | 1.83 ± 0.49 | 0.001 ± 0.007 |
| Crítico | 12.5 ± 6.0 | 0.000 | 3.18 ± 0.94 | 0.005 ± 0.013 |
| Supercrítico | 44.5 ± 3.4 | 0.016 | 3.95 ± 0.47 | 0.036 ± 0.026 |
| Conexo | 49.9 ± 0.3 | 0.911 | 2.38 ± 0.09 | 0.116 ± 0.025 |

- As redes analisadas acima são típicas, mas a coincidência no regime crítico (13 contra 13.6)
  tem uma parte de sorte: o desvio-padrão é 6 nós.
- No regime "conexo", cerca de 9% das redes têm ainda algum nó isolado ou separado. O limiar
  $\ln(n)/n$ só garante conexidade no limite de $n$ grande.
- Nos regimes esparsos, $cc$ fica abaixo de $p$ porque os nós de grau 0 ou 1 contam como zero.

---

## Como correr

```bash
# na raiz do repositório
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd resolucoes/tpc_1 && python tpc_1_resolucao.py
```

O programa imprime o relatório numérico na consola e grava as três figuras em `figuras/`.
