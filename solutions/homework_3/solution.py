#!/usr/bin/env python3
"""
GRAPHS AND NETWORKS: Homework 3, scale-free networks
====================================================
Exercise 1: reproduces the figure (Barabási–Albert, m = 3) and adds a 6th step.
Exercise 2: G(12,6,3) with the generalised Barabási–Albert algorithm, a = 2.

Based on the course slides "09-Redes-Livres-de-Escala.pdf" (BA algorithm on
slide 19, generalised BA on 26, mean path length and ultra-small worlds 34–35).

Run:  python solution.py
"""

from __future__ import annotations

import math
import sys
from itertools import combinations, permutations
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "docs" / "figures"))
import theme  # noqa: E402

SEED = 42
FIG_DIR = theme.FIGURES / "en" / "homework_3"


def choose_nodes(G: nx.Graph, m: int, rng: np.random.Generator) -> list:
    """Preferential attachment (slide 19): m distinct nodes, one at a time,
    with probability degree(u) / sum of degrees. Uniform if all degrees are 0."""
    free, chosen = list(G), []
    for _ in range(m):
        weights = np.array([G.degree(u) for u in free], dtype=float)
        if weights.sum() == 0:
            weights[:] = 1
        i = rng.choice(len(free), p=weights / weights.sum())
        chosen.append(free.pop(i))
    return chosen


# ---------------------------------------------------------------- Exercise 1
# Nodes in order of arrival; positions and edges read from the assignment figure.
POS = {1: (0, 0), 2: (1, 1), 3: (1.5, 0), 4: (0, 1), 5: (0.4, 1.5),
       6: (1.5, 1.5), 7: (1, 2), 8: (2.2, 1)}
# node colours as in the assignment figure (8 is the sixth-step node)
COLORS = {1: "#e8906b", 2: "#ffff55", 3: "#a5a0f5", 4: "#c0ebf8", 5: "#b8901c",
          6: "#c6e65a", 7: "#f4a6c8", 8: "white"}
FIGURE = {4: {1, 2, 3}, 5: {2, 3, 4}, 6: {2, 3, 5}, 7: {1, 2, 5}}


def set_probability(G: nx.Graph, target: set) -> float:
    """Probability that preferential attachment picks exactly this set."""
    total = 2 * G.number_of_edges()
    prob = 0.0
    for order in permutations(target):
        q, rest = 1.0, total
        for u in order:
            q *= G.degree(u) / rest
            rest -= G.degree(u)
        prob += q
    return prob


def grow(seed: int, until: int):
    """BA from the triangle with m = 3 until node `until` exists."""
    rng = np.random.default_rng(seed)
    G = nx.complete_graph([1, 2, 3])
    choices = {}
    for new in range(4, until + 1):
        targets = choose_nodes(G, 3, rng)
        G.add_edges_from((new, u) for u in targets)
        choices[new] = set(targets)
        if new in FIGURE and choices[new] != FIGURE[new]:
            return None
    return choices


