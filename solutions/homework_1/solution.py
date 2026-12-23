#!/usr/bin/env python3
"""
GRAPHS AND NETWORKS: Homework 1, Exercise 1
===========================================
Erdős–Rényi (ER) random networks G(n, p) with n = 50 nodes.

Based on the course slides "07-Redes-Aleatorias.pdf":
construction (slide 15), mean number of edges (20), mean degree and degree
distribution (22, 34), mean path length (25), clustering (28) and the
topological regimes (38–42), with critical probability p_c = 1/n:

    Subcritical   : <k> < 1       and  p < 1/n
    Critical      : <k> = 1       and  p = 1/n
    Supercritical : <k> > 1       and  1/n < p < ln(n)/n
    Connected     : <k> > ln(n)   and  p > ln(n)/n

Run:  python solution.py
Saves the figures in docs/figures/en/homework_1/ and prints the numeric report.
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.stats import binom, poisson

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "docs" / "figures"))
import theme  # noqa: E402

N = 50
SEED = 42
FIG_DIR = theme.FIGURES / "en" / "homework_1"

#   p_c = 1/n = 0.02 ;  ln(n)/n ≈ 0.0782 ;  ln(50) ≈ 3.912
REGIMES = [
    {"name": name, "p": p, "color": theme.REGIME_COLORS[name]}
    for name, p in [("Subcritical", 0.01), ("Critical", 0.02),
                    ("Supercritical", 0.05), ("Connected", 0.12)]
]


def generate_gnp(n: int, p: float, rng: np.random.Generator) -> nx.Graph:
    """Slide 15: start with n isolated nodes; link each pair with probability p."""
    G = nx.Graph()
    G.add_nodes_from(range(n))
    for u in range(n):
        for v in range(u + 1, n):
            if rng.random() <= p:
                G.add_edge(u, v)
    return G


def mean_degree(n: int, p: float) -> float:
    return p * (n - 1)


def classify_regime(n: int, p: float) -> str:
    k, p_c, p_conn = mean_degree(n, p), 1 / n, math.log(n) / n
    if abs(k - 1.0) < 0.1 or abs(p - p_c) < 1e-9:
        return "Critical"
    if k < 1 and p < p_c:
        return "Subcritical"
    if k > math.log(n) and p > p_conn:
        return "Connected"
    if k > 1 and p_c < p < p_conn:
        return "Supercritical"
    return "Undetermined"


def giant_size_theory(n: int, p: float) -> str:
    """Theoretical order N_G of the largest component (slides 39–42)."""
    regime = classify_regime(n, p)
    if regime == "Subcritical":
        return f"N_G ≈ ln(n) = {math.log(n):.1f}"
    if regime == "Critical":
        return f"N_G ≈ n^(2/3) = {n ** (2 / 3):.1f}"
    if regime == "Connected":
        return f"N_G = n = {n}"
    return f"N_G ≈ (p - p_c)·n = {(p - 1 / n) * n:.1f} (only valid near <k> = 1)"


@dataclass
class Analysis:
    name: str
    p: float
    k_theory: float
    k_empirical: float
    m: int
    m_theory: float
    density: float
    n_components: int
    giant_size: int
    connected: bool
    cc_empirical: float
    cc_theory: float
    d_empirical: float
    d_theory: float


def analyse(G: nx.Graph, name: str, p: float) -> Analysis:
    n, m = G.number_of_nodes(), G.number_of_edges()
    components = sorted(nx.connected_components(G), key=len, reverse=True)
    giant = G.subgraph(components[0])
    # distances are infinite between components, so use the largest one
    d_emp = nx.average_shortest_path_length(giant) if len(giant) > 1 else math.nan
    k = mean_degree(n, p)
    return Analysis(
        name=name, p=p, k_theory=k,
        k_empirical=float(np.mean([d for _, d in G.degree()])),
        m=m, m_theory=n * (n - 1) / 2 * p, density=nx.density(G),
        n_components=len(components), giant_size=len(giant),
        connected=nx.is_connected(G),
        cc_empirical=nx.average_clustering(G), cc_theory=p,
        d_empirical=d_emp,
        d_theory=math.log(n) / math.log(k) if k > 1 else math.nan)


# ---------------------------------------------------------------- figures
SLUGS = ["subcritical", "critical", "supercritical", "connected"]


def plot_networks(results) -> list[str]:
    names = []
    for i, ((G, a, reg), slug) in enumerate(zip(results, SLUGS), start=1):
        fig, ax = theme.network_figure(
            f"{a.name}  (p = {a.p})",
            f"⟨k⟩ = {a.k_theory:.2f} · m = {a.m} · components: {a.n_components} · "
            f"largest: {a.giant_size}/{N}")
        pos = nx.spring_layout(G, seed=SEED, k=0.9)
        giant = max(nx.connected_components(G), key=len)
        theme.draw_edges(G, pos, ax)
        nx.draw_networkx_nodes(
            G, pos, ax=ax, node_size=80, edgecolors="white", linewidths=0.5,
            node_color=[reg["color"] if v in giant else theme.OUTLINE for v in G])
        names.append(theme.save(fig, FIG_DIR, f"networks/0{i}_network_{slug}.png"))
    return names


def plot_degrees(results) -> list[str]:
    names = []
    for i, ((G, a, reg), slug) in enumerate(zip(results, SLUGS), start=5):
        degrees = np.array([d for _, d in G.degree()])
        ks = np.arange(0, max(int(degrees.max()), int(a.k_theory) + 6, 6) + 1)
        fig, ax = plt.subplots(figsize=(6.4, 4.4))
        ax.bar(ks, [(degrees == k).mean() for k in ks], color=reg["color"],
               alpha=0.55, label="sampled network")
        ax.plot(ks, binom.pmf(ks, N - 1, a.p), "o-", color=theme.LINE, ms=4, lw=1.4,
                label=f"Bin({N - 1}, {a.p})")
        ax.plot(ks, poisson.pmf(ks, a.k_theory), "s--", color=theme.ORANGE, ms=4,
                lw=1.2, label=f"Poisson({a.k_theory:.2f})")
        theme.apply_theme(ax, f"Degrees: {a.name.lower()}", "degree k",
                          "P[δ(v) = k]", "y")
        names.append(theme.save(fig, FIG_DIR, f"bar_charts/0{i}_degrees_{slug}.png"))
    return names


def plot_phase_transition(n: int, results) -> str:
    rng = np.random.default_rng(SEED)
    ks = np.linspace(0.0, 8.0, 60)
    fractions = []
    for k in ks:
        values = []
        for _ in range(30):
            G = nx.gnp_random_graph(n, k / (n - 1), seed=int(rng.integers(1e9)))
            values.append(len(max(nx.connected_components(G), key=len)) / n)
        fractions.append(np.mean(values))

    fig, ax = plt.subplots(figsize=(10, 5.6))
    bands = [(0, 1, theme.PURPLE, "Subcritical"),
             (1, math.log(n), theme.BLUE, "Supercritical"),
             (math.log(n), 8, theme.GREEN, "Connected")]
    for x0, x1, color, text in bands:
        ax.axvspan(x0, x1, color=color, alpha=0.07)
        ax.text((x0 + x1) / 2, 1.04, text, ha="center", color=color)
    ax.plot(ks, fractions, color=theme.LINE, lw=2, label="mean of 30 networks")
    ax.axvline(1, color=theme.YELLOW, ls="--", label="⟨k⟩ = 1 (critical)")
    ax.axvline(math.log(n), color=theme.GREEN, ls="--",
               label=f"⟨k⟩ = ln n = {math.log(n):.2f}")
    for _, a, reg in results:
        ax.scatter([a.k_theory], [a.giant_size / n], s=80, color=reg["color"],
                   edgecolors=theme.LINE, zorder=5, label=f"{a.name} (p = {a.p})")
    ax.set_ylim(-0.02, 1.1)
    theme.apply_theme(ax, f"Phase transition of G(n,p), n = {n}",
                      "mean degree ⟨k⟩ = p(n−1)", "fraction in largest component")
    return theme.save(fig, FIG_DIR, "line_charts/09_phase_transition.png")


# ---------------------------------------------------------------- report
def fmt(x: float) -> str:
    return "-" if math.isnan(x) else f"{x:.2f}"


def print_report(analyses: list[Analysis], n: int) -> None:
    print("=" * 78)
    print(f"  Homework 1: Erdős–Rényi G(n,p), n = {n}")
    print(f"  Thresholds:  p_c = {1 / n:.4f}   ln(n)/n = {math.log(n) / n:.4f}   "
          f"ln(n) = {math.log(n):.4f}")
    print("=" * 78)
    for a in analyses:
        print(f"\n{a.name.upper()}  (p = {a.p})  ->  {classify_regime(n, a.p)}")
        print(f"  <k> = {a.k_theory:.3f} (sampled {a.k_empirical:.3f})   "
              f"<m> = {a.m_theory:.1f} (sampled {a.m})   density = {a.density:.4f}")
        print(f"  components: {a.n_components}   largest: {a.giant_size}/{n}   "
              f"connected: {'yes' if a.connected else 'no'}")
        print(f"  theory: {giant_size_theory(n, a.p)}")
        print(f"  mean path length (largest): {fmt(a.d_empirical)}   "
              f"ln(n)/ln<k>: {fmt(a.d_theory)}")
        print(f"  clustering: {a.cc_empirical:.4f}   theory p = {a.cc_theory:.4f}")
    print("\n" + "=" * 78 + "\n  SUMMARY")
    print(f"{'Regime':<15}{'p':>7}{'<k>':>7}{'m':>6}{'comp':>6}{'giant':>7}"
          f"{'d_emp':>8}{'d_th':>8}{'cc_emp':>8}{'cc_th':>8}")
    for a in analyses:
        print(f"{a.name:<15}{a.p:>7}{a.k_theory:>7.2f}{a.m:>6}{a.n_components:>6}"
              f"{a.giant_size:>7}{fmt(a.d_empirical):>8}{fmt(a.d_theory):>8}"
              f"{a.cc_empirical:>8.3f}{a.cc_theory:>8.3f}")


def print_averages(n: int, repetitions: int = 1000) -> None:
    """A single 50-node network varies a lot, so average many of them."""
    print(f"\n  MEANS OVER {repetitions} NETWORKS (± standard deviation)")
    print(f"{'Regime':<15}{'largest':>16}{'P(conn.)':>11}{'d (largest)':>16}{'cc':>17}")
    for i, reg in enumerate(REGIMES):
        giant, conn, dist, cc = [], [], [], []
        for r in range(repetitions):
            G = nx.gnp_random_graph(n, reg["p"], seed=100_000 * (i + 1) + r)
            H = G.subgraph(max(nx.connected_components(G), key=len))
            giant.append(len(H))
            conn.append(len(H) == n)
            if len(H) > 1:
                dist.append(nx.average_shortest_path_length(H))
            cc.append(nx.average_clustering(G))
        print(f"{reg['name']:<15}{np.mean(giant):>9.1f} ± {np.std(giant):<4.1f}"
              f"{np.mean(conn):>11.3f}{np.mean(dist):>9.2f} ± {np.std(dist):<4.2f}"
              f"{np.mean(cc):>10.3f} ± {np.std(cc):<5.3f}")


def main() -> None:
    results = []
    for i, reg in enumerate(REGIMES):
        G = generate_gnp(N, reg["p"], np.random.default_rng(SEED + i))
        results.append((G, analyse(G, reg["name"], reg["p"]), reg))
    print_report([a for _, a, _ in results], N)
    print_averages(N)
    print("\nFigures saved in", FIG_DIR)
    for name in (plot_networks(results) + plot_degrees(results)
                 + [plot_phase_transition(N, results)]):
        print("  •", name)


if __name__ == "__main__":
    main()
