#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GRAFOS E REDES — TPC 2: redes aleatórias G(n,k,p) de Watts–Strogatz (WS)
=======================================================================
Exercício 1: n = 10^4, k = 16. Curvas normalizadas da distância média e do
             coeficiente de aglomeração, pequenos mundos e estimativa de p_c.
Exercício 2: n = 40, k = 6, com p = 0, 0.02, 0.2 e 1.

Base teórica: slides "08-Small-World.pdf" (algoritmo no slide 13, valores
para p = 0 e p = 1 nos slides 18–20, propriedade e p_c nos slides 21–22).

Execução:  python tpc_2_resolucao.py
Grava as figuras em figuras/ e imprime os resultados na consola.
"""

from __future__ import annotations

import math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

SEED = 42
FIG_DIR = Path(__file__).resolve().parent / "figuras"

# Exercício 1
N1, K1 = 10_000, 16
REALIZACOES = 8      # redes independentes por valor de p
FONTES = 64          # nós de partida usados para estimar a distância média
PS = np.unique(np.concatenate([
    np.logspace(-7, -1, 19),                   # 3 pontos por década
    [0.2, 0.3, 0.4, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 1.0],
]))

# Exercício 2
N2, K2 = 40, 6
PS2 = [0.0, 0.02, 0.2, 1.0]


# --------------------------------------------------------------------------- #
# Modelo de Watts–Strogatz (slide 13)
# --------------------------------------------------------------------------- #
def gerar_ws(n: int, k: int, p: float, rng: np.random.Generator):
    """Devolve (vizinhos, nº de arestas substituídas).

    1. Rede regular: cada nó liga-se a k/2 vizinhos de cada lado do círculo.
    2. Cada aresta {u,v} é substituída, com probabilidade p, por {u,w}, com w
       uniforme em V, sem lacetes nem arestas repetidas.
    3. Cada aresta é considerada uma única vez.
    """
    viz = [set() for _ in range(n)]
    for u in range(n):
        for j in range(1, k // 2 + 1):
            v = (u + j) % n
            viz[u].add(v)
            viz[v].add(u)

    trocas = 0
    for j in range(1, k // 2 + 1):
        for u in np.flatnonzero(rng.random(n) < p).tolist():
            v = (u + j) % n
            if len(viz[u]) >= n - 1:
                continue                       # u já está ligado a todos
            w = int(rng.integers(n))
            while w == u or w in viz[u]:
                w = int(rng.integers(n))
            viz[u].remove(v)
            viz[v].remove(u)
            viz[u].add(w)
            viz[w].add(u)
            trocas += 1
    return viz, trocas


def matriz(viz) -> csr_matrix:
    """Matriz de adjacência esparsa."""
    n = len(viz)
    graus = np.array([len(s) for s in viz])
    colunas = np.fromiter((w for s in viz for w in s), dtype=np.int32)
    return csr_matrix(
        (np.ones(len(colunas)), colunas, np.r_[0, np.cumsum(graus)]), shape=(n, n))


def aglomeracao(A: csr_matrix) -> float:
    """cc(G): média de (ligações entre vizinhos de v) / C(grau(v), 2)."""
    graus = np.asarray(A.sum(axis=1)).ravel()
    dois_triangulos = np.asarray((A @ A).multiply(A).sum(axis=1)).ravel()
    pares = graus * (graus - 1)
    return float(np.divide(dois_triangulos, pares,
                           out=np.zeros_like(pares), where=pares > 0).mean())


def distancia_media(A: csr_matrix, fontes) -> float:
    """Distância média das fontes a todos os outros nós alcançáveis."""
    D = dijkstra(A, directed=True, indices=fontes, unweighted=True)
    finitas = np.isfinite(D)
    return float(D[finitas].sum() / (finitas.sum() - len(fontes)))


# --------------------------------------------------------------------------- #
# Valores teóricos (slides 18–20)
# --------------------------------------------------------------------------- #
# As fórmulas gerais dos slides 18 e 19 usam o nº de vizinhos de CADA LADO.
# Com K = k/2 coincidem com os exemplos dos próprios slides: k = 4 -> cc = 1/2.
def cc_regular(k: int) -> float:
    K = k // 2
    return 3 * (K - 1) / (2 * (2 * K - 1))


def d_regular(n: int, k: int) -> float:
    K = k // 2
    return (n + 2 * K - 1) / (4 * K)


def d_regular_exata(n: int, k: int) -> float:
    """No círculo, o nó a j posições está à distância teto(j / (k/2))."""
    return sum(math.ceil(min(j, n - j) / (k // 2)) for j in range(1, n)) / (n - 1)


# --------------------------------------------------------------------------- #
# Exercício 1
# --------------------------------------------------------------------------- #
def simular(args) -> tuple[int, int, float, float, int]:
    i, r = args
    rng = np.random.default_rng([SEED, i, r])
    viz, trocas = gerar_ws(N1, K1, PS[i], rng)
    A = matriz(viz)
    fontes = rng.choice(N1, FONTES, replace=False)
    return i, r, distancia_media(A, fontes), aglomeracao(A), trocas


def cruzamento(ps, d, c) -> float:
    """Ponto p_c em que as curvas normalizadas se cruzam (interpolação)."""
    dif = np.log(c) - np.log(d)
    i = np.flatnonzero((dif[:-1] > 0) & (dif[1:] <= 0))[0]
    return float(ps[i] + (ps[i + 1] - ps[i]) * dif[i] / (dif[i] - dif[i + 1]))


def exercicio_1() -> None:
    print("=" * 78)
    print(f"EXERCÍCIO 1 — G(n,k,p) de WS com n = {N1}, k = {K1}")
    print("=" * 78)
    d0, c0 = d_regular_exata(N1, K1), cc_regular(K1)
    print(f"p = 0:  d = {d0:.2f} (fórmula: {d_regular(N1, K1):.2f})   cc = {c0:.4f}")
    print(f"p = 1:  d ≈ ln(n)/ln(k) = {math.log(N1) / math.log(K1):.2f}"
          f"   cc ≈ k/n = {K1 / N1:.4f}")
    print(f"1 atalho esperado (n·k·p/2 = 1) em p = {2 / (N1 * K1):.2e}")

    D = np.empty((len(PS), REALIZACOES))
    C, T = np.empty_like(D), np.empty_like(D)
    tarefas = [(i, r) for i in range(len(PS)) for r in range(REALIZACOES)]
    with ProcessPoolExecutor() as ex:
        for i, r, d, c, t in ex.map(simular, tarefas, chunksize=2):
            D[i, r], C[i, r], T[i, r] = d, c, t
    Dn, Cn = D / d0, C / c0

    print(f"\nMédias de {REALIZACOES} redes por p (± desvio-padrão entre redes)")
    print(f"{'p':>10}{'atalhos':>10}{'d':>9}{'d/d(0)':>17}{'cc/cc(0)':>18}{'(1-p)^3':>10}")
    for i, p in enumerate(PS):
        print(f"{p:>10.2e}{T[i].mean():>10.1f}{D[i].mean():>9.2f}"
              f"{Dn[i].mean():>9.4f} ± {Dn[i].std(ddof=1):.4f}"
              f"{Cn[i].mean():>10.4f} ± {Cn[i].std(ddof=1):.4f}{(1 - p) ** 3:>9.4f}")

    # alínea 3: só interessa a zona em que as curvas se cruzam
    zona = PS >= 0.1
    pcs = [cruzamento(PS[zona], Dn[zona, r], Cn[zona, r]) for r in range(REALIZACOES)]
    pc = float(np.mean(pcs))
    print(f"\np_c = {pc:.3f} ± {np.std(pcs, ddof=1):.3f} (algoritmo do slide 13)")
    # Se cada aresta tivesse duas oportunidades de troca, a probabilidade
    # efetiva seria 1-(1-p)^2 e o cruzamento passaria para:
    print(f"p_c com duas oportunidades de troca por aresta = {1 - math.sqrt(1 - pc):.3f}")

    fig, ax = plt.subplots(figsize=(10, 6.2))
    ax.axvspan(1e-3, 1e-1, color="#fab005", alpha=0.15, label="]10⁻³, 10⁻¹[")
    ax.errorbar(PS, Dn.mean(1), yerr=Dn.std(1, ddof=1), fmt="o-", ms=5, lw=1.3,
                capsize=2, color="#1c7ed6", label="distância  d(p)/d(0)")
    ax.errorbar(PS, Cn.mean(1), yerr=Cn.std(1, ddof=1), fmt="s-", ms=5, lw=1.3,
                capsize=2, color="#e8590c", label="aglomeração  cc(p)/cc(0)")
    ax.axvline(pc, color="#2f9e44", ls="--", label=f"p_c ≈ {pc:.2f}")
    ax.axvline(2 / (N1 * K1), color="#868e96", ls=":", label="1 atalho esperado")
    ax.set(xscale="log", yscale="log", xlabel="p", ylabel="valor normalizado",
           title=f"Pequenos mundos em G(n,k,p) de WS  (n = {N1}, k = {K1})")
    ax.grid(alpha=0.25)
    ax.legend(loc="lower left")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "pequenos_mundos.png", dpi=140)
    plt.close(fig)


# --------------------------------------------------------------------------- #
# Exercício 2
# --------------------------------------------------------------------------- #
def para_networkx(viz) -> nx.Graph:
    G = nx.Graph()
    G.add_nodes_from(range(len(viz)))
    G.add_edges_from((u, v) for u, s in enumerate(viz) for v in s if u < v)
    return G


def exercicio_2(repeticoes: int = 500) -> None:
    print("\n" + "=" * 78)
    print(f"EXERCÍCIO 2 — G(n,k,p) de WS com n = {N2}, k = {K2}")
    print("=" * 78)
    print(f"p = 0:  d = {d_regular_exata(N2, K2):.3f} (fórmula: {d_regular(N2, K2):.3f})"
          f"   cc = {cc_regular(K2):.3f}")
    print(f"ln(n)/ln(k) = {math.log(N2) / math.log(K2):.2f}   ln(n) = {math.log(N2):.2f}")

    fig, axs = plt.subplots(2, 2, figsize=(11, 11))
    fig2, axs2 = plt.subplots(1, 4, figsize=(15, 3.8), sharey=True)
    print("\nRedes representadas na figura")
    print(f"{'p':>6}{'trocas':>8}{'m':>6}{'conexa':>8}{'d':>8}{'diâm.':>7}"
          f"{'cc':>8}{'grau mín–máx':>14}")
    for i, (p, ax, ax2) in enumerate(zip(PS2, axs.ravel(), axs2)):
        viz, trocas = gerar_ws(N2, K2, p, np.random.default_rng([SEED, i]))
        G = para_networkx(viz)
        conexa = nx.is_connected(G)
        d = nx.average_shortest_path_length(G) if conexa else math.nan
        diam = nx.diameter(G) if conexa else -1
        cc = nx.average_clustering(G)
        graus = [g for _, g in G.degree()]
        print(f"{p:>6}{trocas:>8}{G.number_of_edges():>6}{'sim' if conexa else 'não':>8}"
              f"{d:>8.3f}{diam:>7}{cc:>8.3f}{f'{min(graus)}–{max(graus)}':>14}")

        pos = nx.circular_layout(G)
        # uma ligação é "nova" se une nós a mais de k/2 posições no círculo
        longe = [e for e in G.edges
                 if min(abs(e[0] - e[1]), N2 - abs(e[0] - e[1])) > K2 // 2]
        perto = [e for e in G.edges if e not in set(longe)]
        nx.draw_networkx_edges(G, pos, perto, ax=ax, edge_color="#868e96", width=0.9)
        nx.draw_networkx_edges(G, pos, longe, ax=ax, edge_color="#e8590c", width=1.1)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_size=[22 * g for g in graus],
                               node_color="#1c7ed6", edgecolors="white")
        ax.set_title(f"p = {p}   (trocas: {trocas})\nd = {d:.2f}   cc = {cc:.2f}",
                     fontweight="bold")
        ax.set_aspect("equal")
        ax.axis("off")

        ks = np.arange(0, 15)
        ax2.bar(ks, [graus.count(g) / N2 for g in ks], color="#1c7ed6")
        ax2.set(title=f"p = {p}", xlabel="grau")
    axs2[0].set_ylabel("fração de nós")
    fig.suptitle("Redes de WS (laranja: atalhos)", fontsize=14)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "redes_ws.png", dpi=130)
    fig2.tight_layout()
    fig2.savefig(FIG_DIR / "graus_ws.png", dpi=130)
    plt.close("all")

    print(f"\nMédias de {repeticoes} redes (± desvio-padrão)")
    print(f"{'p':>6}{'trocas':>8}{'d':>16}{'cc':>16}{'P(conexa)':>12}")
    for i, p in enumerate(PS2):
        ds, cs, ts, con = [], [], [], 0
        for r in range(repeticoes):
            viz, t = gerar_ws(N2, K2, p, np.random.default_rng([SEED, i, r, 1]))
            A = matriz(viz)
            G = para_networkx(viz)
            ts.append(t)
            cs.append(aglomeracao(A))
            if nx.is_connected(G):
                con += 1
                ds.append(distancia_media(A, np.arange(N2)))
        print(f"{p:>6}{np.mean(ts):>8.1f}{np.mean(ds):>9.3f} ± {np.std(ds):.3f}"
              f"{np.mean(cs):>9.3f} ± {np.std(cs):.3f}{con / repeticoes:>11.3f}")


if __name__ == "__main__":
    FIG_DIR.mkdir(exist_ok=True)
    exercicio_1()
    exercicio_2()
