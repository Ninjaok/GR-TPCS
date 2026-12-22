# TPC 3 — Resolução

Redes livres de escala: Barabási–Albert (BA) e Dorogovtsev–Mendes.

> Enunciado: [tpc_3.md](../../documentos/enunciados/tpc_3.md) · Código: [tpc_3_resolucao.py](tpc_3_resolucao.py)
> Base teórica: slides `09-Redes-Livres-de-Escala.pdf` da UC.

## Exercício 1

### a) Tipo de rede e algoritmo

É uma **rede aleatória de Barabási–Albert** com $n_0 = 3$ e $m = 3$. A figura mostra as marcas do modelo:

- **crescimento:** em cada instante entra exatamente um nó novo;
- **número fixo de ligações:** cada nó novo traz $m = 3$ arestas para nós já existentes, e as arestas antigas nunca mudam;
- **ligação preferencial:** as escolhas são compatíveis com a preferência por nós de grau elevado.

A figura, por si só, não *prova* a ligação preferencial, porque cinco passos não chegam para a distinguir de uma escolha uniforme. A identificação apoia-se na estrutura de crescimento, que é a do modelo de BA (slide 19).

**Algoritmo**

1. Começar com $n_0 = 3$ nós ligados em triângulo (passo (a)).
2. Em cada instante $t$, adicionar um nó $v_t$.
3. Ligar $v_t$ a $m = 3$ nós distintos já existentes, escolhidos um a um com probabilidade proporcional ao grau:

$$P_t[u] = \frac{\delta_t(u)}{\sum_w \delta_t(w)}$$

4. Repetir até a rede ter $n$ nós.

Após cada passo, a rede tem mais um nó e mais três arestas: 3, 6, 9, 12 e 15 arestas de (a) a (e).

### b) Implementação e sexto passo

Numeraram-se os nós por ordem de chegada. O programa corre o algoritmo de BA com sementes sucessivas até a execução coincidir com a figura, o que acontece com a semente 1797. Em seguida, a **mesma execução** prossegue até ao sexto passo.

![Reprodução da figura e sexto passo](figuras/redes/01_sequencia_ba.png)

| Passo | Nó novo | Liga a | Probabilidade desta escolha |
|---|---|---|---|
| (b) | 4 | 1, 2, 3 | 1 |
| (c) | 5 | 2, 3, 4 | 0.250 |
| (d) | 6 | 2, 3, 5 | 0.105 |
| (e) | 7 | 1, 2, 5 | 0.047 |
| **(f)** | **8** | **2, 5, 6** | 0.035 |

Antes do sexto passo, a soma dos graus é 30 e as probabilidades da primeira escolha são:

| Nó | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Grau | 4 | 6 | 5 | 4 | 5 | 3 | 3 |
| $P[u]$ | 0.133 | 0.200 | 0.167 | 0.133 | 0.167 | 0.100 | 0.100 |

O nó 8 liga-se aos nós 2, 5 e 6, e a rede fica com 8 nós e 18 arestas. É **uma** solução possível: qualquer dos $\binom{7}{3} = 35$ conjuntos de três nós pode ocorrer, com probabilidades diferentes. O nó 2, o mais provável, passa a ter grau 7 e está ligado a todos os outros.

---

## Exercício 2 — $G_{(12,6,3)}$ com $a = 2$

### a) Iterações

**Algoritmo de BA generalizado (slide 26).** Parte-se de $n_0 = 6$ nós sem arestas. Em cada instante:

1. entra um nó novo com $m = 3$ ligações preferenciais;
2. juntam-se $a \cdot m = 6$ arestas entre nós antigos não adjacentes, com probabilidade proporcional a $\delta(u)\delta(w)$.

São necessárias $12 - 6 = 6$ iterações, com 9 arestas cada, num total de 54.

**Convenção adotada.** No início todos os graus são zero e as probabilidades do algoritmo não estão definidas (0/0). Nesses casos, a escolha é uniforme entre as opções disponíveis. Os graus são atualizados após cada aresta.

![Iterações de t = 0 a t = 6](figuras/redes/02_iteracoes.png)

| $t$ | Nó novo | Liga a | Arestas internas |
|---|---|---|---|
| 1 | 7 | 3, 5, 6 | 3-6, 5-6, 3-5, 1-6, 1-5, 1-3 |
| 2 | 8 | 1, 5, 6 | 1-7, 4-5, 1-4, 4-6, 3-4, 4-7 |
| 3 | 9 | 1, 6, 7 | 7-8, 4-8, 3-8, 2-5, 2-8, 2-3 |
| 4 | 10 | 5, 7, 8 | 8-9, 2-6, 1-2, 3-9, 2-9, 5-9 |
| 5 | 11 | 1, 5, 7 | 2-10, 2-7, 1-10, 4-9, 2-4, 3-10 |
| 6 | 12 | 3, 4, 7 | 6-10, 9-10, 4-10, 4-11, 2-11, 9-11 |

Segundo o slide 34, uma rede com $2 < \alpha < 3$ é uma rede de Dorogovtsev–Mendes. A alínea seguinte mostra que é o caso.

### b) Distribuição dos graus