def exercise_1() -> None:
    print("=" * 78 + "\nEXERCISE 1: Barabási–Albert, initial triangle, m = 3\n" + "=" * 78)
    seed = next(s for s in range(1_000_000) if grow(s, 7))
    choices = grow(seed, 8)
    print(f"First seed that reproduces the figure: {seed}\n")

    fig, axs = plt.subplots(1, 6, figsize=(17, 3.6))
    G = nx.complete_graph([1, 2, 3])
    total_prob = 1.0
    for step, (ax, new) in enumerate(zip(axs, range(3, 9)), start=1):
        if new == 3:
            new_nodes, dotted = {1, 2, 3}, list(G.edges)
        else:
            targets = choices[new]
            prob = set_probability(G, targets)
            if new in FIGURE:
                total_prob *= prob
            degrees = dict(G.degree())
            total = sum(degrees.values())
            print(f"Step {step}: node {new} joins {sorted(targets)}   "
                  f"P(set) = {prob:.4f}")
            print("   P[u] = " + "  ".join(f"{u}:{g}/{total}" for u, g in degrees.items()))
            new_nodes, dotted = {new}, [(new, u) for u in targets]
            G.add_edges_from(dotted)
        old = [e for e in G.edges if set(e) not in [set(t) for t in dotted]]
        nx.draw_networkx_edges(G, POS, old, ax=ax, edge_color="#7f96c4", width=1.4)
        nx.draw_networkx_edges(G, POS, dotted, ax=ax, style=":", width=1.6,
                               edge_color=[theme.LINE] * len(dotted))
        nx.draw_networkx_nodes(
            G, POS, ax=ax, node_size=190, edgecolors=theme.LINE,
            node_color=["white" if v in new_nodes else COLORS[v] for v in G])
        nx.draw_networkx_labels(G, POS, ax=ax, font_size=8)
        ax.set(xlim=(-0.3, 2.5 if step == 6 else 1.8), ylim=(-0.3, 2.3))
        ax.set_title(f"({'abcdef'[step - 1]})" + ("  6th step" if step == 6 else ""))
        ax.axis("off")
    print(f"\nProbability of the sequence (b)–(e): {total_prob:.5f}")
    print(f"Degrees after step 6: {dict(G.degree())}   m = {G.number_of_edges()}")
    fig.suptitle("Barabási–Albert with m = 3: assignment figure and sixth step",
                 fontsize=13.8, fontweight="bold")
    fig.tight_layout()
    theme.save(fig, FIG_DIR, "networks/01_ba_sequence.png")


# ---------------------------------------------------------------- Exercise 2
N, N0, M, A = 12, 6, 3, 2


def generate_generalised(n: int, n0: int, m: int, a: int, rng: np.random.Generator):
    """Generalised BA (slide 26). Returns (network, history of iterations).

    At each time t a new node arrives with m preferential edges, then a·m edges
    are added between non-adjacent old nodes, with probability proportional to
    degree(u)·degree(w). Degrees are updated after every edge; if no free pair
    has a positive product, the choice among free pairs is uniform.
    """
    G = nx.empty_graph(n0)
    stubs: list[int] = []       # each node appears once per unit of degree
    history = []

    def link(u, w):
        G.add_edge(u, w)
        stubs.extend((u, w))

    for new in range(n0, n):
        if len(stubs) < 100:
            targets = choose_nodes(G, m, rng)
        else:                   # equivalent, but fast for large networks
            targets = []
            while len(targets) < m:
                u = stubs[rng.integers(len(stubs))]
                if u not in targets:
                    targets.append(u)
        for u in targets:
            link(new, u)

        internal = []
        for _ in range(a * m):
            pair = None
            for _ in range(200):          # rejection sampling
                u, w = (stubs[i] for i in rng.integers(len(stubs), size=2))
                if u != w and new not in (u, w) and not G.has_edge(u, w):
                    pair = (u, w)
                    break
            if pair is None:              # dense network: list the free pairs
                free = [(u, w) for u, w in combinations(range(new), 2)
                        if not G.has_edge(u, w)]
                weights = np.array([G.degree(u) * G.degree(w) for u, w in free], float)
                if weights.sum() == 0:
                    weights[:] = 1
                pair = free[rng.choice(len(free), p=weights / weights.sum())]
            link(*pair)
            internal.append(pair)
        history.append((new, targets, internal))
    return G, history


def mean_distance(G: nx.Graph, rng, sources: int = 200) -> float:
    """Mean distance (exact if n <= sources, otherwise sampled)."""
    n = G.number_of_nodes()
    adj = csr_matrix(nx.to_scipy_sparse_array(G, nodelist=range(n), format="csr"))
    adj.indices, adj.indptr = adj.indices.astype("int32"), adj.indptr.astype("int32")
    idx = np.arange(n) if n <= sources else rng.choice(n, sources, replace=False)
    D = dijkstra(adj, indices=idx, unweighted=True)
    ok = np.isfinite(D)
    return float(D[ok].sum() / (ok.sum() - len(idx)))


