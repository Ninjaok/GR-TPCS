#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GRAFOS E REDES — TPC 3: redes livres de escala
==============================================
Exercício 1: reprodução da figura (modelo de Barabási–Albert, m = 3) e 6.º passo.
Exercício 2: G(12,6,3) com o algoritmo de Barabási–Albert generalizado, a = 2.

Base teórica: slides "09-Redes-Livres-de-Escala.pdf" (algoritmo de BA no slide
19, BA generalizado no 26, comprimento médio e ultra-pequenos mundos no 34–35).

Execução:  python tpc_3_resolucao.py
Grava as figuras em figuras/ e imprime os resultados na consola.
"""

from __future__ import annotations

import math
import sys
from itertools import combinations, permutations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import tema  # noqa: E402

SEED = 42
FIG_DIR = Path(__file__).resolve().parent / "figuras"


# --------------------------------------------------------------------------- #
# Ligação preferencial (slide 19)
# --------------------------------------------------------------------------- #
def escolher_nos(G: nx.Graph, m: int, rng: np.random.Generator) -> list:
    """Escolhe m nós distintos, um a um, com probabilidade grau(u)/soma dos graus.

    Se não houver graus positivos (rede inicial sem arestas), a probabilidade
    não está definida e a escolha é uniforme.
    """
    livres, escolhidos = list(G), []
    for _ in range(m):
        pesos = np.array([G.degree(u) for u in livres], dtype=float)
        if pesos.sum() == 0:
            pesos[:] = 1
        i = rng.choice(len(livres), p=pesos / pesos.sum())
        escolhidos.append(livres.pop(i))
    return escolhidos


# --------------------------------------------------------------------------- #
# Exercício 1
# --------------------------------------------------------------------------- #
# Nós pela ordem de chegada; posições e ligações lidas da figura do enunciado.
POS = {1: (0, 0), 2: (1, 1), 3: (1.5, 0), 4: (0, 1), 5: (0.4, 1.5),
       6: (1.5, 1.5), 7: (1, 2), 8: (2.2, 1)}
# cores dos nós tal como na figura do enunciado (8 é o nó do sexto passo)
CORES = {1: "#e8906b", 2: "#ffff55", 3: "#a5a0f5", 4: "#c0ebf8", 5: "#b8901c",
         6: "#c6e65a", 7: "#f4a6c8", 8: "white"}
FIGURA = {4: {1, 2, 3}, 5: {2, 3, 4}, 6: {2, 3, 5}, 7: {1, 2, 5}}


def prob_conjunto(G: nx.Graph, alvo: set) -> float:
    """Probabilidade de a ligação preferencial escolher exatamente este conjunto."""
    total = 2 * G.number_of_edges()
    prob = 0.0
    for ordem in permutations(alvo):
        q, resto = 1.0, total
        for u in ordem:
            q *= G.degree(u) / resto
            resto -= G.degree(u)
        prob += q
    return prob


def crescer(semente: int, ate: int):
    """Algoritmo de BA a partir do triângulo, com m = 3, até existir o nó `ate`."""
    rng = np.random.default_rng(semente)
    G = nx.complete_graph([1, 2, 3])
    escolhas = {}
    for novo in range(4, ate + 1):
        alvos = escolher_nos(G, 3, rng)
        G.add_edges_from((novo, u) for u in alvos)
        escolhas[novo] = set(alvos)
        if novo in FIGURA and escolhas[novo] != FIGURA[novo]:
            return None                          # já não reproduz a figura
    return escolhas


def exercicio_1() -> None:
    print("=" * 78)
    print("EXERCÍCIO 1 — Barabási–Albert, triângulo inicial, m = 3")
    print("=" * 78)
    semente = next(s for s in range(1_000_000) if crescer(s, 7))
    escolhas = crescer(semente, 8)
    print(f"Primeira semente que reproduz a figura: {semente}\n")

    fig, axs = plt.subplots(1, 6, figsize=(17, 3.6))
    G = nx.complete_graph([1, 2, 3])
    prob_total = 1.0
    for passo, (ax, novo) in enumerate(zip(axs, range(3, 9)), start=1):
        if novo == 3:
            novos, tracejadas = {1, 2, 3}, list(G.edges)
        else:
            alvos = escolhas[novo]
            prob = prob_conjunto(G, alvos)
            if novo in FIGURA:
                prob_total *= prob
            graus = dict(G.degree())
            soma = sum(graus.values())
            print(f"Passo {passo}: entra o nó {novo} -> liga a {sorted(alvos)}   "
                  f"P(conjunto) = {prob:.4f}")
            print("   P[u] = " + "  ".join(f"{u}:{g}/{soma}" for u, g in graus.items()))
            novos, tracejadas = {novo}, [(novo, u) for u in alvos]
            G.add_edges_from(tracejadas)
        antigas = [e for e in G.edges
                   if set(e) not in [set(t) for t in tracejadas]]
        nx.draw_networkx_edges(G, POS, antigas, ax=ax, edge_color="#7f96c4", width=1.4)
        nx.draw_networkx_edges(G, POS, tracejadas, ax=ax, style=":", width=1.6,
                               edge_color=[tema.LINHA] * len(tracejadas))
        nx.draw_networkx_nodes(
            G, POS, ax=ax, node_size=190, edgecolors=tema.LINHA,
            node_color=["white" if v in novos else CORES[v] for v in G])
        nx.draw_networkx_labels(G, POS, ax=ax, font_size=8)
        ax.set(xlim=(-0.3, 2.5 if passo == 6 else 1.8), ylim=(-0.3, 2.3))
        ax.set_title(f"({'abcdef'[passo - 1]})" + ("  6.º passo" if passo == 6 else ""))
        ax.axis("off")
    print(f"\nProbabilidade da sequência da figura (b)–(e): {prob_total:.5f}")
    print(f"Graus após o 6.º passo: {dict(G.degree())}   m = {G.number_of_edges()}")
    fig.suptitle("Barabási–Albert com m = 3: figura do enunciado e sexto passo",
                 fontsize=13.8, fontweight="bold")
    fig.tight_layout()
    tema.guardar(fig, FIG_DIR, "redes/01_sequencia_ba.png")


# --------------------------------------------------------------------------- #
# Exercício 2 — Barabási–Albert generalizado (slide 26)
# --------------------------------------------------------------------------- #
N, N0, M, A = 12, 6, 3, 2


def gerar_generalizado(n: int, n0: int, m: int, a: int, rng: np.random.Generator):
    """Algoritmo de BA generalizado. Devolve (rede, histórico das iterações).

    Em cada instante t:
      1. entra o nó v_t com m ligações preferenciais a nós de V_{t-1};
      2. juntam-se a·m ligações entre nós não adjacentes de V_{t-1}, com
         probabilidade proporcional a grau(u)·grau(w).
    Os graus são atualizados após cada ligação. Quando nenhum par disponível
    tem produto positivo, a escolha entre os pares livres é uniforme.
    """
    G = nx.empty_graph(n0)
    pontas: list[int] = []      # cada nó aparece tantas vezes quanto o seu grau
    historico = []

    def ligar(u, w):
        G.add_edge(u, w)
        pontas.extend((u, w))

    for novo in range(n0, n):
        if len(pontas) < 100:
            alvos = escolher_nos(G, m, rng)
        else:                   # equivalente, mas rápido em redes grandes
            alvos = []
            while len(alvos) < m:
                u = pontas[rng.integers(len(pontas))]
                if u not in alvos:
                    alvos.append(u)
        for u in alvos:
            ligar(novo, u)

        internas = []
        for _ in range(a * m):
            par = None
            for _ in range(200):          # sorteio por rejeição: peso grau·grau
                u, w = (pontas[i] for i in rng.integers(len(pontas), size=2))
                if u != w and novo not in (u, w) and not G.has_edge(u, w):
                    par = (u, w)
                    break
            if par is None:               # rede densa: enumerar os pares livres
                livres = [(u, w) for u, w in combinations(range(novo), 2)
                          if not G.has_edge(u, w)]
                pesos = np.array([G.degree(u) * G.degree(w) for u, w in livres], float)
                if pesos.sum() == 0:
                    pesos[:] = 1
                par = livres[rng.choice(len(livres), p=pesos / pesos.sum())]
            ligar(*par)
            internas.append(par)
        historico.append((novo, alvos, internas))
    return G, historico


def distancia_media(G: nx.Graph, rng, fontes: int = 200) -> float:
    """Distância média (exata se n <= fontes; senão, por amostragem de fontes)."""
    n = G.number_of_nodes()
    adj = csr_matrix(nx.to_scipy_sparse_array(G, nodelist=range(n), format="csr"))
    adj.indices, adj.indptr = adj.indices.astype("int32"), adj.indptr.astype("int32")
    idx = np.arange(n) if n <= fontes else rng.choice(n, fontes, replace=False)
    D = dijkstra(adj, indices=idx, unweighted=True)
    ok = np.isfinite(D)
    return float(D[ok].sum() / (ok.sum() - len(idx)))


def alfa_mle(graus: np.ndarray, kmin: int) -> tuple[float, float, int]:
    """Máxima verosimilhança (aprox. discreta) do expoente, para graus >= kmin."""
    x = graus[graus >= kmin]
    alfa = 1 + len(x) / np.log(x / (kmin - 0.5)).sum()
    return alfa, (alfa - 1) / math.sqrt(len(x)), len(x)


def desenhar_iteracoes(historico) -> None:
    fig, axs = plt.subplots(2, 4, figsize=(17, 9))
    pos = nx.circular_layout(range(N))
    G = nx.empty_graph(N0)
    for t, ax in enumerate(axs.ravel()):
        ax.axis("off")
        if t > len(historico):
            continue
        novas, internas, novo = [], [], None
        antigas = list(G.edges)
        if t > 0:
            novo, alvos, internas = historico[t - 1]
            novas = [(novo, u) for u in alvos]
            G.add_edges_from(novas + internas)
        nx.draw_networkx_edges(G, pos, antigas, ax=ax, edge_color=tema.LIGACAO)
        nx.draw_networkx_edges(G, pos, internas, ax=ax, edge_color=tema.AZUL, width=1.7)
        nx.draw_networkx_edges(G, pos, novas, ax=ax, edge_color=tema.LARANJA, width=2)
        nx.draw_networkx_nodes(
            G, pos, ax=ax, node_size=[130 + 45 * G.degree(v) for v in G],
            node_color=["#f6b9a8" if v == novo else "#c4dbf7" for v in G],
            edgecolors=tema.LINHA)
        nx.draw_networkx_labels(G, pos, {v: v + 1 for v in G}, ax=ax, font_size=9)
        ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25))
        ax.set_title(f"t = {t}   n = {len(G)}   arestas = {G.number_of_edges()}")
    fig.suptitle("BA generalizado, G(12,6,3) com a = 2   "
                 "(laranja: 3 ligações do nó novo; azul: 6 ligações internas)",
                 fontsize=13.8, fontweight="bold")
    fig.tight_layout()
    tema.guardar(fig, FIG_DIR, "redes/02_iteracoes.png")


def exercicio_2() -> None:
    alfa = 2 + 1 / (1 + 2 * A)
    print("\n" + "=" * 78)
    print(f"EXERCÍCIO 2 — G({N},{N0},{M}) com a = {A}")
    print("=" * 78)
    G, hist = gerar_generalizado(N, N0, M, A, np.random.default_rng(SEED))
    for t, (novo, alvos, internas) in enumerate(hist, start=1):
        print(f"t = {t}: nó {novo + 1:>2} -> {sorted(u + 1 for u in alvos)}   internas: "
              + " ".join(f"{min(e) + 1}-{max(e) + 1}" for e in internas))
    desenhar_iteracoes(hist)

    graus = np.array([G.degree(v) for v in range(N)])
    print(f"\nb) alfa = 2 + 1/(1+2a) = {alfa:.2f}")
    print(f"   graus (nós 1–12): {graus.tolist()}")
    print(f"   m = {G.number_of_edges()}   grau médio = {graus.mean():.2f}   "
          f"densidade = {nx.density(G):.3f}   cc = {nx.average_clustering(G):.3f}")
    print(f"   grau máximo previsto kmin·n^(1/(alfa-1)) = {M * N ** (1 / (alfa - 1)):.1f}"
          f"   (máximo possível: {N - 1})")

    grandes = {n: [gerar_generalizado(n, N0, M, A, np.random.default_rng([SEED, n, r]))[0]
                   for r in range(3)] for n in (100, 1000, 10_000)}
    todos = np.concatenate([[g for _, g in H.degree()] for H in grandes[10_000]])
    print("   Expoente estimado em 3 redes com n = 10000:")
    for kmin in (3, 5, 10, 20, 40):
        est, erro, usados = alfa_mle(todos, kmin)
        print(f"     graus >= {kmin:>2}: alfa = {est:.3f} ± {erro:.3f}  ({usados} nós)")

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ks = np.arange(1, N)
    ax.bar(ks, [(graus == k).mean() for k in ks], color=tema.AZUL, label="rede obtida")
    teo = np.where(ks >= M, ks.astype(float) ** -alfa, 0)
    ax.plot(ks[ks >= M], (teo / teo.sum())[ks >= M], "o--", color=tema.LARANJA,
            label=f"lei de potência, α = {alfa:.1f}")
    ax.set(xticks=ks, ylim=(0, 0.45))
    tema.aplicar_tema(ax, "Graus em G(12,6,3), a = 2", "grau k", "P[δ(v) = k]", "y")
    tema.guardar(fig, FIG_DIR, "bar_charts/03_graus_rede_12.png")

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    x = np.sort(todos)
    ax.loglog(x, 1 - np.arange(len(x)) / len(x), ".", ms=4, color=tema.AZUL,
              label="3 redes com n = 10 000")
    ref = np.array([10, 1000.0])
    ax.loglog(ref, (todos >= 10).mean() * (ref / 10) ** (1 - alfa), "--",
              color=tema.LARANJA, label=f"declive 1 − α = {1 - alfa:.1f}")
    tema.aplicar_tema(ax, "Graus numa rede grande", "grau k", "P[δ(v) ≥ k]")
    tema.guardar(fig, FIG_DIR, "line_charts/04_graus_rede_grande.png")

    def teorico(n):
        return math.log(math.log(n)) / math.log(alfa - 1)

    print(f"\nc) ln(ln n)/ln(alfa-1) = {teorico(N):.2f}")
    print(f"   valor medido na rede = {nx.average_shortest_path_length(G):.4f}   "
          f"diâmetro = {nx.diameter(G)}")
    amostra = [gerar_generalizado(N, N0, M, A, np.random.default_rng([SEED, r]))[0]
               for r in range(500)]
    ds = [nx.average_shortest_path_length(H) for H in amostra if nx.is_connected(H)]
    print(f"   média de {len(ds)} redes conexas em 500 = {np.mean(ds):.4f} ± {np.std(ds):.4f}")

    print("\nd) Crescimento da distância média (3 redes por n)")
    print(f"{'n':>8}{'d medido':>11}{'d ER (mesmo n, m)':>20}{'ln(ln n)':>10}"
          f"{'ln n':>8}{'fórmula':>9}{'grau máx.':>11}")
    ns, d_ba, d_er = [], [], []
    for n, redes in grandes.items():
        rng = np.random.default_rng([SEED, n])
        ba = np.mean([distancia_media(H, rng) for H in redes])
        er = np.mean([distancia_media(
            nx.gnm_random_graph(n, H.number_of_edges(), seed=SEED + i), rng)
            for i, H in enumerate(redes)])
        kmax = np.mean([max(g for _, g in H.degree()) for H in redes])
        ns.append(n), d_ba.append(ba), d_er.append(er)
        print(f"{n:>8}{ba:>11.3f}{er:>20.3f}{math.log(math.log(n)):>10.3f}"
              f"{math.log(n):>8.2f}{teorico(n):>9.2f}{kmax:>11.0f}")

    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.semilogx(ns, d_er, "s-", color=tema.CORES_MODELOS["ER"],
                label="Erdős–Rényi (mesmo n e m)")
    ax.semilogx(ns, d_ba, "o-", color=tema.CORES_MODELOS["BA"],
                label="BA generalizado, a = 2")
    tema.aplicar_tema(ax, "Crescimento da distância média", "número de nós n",
                      "distância média")
    tema.guardar(fig, FIG_DIR, "line_charts/05_distancia_media.png")


if __name__ == "__main__":
    FIG_DIR.mkdir(exist_ok=True)
    exercicio_1()
    exercicio_2()
