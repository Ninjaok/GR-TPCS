"""Tema comum dos gráficos. Descrição completa em documentos/temas_graficos.md."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import networkx as nx

TEXTO, APOIO, GRELHA, GRELHA_2, CONTORNO = (
    "#191919", "#666666", "#e6e6e6", "#f2f2f2", "#999999")
AZUL, LARANJA, VERDE, ROXO, AMARELO = (
    "#257de0", "#e4572e", "#008a17", "#9467bd", "#e09b00")
LIGACAO = "#cccccc"                       # arestas já existentes
LINHA = (0.4, 0.4, 0.4, 0.5)              # cinzento transparente, em vez de preto

CORES_REGIMES = {"Subcrítico": ROXO, "Crítico": AMARELO,
                 "Supercrítico": AZUL, "Conexo": VERDE}
CORES_P = {0.0: ROXO, 0.02: AMARELO, 0.2: AZUL, 1.0: VERDE}
CORES_MODELOS = {"ER": APOIO, "BA": AZUL}

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white",
    "text.color": TEXTO, "axes.labelcolor": APOIO, "axes.edgecolor": APOIO,
    "xtick.color": APOIO, "ytick.color": APOIO, "font.size": 10,
    "axes.titlesize": 13.8, "axes.titleweight": "bold", "axes.titlepad": 12,
})


def aplicar_tema(eixo, titulo=None, rotulo_x=None, rotulo_y=None,
                 grelha="both", colunas_legenda=None):
    """Título centrado, eixos cinzentos, grelha atrás e legenda por baixo."""
    if titulo:
        eixo.set_title(titulo, color=TEXTO)
    if rotulo_x:
        eixo.set_xlabel(rotulo_x)
    if rotulo_y:
        eixo.set_ylabel(rotulo_y)
    for lado in ("top", "right"):
        eixo.spines[lado].set_visible(False)
    eixo.set_axisbelow(True)
    eixo.grid(axis=grelha, which="major", color=GRELHA)
    if "log" in (eixo.get_xscale(), eixo.get_yscale()):
        eixo.grid(axis=grelha, which="minor", color=GRELHA_2)
    nomes = eixo.get_legend_handles_labels()[1]
    if nomes:
        eixo.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), frameon=False,
                    ncol=colunas_legenda or min(len(nomes), 3), labelcolor=APOIO)


def nota(eixo, texto):
    """Nota em itálico, discreta, por baixo da legenda."""
    eixo.text(0.5, -0.31, texto, transform=eixo.transAxes, ha="center", va="top",
              style="italic", alpha=0.5, fontsize=9)


def figura_rede(titulo, subtitulo=None, tamanho=(5.5, 5.8)):
    """Figura sem eixos para desenhar uma rede."""
    figura, eixo = plt.subplots(figsize=tamanho)
    figura.suptitle(titulo, fontsize=13.8, fontweight="bold")
    if subtitulo:
        eixo.set_title(subtitulo, fontsize=10, fontweight="normal", color=APOIO)
    eixo.axis("off")
    return figura, eixo


def arestas(G, pos, eixo, lista=None, cor=LIGACAO, largura=1.0, estilo="solid"):
    nx.draw_networkx_edges(G, pos, ax=eixo, edgelist=lista, edge_color=cor,
                           width=largura, style=estilo)


def guardar(figura, pasta: Path, nome: str) -> str:
    """Grava em PNG (150 dpi) em pasta/nome e fecha a figura."""
    caminho = Path(pasta) / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    figura.savefig(caminho, dpi=150, bbox_inches="tight")
    plt.close(figura)
    return nome
