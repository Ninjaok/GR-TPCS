# TPC 3 — Grafos e Redes · Resolução (Python)

**Mestrado em Matemática Aplicada para a Indústria — ISEL**
Exercícios 1 e 2 — Redes livres de escala: Barabási–Albert (BA) e Dorogovtsev–Mendes.

> Enunciado: [tpc_3.md](../../documentos/enunciados/tpc_3.md)
> Código: [`tpc_3_resolucao.py`](tpc_3_resolucao.py) · correr com `python tpc_3_resolucao.py` (ver [Como correr](#como-correr))

Toda a resolução segue o slide da UC **`09-Redes-Livres-de-Escala.pdf`**. As contas foram feitas em Python (NetworkX + NumPy + SciPy) com sementes fixas, por isso **as figuras e os números deste documento são reprodutíveis**. O estilo das figuras segue o [tema comum](../../documentos/temas_graficos.md).

---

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

---

## Exercício 1

### a) Tipo de rede e algoritmo

É uma **rede aleatória de Barabási–Albert** com $n_0 = 3$ e $m = 3$.

| O que se vê na figura | Propriedade do modelo |
|---|---|
| entra um nó de cada vez | **crescimento** |
| cada nó novo traz 3 ligações | $m = 3$ fixo |
| as ligações antigas nunca mudam | sem religação |
| os nós antigos vão acumulando ligações | compatível com a **ligação preferencial** |

**Algoritmo** (slide 19)

1. **Passo 1:** começar com 3 nós ligados em triângulo, figura (a).
2. **Passo 2:** em cada instante $t$, juntar um nó novo $v_t$.
3. **Passo 3:** ligar $v_t$ a 3 nós distintos, escolhidos um a um com probabilidade $P_t[u]$.
4. **Passo 4:** repetir os passos 2 e 3 até a rede ter $n$ nós.

Assim, $n(t) = 3 + t$ e $m(t) = 3 + 3t$: a figura tem 3, 6, 9, 12 e 15 ligações ✔

### b) Implementação e sexto passo

O programa corre o algoritmo com sementes sucessivas até coincidir com a figura (semente 1797) e **continua a mesma execução** até ao sexto passo.

![Reprodução da figura e sexto passo](figuras/redes/01_sequencia_ba.png)

| Passo | Nó novo | Liga a | Probabilidade (preferencial) | Probabilidade (uniforme) |
|---|---|---|---|---|
| (b) | 4 | 1, 2, 3 | 1 | 1 |
| (c) | 5 | 2, 3, 4 | 0.250 | 0.250 |
| (d) | 6 | 2, 3, 5 | 0.105 | 0.100 |
| (e) | 7 | 1, 2, 5 | 0.047 | 0.050 |
| **(f)** | **8** | **2, 5, 6** | 0.035 | 0.029 |

> **O que a figura não permite concluir.** A probabilidade da sequência (b)–(e) é 0.00124 com ligação preferencial e 0.00125 com escolha uniforme. São praticamente iguais: cinco passos não chegam para distinguir as duas regras. A identificação como BA apoia-se no crescimento com $m$ fixo, que é a estrutura do modelo.

Antes do sexto passo, a soma dos graus é 30:

| Nó | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Grau | 4 | 6 | 5 | 4 | 5 | 3 | 3 |
| $P[u]$ | 0.133 | 0.200 | 0.167 | 0.133 | 0.167 | 0.100 | 0.100 |

**Solução proposta:** o nó 8 liga-se aos nós **2, 5 e 6**, ficando a rede com 8 nós e 18 ligações. É *uma* solução possível entre os $\binom{7}{3} = 35$ conjuntos de três nós.

---

## Exercício 2 — $G_{(12,6,3)}$ com $a = 2$

### a) Iterações

**Algoritmo de BA generalizado** (slide 26)

1. **Passo 1:** começar com $n_0 = 6$ nós **sem ligações**.
2. **Passo 2:** juntar um nó novo com $m = 3$ ligações preferenciais.
3. **Passo 3:** acrescentar $a \cdot m = 6$ ligações entre nós antigos não ligados, com probabilidade proporcional a $\delta(u)\delta(w)$.
4. **Passo 4:** repetir os passos 2 e 3 até haver 12 nós.

São 6 iterações com 9 ligações cada, num total de **54**.

> **Convenção.** No início todos os graus são zero e as probabilidades ficam 0/0. Nesses casos a escolha é uniforme. Os graus são atualizados após cada ligação.

![Iterações de t = 0 a t = 6](figuras/redes/02_iteracoes.png)

| $t$ | Nó novo | Liga a | Ligações internas | Total |
|---|---|---|---|---|
| 1 | 7 | 3, 5, 6 | 3-6, 5-6, 3-5, 1-6, 1-5, 1-3 | 9 |
| 2 | 8 | 1, 5, 6 | 1-7, 4-5, 1-4, 4-6, 3-4, 4-7 | 18 |
| 3 | 9 | 1, 6, 7 | 7-8, 4-8, 3-8, 2-5, 2-8, 2-3 | 27 |
| 4 | 10 | 5, 7, 8 | 8-9, 2-6, 1-2, 3-9, 2-9, 5-9 | 36 |
| 5 | 11 | 1, 5, 7 | 2-10, 2-7, 1-10, 4-9, 2-4, 3-10 | 45 |
| 6 | 12 | 3, 4, 7 | 6-10, 9-10, 4-10, 4-11, 2-11, 9-11 | 54 |

### b) Distribuição dos graus

É uma **lei de potência** com parâmetro

$$\alpha = 2 + \frac{1}{1+2a} = 2 + \frac{1}{5} = 2.2$$

**De onde vem este valor.** Em cada instante entram $m(1+a)$ ligações, logo a soma dos graus é cerca de $2m(1+a)t$. Um nó de grau $k$ pode receber ligações do nó novo e das internas:

$$\frac{dk}{dt} \approx \frac{m(1+2a) k}{2m(1+a) t} = \beta \frac{k}{t}, \qquad \beta = \frac{1+2a}{2(1+a)} = \frac{5}{6}$$

e portanto $\alpha = 1 + 1/\beta = 2.2$ ✔

<table>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/03_graus_rede_12.png" alt="Graus na rede de 12 nós" width="100%"></td>
    <td width="50%"><img src="figuras/line_charts/04_graus_rede_grande.png" alt="Graus em redes com 10 000 nós" width="100%"></td>
  </tr>
</table>

| Nó | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grau | 10 | 10 | 10 | 11 | 10 | 9 | 11 | 9 | 10 | 9 | 6 | 3 |

**Teoria e rede obtida**

| Grandeza | Teoria (rede grande) | Rede de 12 nós |
|---|---|---|
| Grau médio | $2m(1+a) = 18$ | 9.00 |
| Grau máximo | $\approx 23.8$ | 11 (máximo possível) |
| Aglomeração | $(\ln 12)^2/12 \approx 0.51$ | 0.921 |
| Densidade | tende para 0 | 0.818 |

**Comentários**

- **A lei de potência não é visível.** A rede tem 54 das 66 ligações possíveis, e quase todos os nós têm grau alto.
- **As fórmulas são assintóticas.** Um grau médio de 18 é impossível com 12 nós.
- **Nota-se o efeito da idade:** os nós 11 e 12, os últimos a entrar, têm os menores graus.

**Verificação com $n = 10^4$** (3 redes). A cauda é pesada e quase reta em escala logarítmica:

| Grau mínimo considerado | 3 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|
| $\alpha$ estimado | 1.92 | 1.96 | 1.98 | 2.01 | 2.07 |

O expoente aproxima-se de 2.2 quando se olha só para a cauda, mas fica **abaixo** dele. Pode dever-se ao tamanho finito e à proibição de ligações repetidas; não se verificou qual pesa mais.

### c) Comprimento médio de um caminho

A estimativa do slide 34 é

$$\overline{d} \approx \frac{\ln(\ln 12)}{\ln 1.2} \approx 4.99$$

mas o valor **medido** é $\overline{d} = 1.18$, com diâmetro 2. Confirma-se à mão, pois há 54 pares à distância 1 e 12 à distância 2:

$$\overline{d} = \frac{54 \cdot 1 + 12 \cdot 2}{66} = 1.18 \quad ✔$$

Em 500 redes, a média é também 1.18. **Para esta rede deve usar-se o valor medido:** a fórmula só descreve como a distância cresce quando $n$ é grande.

### d) Ultra-pequenos mundos

**Justificação teórica** (slide 35): $\alpha = 2.2 \in ]2, 3[$, logo $\overline{d}$ cresce como $\ln(\ln n)$. A razão são os **hubs**, por onde passa a maioria dos caminhos curtos.

**Verificação numérica.** A propriedade fala do *crescimento* com $n$, por isso comparou-se com redes de Erdős–Rényi (ER) com o mesmo número de nós e de ligações:

| $n$ | $\overline{d}$ (BA, $a = 2$) | $\overline{d}$ (ER) | $\ln(\ln n)$ | $\ln n$ | Grau máximo (BA) |
|---|---|---|---|---|---|
| 100 | 2.02 | 1.87 | 1.53 | 4.61 | 51 |
| 1000 | 2.63 | 2.70 | 1.93 | 6.91 | 180 |
| 10 000 | 2.94 | 3.52 | 2.22 | 9.21 | 700 |

![Crescimento da distância média](figuras/line_charts/05_distancia_media.png)

- Na rede de ER, cada vez que $n$ é multiplicado por 10, a distância sobe cerca de 0.8, como se espera de $\ln n$.
- No BA generalizado, a subida **abranda**: 0.61 e depois 0.31.

Com três tamanhos, isto é **compatível** com o resultado teórico, mas não o demonstra. Na rede de 12 nós, a distância é curta sobretudo por ela ser muito densa.

---

## Resumo

| Rede | $n$ | Ligações | $\alpha$ teórico | $\overline{d}$ | Conclusão |
|---|---|---|---|---|---|
| Exercício 1, após o 6.º passo | 8 | 18 | 3 | — | BA com $m = 3$ |
| Exercício 2 | 12 | 54 | 2.2 | 1.18 | ultra-pequeno mundo pelo modelo |

**Comparação dos três modelos** (slide 41)

| Modelo | Distribuição dos graus | Aglomeração | Distância média |
|---|---|---|---|
| Erdős–Rényi (TPC 1) | binomial ou Poisson | $p$ | $\ln n / \ln\langle k\rangle$ |
| Watts–Strogatz (TPC 2) | concentrada em $k$ | alta para $p$ pequeno | $\ln n / \ln\langle k\rangle$ |
| Barabási–Albert (TPC 3) | $k^{-\alpha}$ | $(\ln n)^2/n$ | $\ln n / \ln(\ln n)$ |

---

## Como correr

```bash
# na raiz do repositório
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd resolucoes/tpc_3 && python tpc_3_resolucao.py
```

O programa imprime o relatório numérico na consola e grava as figuras em `figuras/`.
