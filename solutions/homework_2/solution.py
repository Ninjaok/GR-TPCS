#!/usr/bin/env python3
"""
GRAPHS AND NETWORKS: Homework 2, Watts–Strogatz (WS) networks G(n,k,p)
======================================================================
Exercise 1: n = 10^4, k = 16. Normalised mean distance and clustering curves,
            small-world property and estimate of p_c.
Exercise 2: n = 40, k = 6, with p = 0, 0.02, 0.2 and 1.

Based on the course slides "08-Small-World.pdf" (algorithm on slide 13, values
for p = 0 and p = 1 on slides 18–20, property and p_c on slides 21–22).

Run:  python solution.py
"""

from __future__ import annotations

import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "docs" / "figures"))
import theme  # noqa: E402

SEED = 42
FIG_DIR = theme.FIGURES / "en" / "homework_2"

# Exercise 1
N1, K1 = 10_000, 16
RUNS = 8             # independent networks per value of p
SOURCES = 64         # start nodes used to estimate the mean distance
PS = np.unique(np.concatenate([
    np.logspace(-7, -1, 19),
    [0.2, 0.3, 0.4, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 1.0],
]))

# Exercise 2
N2, K2 = 40, 6
PS2 = [0.0, 0.02, 0.2, 1.0]


def generate_ws(n: int, k: int, p: float, rng: np.random.Generator):
    """Slide 13. Returns (neighbour sets, number of rewired edges).

    Start from a ring where each node links to k/2 neighbours on each side; then
    replace each edge {u,v}, once, with probability p, by {u,w} with w uniform,
    without self-loops or repeated edges.
    """
    adj = [set() for _ in range(n)]
    for u in range(n):
        for j in range(1, k // 2 + 1):
            v = (u + j) % n
            adj[u].add(v)
            adj[v].add(u)

    rewired = 0
    for j in range(1, k // 2 + 1):
        for u in np.flatnonzero(rng.random(n) < p).tolist():
            v = (u + j) % n
            if len(adj[u]) >= n - 1:
                continue
            w = int(rng.integers(n))
            while w == u or w in adj[u]:
                w = int(rng.integers(n))
            adj[u].remove(v)
            adj[v].remove(u)
            adj[u].add(w)
            adj[w].add(u)
            rewired += 1
    return adj, rewired


def to_matrix(adj) -> csr_matrix:
    n = len(adj)
    degrees = np.array([len(s) for s in adj])
    columns = np.fromiter((w for s in adj for w in s), dtype=np.int32)
    return csr_matrix(
        (np.ones(len(columns)), columns, np.r_[0, np.cumsum(degrees)]), shape=(n, n))


def clustering(A: csr_matrix) -> float:
    """cc(G): mean of (links between neighbours of v) / C(degree(v), 2)."""
    degrees = np.asarray(A.sum(axis=1)).ravel()
    two_triangles = np.asarray((A @ A).multiply(A).sum(axis=1)).ravel()
    pairs = degrees * (degrees - 1)
    return float(np.divide(two_triangles, pairs,
                           out=np.zeros_like(pairs), where=pairs > 0).mean())


def mean_distance(A: csr_matrix, sources) -> float:
    D = dijkstra(A, directed=True, indices=sources, unweighted=True)
    finite = np.isfinite(D)
    return float(D[finite].sum() / (finite.sum() - len(sources)))


# Slides 18–20. The general formulas use the number of neighbours on EACH SIDE:
# with K = k/2 they agree with the slides' own examples (k = 4 gives cc = 1/2).
def cc_regular(k: int) -> float:
    K = k // 2
    return 3 * (K - 1) / (2 * (2 * K - 1))


def d_regular(n: int, k: int) -> float:
    K = k // 2
    return (n + 2 * K - 1) / (4 * K)


def d_regular_exact(n: int, k: int) -> float:
    """On the ring, the node j positions away is at distance ceil(j / (k/2))."""
    return sum(math.ceil(min(j, n - j) / (k // 2)) for j in range(1, n)) / (n - 1)


def simulate(args) -> tuple[int, int, float, float, int]:
    i, r = args
    rng = np.random.default_rng([SEED, i, r])
    adj, rewired = generate_ws(N1, K1, PS[i], rng)
    A = to_matrix(adj)
    sources = rng.choice(N1, SOURCES, replace=False)
    return i, r, mean_distance(A, sources), clustering(A), rewired


def crossing(ps, d, c) -> float:
    """p_c, where the normalised curves cross (interpolation)."""
    diff = np.log(c) - np.log(d)
    i = np.flatnonzero((diff[:-1] > 0) & (diff[1:] <= 0))[0]
    return float(ps[i] + (ps[i + 1] - ps[i]) * diff[i] / (diff[i] - diff[i + 1]))


def exercise_1() -> None:
    print("=" * 78 + f"\nEXERCISE 1: WS G(n,k,p), n = {N1}, k = {K1}\n" + "=" * 78)
    d0, c0 = d_regular_exact(N1, K1), cc_regular(K1)
    print(f"p = 0:  d = {d0:.2f} (formula: {d_regular(N1, K1):.2f})   cc = {c0:.4f}")
    print(f"p = 1:  d ≈ ln(n)/ln(k) = {math.log(N1) / math.log(K1):.2f}"
          f"   cc ≈ k/n = {K1 / N1:.4f}")
    print(f"1 expected shortcut (n·k·p/2 = 1) at p = {2 / (N1 * K1):.2e}")

    D = np.empty((len(PS), RUNS))
    C, T = np.empty_like(D), np.empty_like(D)
    tasks = [(i, r) for i in range(len(PS)) for r in range(RUNS)]
    with ProcessPoolExecutor() as ex:
        for i, r, d, c, t in ex.map(simulate, tasks, chunksize=2):
            D[i, r], C[i, r], T[i, r] = d, c, t
    Dn, Cn = D / d0, C / c0

    print(f"\nMeans of {RUNS} networks per p (± standard deviation)")
    print(f"{'p':>10}{'shortcuts':>11}{'d':>9}{'d/d(0)':>17}{'cc/cc(0)':>18}{'(1-p)^3':>10}")
    for i, p in enumerate(PS):
        print(f"{p:>10.2e}{T[i].mean():>11.1f}{D[i].mean():>9.2f}"
              f"{Dn[i].mean():>9.4f} ± {Dn[i].std(ddof=1):.4f}"
              f"{Cn[i].mean():>10.4f} ± {Cn[i].std(ddof=1):.4f}{(1 - p) ** 3:>9.4f}")

    zone = PS >= 0.1
    pcs = [crossing(PS[zone], Dn[zone, r], Cn[zone, r]) for r in range(RUNS)]
    pc = float(np.mean(pcs))
    print(f"\np_c = {pc:.3f} ± {np.std(pcs, ddof=1):.3f} (algorithm of slide 13)")
    print(f"p_c with two rewiring chances per edge = {1 - math.sqrt(1 - pc):.3f}")

    fig, ax = plt.subplots(figsize=(10, 5.8))
    ax.axvspan(1e-3, 1e-1, color=theme.YELLOW, alpha=0.12, label="]10⁻³, 10⁻¹[")
    for data, color, marker, name in [
            (Dn, theme.BLUE, "o", "distance d(p)/d(0)"),
            (Cn, theme.ORANGE, "s", "clustering cc(p)/cc(0)")]:
        ax.plot(PS, data.mean(1), marker + "-", color=color, ms=5, lw=1.4, label=name)
        ax.fill_between(PS, data.min(1), data.max(1), color=color, alpha=0.18, lw=0)
    ax.axvline(pc, color=theme.GREEN, ls="--", label=f"p_c ≈ {pc:.2f}")
    ax.axvline(2 / (N1 * K1), color=theme.MUTED, ls=":", label="1 expected shortcut")
    ax.set(xscale="log", yscale="log")
    theme.apply_theme(ax, f"Small worlds in G(n,k,p), n = {N1}, k = {K1}",
                      "probability p", "normalised value")
    theme.note(ax, f"Means of {RUNS} networks; the band goes from minimum to maximum.")
    theme.save(fig, FIG_DIR, "line_charts/01_small_world.png")


def to_networkx(adj) -> nx.Graph:
    G = nx.Graph()
    G.add_nodes_from(range(len(adj)))
    G.add_edges_from((u, v) for u, s in enumerate(adj) for v in s if u < v)
    return G


def exercise_2(repetitions: int = 500) -> None:
    print("\n" + "=" * 78 + f"\nEXERCISE 2: WS G(n,k,p), n = {N2}, k = {K2}\n" + "=" * 78)
    print(f"p = 0:  d = {d_regular_exact(N2, K2):.3f} (formula: {d_regular(N2, K2):.3f})"
          f"   cc = {cc_regular(K2):.3f}")
    print(f"ln(n)/ln(k) = {math.log(N2) / math.log(K2):.2f}   ln(n) = {math.log(N2):.2f}")

    print("\nNetworks shown in the figures")
    print(f"{'p':>6}{'rewired':>9}{'m':>6}{'conn.':>7}{'d':>8}{'diam.':>7}"
          f"{'cc':>8}{'degree min–max':>17}")
    for i, (p, slug) in enumerate(zip(PS2, ["p0", "p002", "p02", "p1"])):
        adj, rewired = generate_ws(N2, K2, p, np.random.default_rng([SEED, i]))
        G = to_networkx(adj)
        connected = nx.is_connected(G)
        d = nx.average_shortest_path_length(G) if connected else math.nan
        diameter = nx.diameter(G) if connected else -1
        cc = nx.average_clustering(G)
        degrees = [g for _, g in G.degree()]
        print(f"{p:>6}{rewired:>9}{G.number_of_edges():>6}"
              f"{'yes' if connected else 'no':>7}{d:>8.3f}{diameter:>7}{cc:>8.3f}"
              f"{f'{min(degrees)}–{max(degrees)}':>17}")

        fig, ax = theme.network_figure(
            f"p = {p}", f"rewired: {rewired} · d = {d:.2f} · cc = {cc:.2f}")
        pos = nx.circular_layout(G)
        # shortcut: joins nodes more than k/2 positions apart on the ring
        long = [e for e in G.edges
                if min(abs(e[0] - e[1]), N2 - abs(e[0] - e[1])) > K2 // 2]
        theme.draw_edges(G, pos, ax, [e for e in G.edges if e not in set(long)])
        if long:
            theme.draw_edges(G, pos, ax, long, theme.ORANGE)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_size=[18 * g for g in degrees],
                               node_color=theme.P_COLORS[p], edgecolors="white")
        ax.set_aspect("equal")
        theme.save(fig, FIG_DIR, f"networks/0{i + 2}_network_{slug}.png")

        fig, ax = plt.subplots(figsize=(6, 3.8))
        ks = np.arange(0, 11)
        ax.bar(ks, [degrees.count(g) / N2 for g in ks], color=theme.P_COLORS[p])
        ax.set(xticks=ks, ylim=(0, 1.05))
        theme.apply_theme(ax, f"Degrees, p = {p}", "degree", "fraction of nodes", "y")
        theme.save(fig, FIG_DIR, f"bar_charts/0{i + 6}_degrees_{slug}.png")

    print(f"\nMeans of {repetitions} networks (± standard deviation)")
    print(f"{'p':>6}{'rewired':>9}{'d':>16}{'cc':>16}{'P(conn.)':>12}")
    for i, p in enumerate(PS2):
        ds, cs, ts, conn = [], [], [], 0
        for r in range(repetitions):
            adj, t = generate_ws(N2, K2, p, np.random.default_rng([SEED, i, r, 1]))
            A = to_matrix(adj)
            G = to_networkx(adj)
            ts.append(t)
            cs.append(clustering(A))
            if nx.is_connected(G):
                conn += 1
                ds.append(mean_distance(A, np.arange(N2)))
        print(f"{p:>6}{np.mean(ts):>9.1f}{np.mean(ds):>9.3f} ± {np.std(ds):.3f}"
              f"{np.mean(cs):>9.3f} ± {np.std(cs):.3f}{conn / repetitions:>11.3f}")


if __name__ == "__main__":
    exercise_1()
    exercise_2()