def alpha_mle(degrees: np.ndarray, kmin: int) -> tuple[float, float, int]:
    """Maximum likelihood exponent (discrete approximation), degrees >= kmin."""
    x = degrees[degrees >= kmin]
    alpha = 1 + len(x) / np.log(x / (kmin - 0.5)).sum()
    return alpha, (alpha - 1) / math.sqrt(len(x)), len(x)


def plot_iterations(history) -> None:
    fig, axs = plt.subplots(2, 4, figsize=(17, 9))
    pos = nx.circular_layout(range(N))
    G = nx.empty_graph(N0)
    for t, ax in enumerate(axs.ravel()):
        ax.axis("off")
        if t > len(history):
            continue
        fresh, internal, new = [], [], None
        old = list(G.edges)
        if t > 0:
            new, targets, internal = history[t - 1]
            fresh = [(new, u) for u in targets]
            G.add_edges_from(fresh + internal)
        nx.draw_networkx_edges(G, pos, old, ax=ax, edge_color=theme.EDGE)
        nx.draw_networkx_edges(G, pos, internal, ax=ax, edge_color=theme.BLUE, width=1.7)
        nx.draw_networkx_edges(G, pos, fresh, ax=ax, edge_color=theme.ORANGE, width=2)
        nx.draw_networkx_nodes(
            G, pos, ax=ax, node_size=[130 + 45 * G.degree(v) for v in G],
            node_color=["#f6b9a8" if v == new else "#c4dbf7" for v in G],
            edgecolors=theme.LINE)
        nx.draw_networkx_labels(G, pos, {v: v + 1 for v in G}, ax=ax, font_size=9)
        ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25))
        ax.set_title(f"t = {t}   n = {len(G)}   edges = {G.number_of_edges()}")
    fig.suptitle("Generalised BA, G(12,6,3) with a = 2   "
                 "(orange: 3 edges of the new node; blue: 6 internal edges)",
                 fontsize=13.8, fontweight="bold")
    fig.tight_layout()
    theme.save(fig, FIG_DIR, "networks/02_iterations.png")