A distribuição teórica é uma **lei de potência**, $P[\delta(v) = k] \approx c k^{-\alpha}$, com parâmetro

$$\alpha = 2 + \frac{1}{1 + 2a} = 2 + \frac{1}{5} = 2.2$$

**Justificação.** Em cada instante entram $m(1+a)$ arestas, logo a soma dos graus é cerca de $2m(1+a)t$. Um nó de grau $k$ recebe ligações do nó novo ($m$ sorteios) e das arestas internas ($2am$ extremos):

$$\frac{dk}{dt} \approx \frac{m(1+2a)k}{2m(1+a)t} = \beta \frac{k}{t}, \qquad \beta = \frac{1+2a}{2(1+a)} = \frac{5}{6}$$

Daqui resulta $\alpha = 1 + 1/\beta = 2.2$.

<table>
  <tr>
    <td width="50%"><img src="figuras/bar_charts/03_graus_rede_12.png" alt="Graus na rede de 12 nós" width="100%"></td>
    <td width="50%"><img src="figuras/line_charts/04_graus_rede_grande.png" alt="Graus em redes com 10 000 nós" width="100%"></td>
  </tr>
</table>

**Resultados na rede de 12 nós**

| Nó | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grau | 10 | 10 | 10 | 11 | 10 | 9 | 11 | 9 | 10 | 9 | 6 | 3 |

- **A lei de potência não é visível.** A maioria dos nós tem grau alto, ao contrário do previsto. A rede tem 54 das 66 arestas possíveis (densidade 0.82) e o grau não pode passar de 11.
- **O resultado teórico é assintótico.** A estimativa $k_{max} \approx k_{min} n^{1/(\alpha-1)}$ daria 23.8, impossível com 12 nós.
- **Efeito da idade.** Os dois últimos nós têm os menores graus (6 e 3), porque tiveram menos tempo para acumular ligações.

**Verificação com redes grandes.** O mesmo algoritmo com $n = 10^4$ (3 redes) já dá uma cauda pesada, aproximadamente reta em escala logarítmica. O expoente estimado por máxima verosimilhança depende do grau mínimo considerado: 1.92 (graus a partir de 3), 1.98 (a partir de 10) e 2.07 (a partir de 40). Fica **próximo, mas abaixo, de 2.2**. A diferença pode dever-se ao tamanho finito e à proibição de arestas repetidas, que limita os maiores hubs e que a dedução acima ignora. Não se verificou qual dos efeitos domina.

### c) Comprimento médio de um caminho

Para $2 < \alpha < 3$, o slide 34 dá a estimativa

$$\overline{d} \approx \frac{\ln(\ln n)}{\ln(\alpha - 1)} = \frac{\ln(\ln 12)}{\ln 1.2} \approx 4.99$$

O valor **medido** na rede é $\overline{d} = 1.18$, com diâmetro 2. Confirma-se à mão: com diâmetro 2, os 54 pares adjacentes estão à distância 1 e os outros 12 à distância 2, logo

$$\overline{d} = \frac{54 \cdot 1 + 12 \cdot 2}{66} = 1.18$$

Em 500 redes geradas da mesma forma, a média é também 1.18.

**A estimativa teórica não serve como valor numérico neste caso.** A fórmula descreve a ordem de crescimento de $\overline{d}$ quando $n$ é grande e não tem em conta a densidade. Para esta rede deve usar-se 1.18.

### d) Ultra-pequenos mundos

**Justificação teórica.** Pelo slide 35, uma rede livre de escala com $2 < \alpha < 3$ satisfaz a propriedade de ultra-pequenos mundos. Aqui $\alpha = 2.2$, logo a distância média cresce como $\ln(\ln n)$, mais devagar do que o $\ln n$ dos pequenos mundos. A razão é a existência de hubs, por onde passa a maioria dos caminhos curtos.

**Verificação numérica.** A propriedade refere-se ao *crescimento* com $n$, pelo que não se pode observar numa única rede de 12 nós. Comparou-se o mesmo algoritmo com redes de Erdős–Rényi (ER) com o mesmo número de nós e arestas:

| $n$ | $\overline{d}$ (BA, $a = 2$) | $\overline{d}$ (ER) | $\ln(\ln n)$ | Grau máximo |
|---|---|---|---|---|
| 100 | 2.02 | 1.87 | 1.53 | 51 |
| 1000 | 2.63 | 2.70 | 1.93 | 180 |
| 10 000 | 2.94 | 3.52 | 2.22 | 700 |

![Crescimento da distância média](figuras/line_charts/05_distancia_media.png)

Quando $n$ é multiplicado por 10, a distância na rede de ER aumenta sempre cerca de 0.8, como se espera de $\ln n$. Na rede de BA generalizada, o aumento abranda de 0.61 para 0.31, o que é **compatível** com um crescimento inferior ao logarítmico. Com três tamanhos, isto apoia o resultado teórico, mas não o demonstra.

**Conclusão.** A rede satisfaz o critério de ultra-pequenos mundos porque o modelo que a gera tem $\alpha = 2.2 \in ]2, 3[$. Na rede concreta de 12 nós, a distância é curta (1.18) sobretudo por ela ser muito densa.
