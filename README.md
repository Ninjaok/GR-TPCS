# GR - Grafos e Redes

<p align="center">
  <img src="documentos/logo/logo_isel.png" alt="Logótipo do ISEL" width="100%">
</p>

---

**Instituição:** [Instituto Politécnico de Lisboa](https://www.ipl.pt/)  
**Faculdade:** [ISEL - Instituto Superior de Engenharia de Lisboa](https://www.isel.pt/)  
**Repositório:** [GR-TPCS](https://github.com/Ninjaok/GR-TPCS)  
**Curso:** [Mestrado em Matemática Aplicada para a Indústria](https://www.isel.pt/curso/mestrado/mestrado-em-matematica-aplicada-para-industria)  
**Unidade Curricular:** [GR - Grafos e Redes](https://www.isel.pt/mmai/grafos-e-redes)  
**Professores:** J. Leonel Rocha e Sónia Carvalho  

## Índice

1. [Autor](#autor)
2. [Palavras-Chave](#palavras-chave)
3. [Descrição](#descrição)
4. [Como Executar o Projeto](#como-executar-o-projeto)
   - [Windows](#windows)
   - [Linux / macOS](#linux--macos)
5. [Objetivo](#objetivo)
   - [Programa da unidade curricular](#programa-da-unidade-curricular)
   - [Estrutura do repositório](#estrutura-do-repositório)
6. [Enunciados e resoluções](#enunciados-e-resoluções)
7. [TPC 1: redes de Erdős–Rényi](#tpc-1-redes-de-erdősrényi)
8. [TPC 2: redes de Watts–Strogatz](#tpc-2-redes-de-wattsstrogatz)
9. [TPC 3: redes livres de escala](#tpc-3-redes-livres-de-escala)
10. [Conclusão](#conclusão)
11. [Referências](#referências)
12. [Licença](#licença)

## Autor

- [Luan Ribeiro](https://github.com/Ninjaok) - 54993

## Palavras-Chave

Palavras-chave: Random Graphs; Erdős–Rényi; Watts–Strogatz; Small World; Barabási–Albert; Scale-Free Networks; Preferential Attachment; Degree Distribution; Clustering Coefficient; Average Path Length.

## Descrição

Este repositório reúne os enunciados e as resoluções dos três trabalhos para casa (TPC) de Grafos e Redes. Cada resolução tem um documento com a teoria, os resultados e a sua interpretação, e um script em Python que gera todas as figuras e todos os números apresentados.

## Como Executar o Projeto

Cada TPC tem um script independente. As sementes são fixas, por isso os resultados são reprodutíveis com as mesmas versões das bibliotecas.

**Requisitos:** Python 3.9 ou superior, com `networkx`, `numpy`, `scipy` e `matplotlib` (ver [`requirements.txt`](requirements.txt)).

<p align="center">
  <img hspace="12" alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img hspace="12" alt="NetworkX" src="https://img.shields.io/badge/NetworkX-2C5AA0?style=flat-square">
  <img hspace="12" alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white">
  <img hspace="12" alt="SciPy" src="https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white">
  <img hspace="12" alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-11557C?style=flat-square">
</p>

### Windows

```powershell
git clone https://github.com/Ninjaok/GR-TPCS.git
cd GR-TPCS

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python resolucoes/tpc_1/tpc_1_resolucao.py
python resolucoes/tpc_2/tpc_2_resolucao.py
python resolucoes/tpc_3/tpc_3_resolucao.py
```

### Linux / macOS

```bash
git clone https://github.com/Ninjaok/GR-TPCS.git
cd GR-TPCS

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python resolucoes/tpc_1/tpc_1_resolucao.py
python resolucoes/tpc_2/tpc_2_resolucao.py
python resolucoes/tpc_3/tpc_3_resolucao.py
```

## Objetivo

Construir e comparar os três modelos clássicos de redes aleatórias, medindo em cada um a distribuição dos graus, a distância média e o coeficiente de aglomeração. Em cada caso, os valores simulados são confrontados com as fórmulas teóricas, indicando também onde estas deixam de ser válidas.

### Programa da unidade curricular

| Tema | Conteúdos | Neste repositório |
| --- | --- | :---: |
| Teoria de grafos | terminologia, representação, conexidade, isomorfismos, árvores, métrica e teoria espectral | |
| Análise de redes | distribuição dos graus, assortatividade, aglomeração e medidas de centralidade | TPC 1 a 3 |
| Redes aleatórias | Erdős–Rényi, Watts–Strogatz e Barabási–Albert | TPC 1 a 3 |
| Redes sociais | centralidade e prestígio, equilíbrio estrutural, subgrupos coesos e redes de afiliação | |

**Avaliação:** exame final (40%, nota mínima 9,5), TPC individual (20%) e trabalho de grupo com relatório e discussão oral (40%).

### Estrutura do repositório

```text
GR-TPCS/
├── documentos/
│   ├── enunciados/          enunciados em Markdown e PDF
│   └── temas_graficos.md    cores e estilo das figuras
├── resolucoes/
│   └── tpc_N/               documento, script e figuras
├── testes/                  verificação dos algoritmos
├── tema.py                  tema comum dos gráficos
└── requirements.txt
```

Os testes correm na raiz com `python -m unittest discover testes`. O estilo das figuras está descrito em [`documentos/temas_graficos.md`](documentos/temas_graficos.md).

## Enunciados e resoluções

| TPC | Modelo | Enunciado | Resolução | Código |
| :---: | --- | --- | --- | --- |
| 1 | Erdős–Rényi, $G_{(n,p)}$ | [Markdown](documentos/enunciados/tpc_1.md) · [PDF](documentos/enunciados/tpc_1.pdf) | [Resolução](resolucoes/tpc_1/tpc_1_resolucao.md) | [Python](resolucoes/tpc_1/tpc_1_resolucao.py) |
| 2 | Watts–Strogatz, $G_{(n,k,p)}$ | [Markdown](documentos/enunciados/tpc_2.md) · [PDF](documentos/enunciados/tpc_2.pdf) | [Resolução](resolucoes/tpc_2/tpc_2_resolucao.md) | [Python](resolucoes/tpc_2/tpc_2_resolucao.py) |
| 3 | Barabási–Albert, $G_{(n,n_0,m)}$ | [Markdown](documentos/enunciados/tpc_3.md) · [PDF](documentos/enunciados/tpc_3.pdf) | [Resolução](resolucoes/tpc_3/tpc_3_resolucao.md) | [Python](resolucoes/tpc_3/tpc_3_resolucao.py) |

## TPC 1: redes de Erdős–Rényi

Constroem-se redes com $n = 50$ nós nos quatro regimes topológicos. À medida que $p$ cresce, os aglomerados isolados fundem-se numa componente gigante que acaba por incluir todos os nós.

<p align="center">
  <img src="resolucoes/tpc_1/figuras/line_charts/09_transicao_de_fases.png" alt="Fração de nós no maior aglomerado em função do grau médio, com os quatro regimes assinalados" width="75%">
</p>

| Regime | $p$ | Grau médio teórico | Maior aglomerado | Distância média | Aglomeração |
| --- | :---: | :---: | :---: | :---: | :---: |
| Subcrítico | 0.01 | 0.49 | 4/50 | 1.67 | 0.000 |
| Crítico | 0.02 | 0.98 | 13/50 | 3.56 | 0.000 |
| Supercrítico | 0.05 | 2.45 | 45/50 | 3.34 | 0.043 |
| Conexo | 0.12 | 5.88 | 50/50 | 2.24 | 0.150 |

A distância média é medida no maior aglomerado. Os valores são de uma rede por regime; as médias de 1000 redes estão na [resolução](resolucoes/tpc_1/tpc_1_resolucao.md).

## TPC 2: redes de Watts–Strogatz

Com $n = 10^4$ e $k = 16$, a propriedade de pequenos mundos verifica-se em $]10^{-3}, 10^{-1}[$: a distância média desce de 27.7 para 4.8 passos, enquanto a aglomeração conserva pelo menos 73% do valor da rede regular.

<p align="center">
  <img src="resolucoes/tpc_2/figuras/line_charts/01_pequenos_mundos.png" alt="Distância média e aglomeração normalizadas em função de p, com o intervalo de pequenos mundos e o ponto de cruzamento" width="75%">
</p>

- **Ponto de cruzamento:** $p_c \approx 0.79$ com o algoritmo dos slides. Na figura do enunciado lê-se cerca de 0.5; a resolução discute uma explicação possível.
- **Redes pequenas ($n = 40$, $k = 6$):** o melhor compromisso entre distância curta e aglomeração elevada ocorre em $p = 0.2$.

## TPC 3: redes livres de escala

A sequência do enunciado corresponde ao modelo de Barabási–Albert com $m = 3$. O programa reproduz os cinco passos e propõe o sexto.

<p align="center">
  <img src="resolucoes/tpc_3/figuras/redes/01_sequencia_ba.png" alt="Cinco passos da construção da rede de Barabási–Albert e uma solução para o sexto passo" width="100%">
</p>

Na rede $G_{(12,6,3)}$, gerada pelo algoritmo generalizado com $a = 2$:

- **Expoente teórico:** $\alpha = 2.2$, no intervalo $]2, 3[$ dos ultra-pequenos mundos.
- **Distância média:** 1.18, muito abaixo dos 4.99 da fórmula assintótica, porque a rede é pequena e tem 82% das arestas possíveis.
- **Distribuição dos graus:** a lei de potência não é visível com 12 nós. Em redes com 10 000 nós surge uma cauda pesada, com expoente estimado entre 1.92 e 2.07.

## Conclusão

Os três modelos explicam propriedades diferentes das redes reais. O de Erdős–Rényi mostra como surge a conectividade e tem distâncias curtas, mas pouca aglomeração. O de Watts–Strogatz junta distâncias curtas e aglomeração elevada, porque bastam poucos atalhos para aproximar toda a rede. O de Barabási–Albert acrescenta o crescimento e a ligação preferencial, de onde resultam os hubs.

As fórmulas teóricas são, em geral, resultados para redes grandes. Funcionam bem no TPC 2, com 10 000 nós, mas falham de forma clara na rede de 12 nós do TPC 3. Por isso, cada resolução apresenta o valor medido ao lado do teórico.

## Referências

1. **Barabási, A.-L. e Albert, R.** (1999). Emergence of scaling in random networks. *Science*, 286(5439), 509-512.
2. **Rocha, J. L. e Carvalho, S.** *Grafos e Redes*: slides das aulas. ISEL, Departamento de Matemática. Capítulos 7 (redes aleatórias), 8 (pequenos mundos) e 9 (redes livres de escala).
3. **Watts, D. J. e Strogatz, S. H.** (1998). Collective dynamics of small-world networks. *Nature*, 393, 440-442.

## Licença

O código, os textos e as figuras das resoluções estão sob a [licença MIT](LICENSE).

A licença MIT não abrange os materiais de terceiros incluídos no repositório: o **logótipo do ISEL** e os **enunciados dos TPC**, com as respetivas transcrições e figuras (`documentos/`), pertencem aos respetivos titulares.