def exercise_2() -> None:
    alpha = 2 + 1 / (1 + 2 * A)
    print("\n" + "=" * 78 + f"\nEXERCISE 2: G({N},{N0},{M}) with a = {A}\n" + "=" * 78)
    G, hist = generate_generalised(N, N0, M, A, np.random.default_rng(SEED))
    for t, (new, targets, internal) in enumerate(hist, start=1):
        print(f"t = {t}: node {new + 1:>2} -> {sorted(u + 1 for u in targets)}   internal: "
              + " ".join(f"{min(e) + 1}-{max(e) + 1}" for e in internal))
    plot_iterations(hist)

    degrees = np.array([G.degree(v) for v in range(N)])
    print(f"\nb) alpha = 2 + 1/(1+2a) = {alpha:.2f}")
    print(f"   degrees (nodes 1–12): {degrees.tolist()}")
    print(f"   m = {G.number_of_edges()}   mean degree = {degrees.mean():.2f}   "
          f"density = {nx.density(G):.3f}   cc = {nx.average_clustering(G):.3f}")
    print(f"   predicted max degree kmin·n^(1/(alpha-1)) = "
          f"{M * N ** (1 / (alpha - 1)):.1f}   (largest possible: {N - 1})")

    large = {n: [generate_generalised(n, N0, M, A, np.random.default_rng([SEED, n, r]))[0]
                 for r in range(3)] for n in (100, 1000, 10_000)}
    pooled = np.concatenate([[g for _, g in H.degree()] for H in large[10_000]])
    print("   Exponent estimated in 3 networks with n = 10000:")
    for kmin in (3, 5, 10, 20, 40):
        est, err, used = alpha_mle(pooled, kmin)
        print(f"     degrees >= {kmin:>2}: alpha = {est:.3f} ± {err:.3f}  ({used} nodes)")

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ks = np.arange(1, N)
    ax.bar(ks, [(degrees == k).mean() for k in ks], color=theme.BLUE,
           label="sampled network")
    th = np.where(ks >= M, ks.astype(float) ** -alpha, 0)
    ax.plot(ks[ks >= M], (th / th.sum())[ks >= M], "o--", color=theme.ORANGE,
            label=f"power law, α = {alpha:.1f}")
    ax.set(xticks=ks, ylim=(0, 0.45))
    theme.apply_theme(ax, "Degrees in G(12,6,3), a = 2", "degree k", "P[δ(v) = k]", "y")
    theme.save(fig, FIG_DIR, "bar_charts/03_degrees_12_nodes.png")

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    x = np.sort(pooled)
    ax.loglog(x, 1 - np.arange(len(x)) / len(x), ".", ms=4, color=theme.BLUE,
              label="3 networks with n = 10,000")
    ref = np.array([10, 1000.0])
    ax.loglog(ref, (pooled >= 10).mean() * (ref / 10) ** (1 - alpha), "--",
              color=theme.ORANGE, label=f"slope 1 − α = {1 - alpha:.1f}")
    theme.apply_theme(ax, "Degrees in a large network", "degree k", "P[δ(v) ≥ k]")
    theme.save(fig, FIG_DIR, "line_charts/04_degrees_large_network.png")

    def theory(n):
        return math.log(math.log(n)) / math.log(alpha - 1)

    print(f"\nc) ln(ln n)/ln(alpha-1) = {theory(N):.2f}")
    print(f"   measured in the network = {nx.average_shortest_path_length(G):.4f}   "
          f"diameter = {nx.diameter(G)}")
    sample = [generate_generalised(N, N0, M, A, np.random.default_rng([SEED, r]))[0]
              for r in range(500)]
    ds = [nx.average_shortest_path_length(H) for H in sample if nx.is_connected(H)]
    print(f"   mean of {len(ds)} connected networks in 500 = "
          f"{np.mean(ds):.4f} ± {np.std(ds):.4f}")

    print("\nd) Growth of the mean distance (3 networks per n)")
    print(f"{'n':>8}{'measured d':>12}{'ER d (same n, m)':>20}{'ln(ln n)':>10}"
          f"{'ln n':>8}{'formula':>9}{'max degree':>12}")
    ns, d_ba, d_er = [], [], []
    for n, nets in large.items():
        rng = np.random.default_rng([SEED, n])
        ba = np.mean([mean_distance(H, rng) for H in nets])
        er = np.mean([mean_distance(
            nx.gnm_random_graph(n, H.number_of_edges(), seed=SEED + i), rng)
            for i, H in enumerate(nets)])
        kmax = np.mean([max(g for _, g in H.degree()) for H in nets])
        ns.append(n), d_ba.append(ba), d_er.append(er)
        print(f"{n:>8}{ba:>12.3f}{er:>20.3f}{math.log(math.log(n)):>10.3f}"
              f"{math.log(n):>8.2f}{theory(n):>9.2f}{kmax:>12.0f}")

    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.semilogx(ns, d_er, "s-", color=theme.MODEL_COLORS["ER"],
                label="Erdős–Rényi (same n and m)")
    ax.semilogx(ns, d_ba, "o-", color=theme.MODEL_COLORS["BA"],
                label="generalised BA, a = 2")
    theme.apply_theme(ax, "Growth of the mean distance", "number of nodes n",
                      "mean distance")
    theme.save(fig, FIG_DIR, "line_charts/05_mean_distance.png")


if __name__ == "__main__":
    exercise_1()
    exercise_2()
