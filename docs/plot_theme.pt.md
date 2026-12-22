# Temas dos gráficos

[English](plot_theme.md)

Cores e estilo padronizados para as figuras dos três TPC. O tema está em [`theme.py`](../theme.py) e é usado pelos três scripts. Segue o tema do projeto [MMIA-projeto-1](https://github.com/Ninjaok/MMIA-projeto-1/blob/main/figures/temas_graficos.md), com a mesma paleta.

## Paleta

| Cor | Hex | Constante |
| --- | :---: | --- |
| azul | `#257de0` | `BLUE` |
| laranja avermelhado | `#e4572e` | `ORANGE` |
| verde | `#008a17` | `GREEN` |
| roxo médio | `#9467bd` | `PURPLE` |
| amarelo | `#e09b00` | `YELLOW` |

## Significado das cores

Cada conceito mantém a mesma cor em todas as figuras onde aparece.

| Conceito | Cor |
| --- | :---: |
| Regime subcrítico, ou p = 0 | roxo |
| Regime crítico, ou p = 0.02 | amarelo |
| Regime supercrítico, ou p = 0.2 | azul |
| Regime conexo, ou p = 1 | verde |
| Distância média | azul |
| Coeficiente de aglomeração | laranja |
| Ligação nova, atalho ou nó que entra | laranja |
| Ligação interna (BA generalizado) | azul |
| Ligação já existente | cinzento claro `#cccccc` |
| Barabási–Albert / Erdős–Rényi, lado a lado | azul / cinzento |
| Curva teórica | a tracejado ou cinzento transparente |

## Cores neutras

| Uso | Hex |
| --- | :---: |
| Títulos | `#191919` |
| Eixos, unidades, legendas | `#666666` |
| Grelha (secundária nos eixos logarítmicos) | `#e6e6e6` (`#f2f2f2`) |
| Contornos | `#999999` |
| Linhas neutras (curvas de referência, ligações tracejadas, contornos dos nós) | `#666666` a 50 % (`LINE`) |
| Fundo | `#ffffff` |

## Estilo

- Título centrado, a negrito, 13,8 pt.
- Sem as margens de cima e da direita; grelha atrás dos dados.
- Legenda sem caixa, centrada **por baixo** do gráfico, para não tapar os dados.
- Notas em itálico, com alpha 0,5, por baixo de tudo.
- Um gráfico por ficheiro quando os painéis são independentes. Nos documentos, ficam numa `<table>` de duas colunas. As sequências temporais (passos de construção) ficam numa só figura.
- PNG a 150 dpi, sem margens em excesso (`save`).

## Organização

Cada TPC tem as pastas `figures/` (inglês) e `figures_pt/` (português), com uma subpasta por tipo de gráfico. Os ficheiros chamam-se `NN_description.png`, numerados pela ordem em que aparecem na resolução.

| Subpasta | Conteúdo |
| --- | --- |
| `networks/` | desenhos das redes |
| `line_charts/` | curvas e evolução |
| `bar_charts/` | distribuições dos graus |
