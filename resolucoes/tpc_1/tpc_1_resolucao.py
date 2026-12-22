#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GRAFOS E REDES — Mestrado em Matemática Aplicada para a Indústria (ISEL)
=======================================================================
Trabalho para Casa nº 1 — Exercício 1
Redes aleatórias G(n, p) de Erdős–Rényi (ER), com n = 50 nós.

Resolução em Python, seguindo o slide da UC "07-Redes_aleatorias.pdf":

    • Construção de G(n, p) ............. Passo 1–3, slide 15
    • Nº de ligações / tamanho médio ... <m> = N·p,  N = C(n,2)   (slide 20)
    • Grau médio dos nós ............... <k> = p·(n-1)            (slide 22)
    • Distribuição dos graus .......... Bin(n-1, p)  ~  Poisson(<k>)  (slides 22, 34)
    • Comprimento médio de caminhos ... d ≈ ln(n) / ln<k>        (slide 25)
    • Coef. de aglomeração (clustering) cc(G) = p ≈ <k>/n        (slide 28)
    • Regimes topológicos / de fases .. subcrítico, crítico,
      supercrítico, conexo ............ slides 38–42

Limiares (slides 39–42), com p_c = 1/n a probabilidade crítica:

    Subcrítico   : <k> < 1          e  p < 1/n
    Crítico      : <k> = 1          e  p = 1/n
    Supercrítico : <k> > 1          e  1/n < p < ln(n)/n
    Conexo       : <k> > ln(n)      e  p > ln(n)/n

Execução:
    python tpc_1_resolucao.py
Gera os gráficos em  figuras/  e imprime o relatório numérico na consola.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # backend não-interativo (guardar figuras sem janela)

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.stats import binom, poisson

# --------------------------------------------------------------------------- #
# Configuração
# --------------------------------------------------------------------------- #
N = 50                     # ordem da rede (nº de nós) — fixado no enunciado
SEED = 42                  # semente p/ reprodutibilidade (figuras == relatório)
FIG_DIR = Path(__file__).resolve().parent / "figuras"

# Cada regime é caracterizado por uma probabilidade de ligação p.
# Os valores foram escolhidos para que <k> = p·(n-1) caia claramente em cada
# fase (ver justificação em classificar_regime / relatório).
#   p_c = 1/n = 0.02 ;  ln(n)/n = ln(50)/50 ≈ 0.0782 ;  ln(50) ≈ 3.912
REGIMES = [
    {"nome": "Subcrítico",  "p": 0.01, "cor": "#6c757d"},   # <k> = 0.49
    {"nome": "Crítico",     "p": 0.02, "cor": "#e8590c"},   # <k> = 0.98 ≈ 1
    {"nome": "Supercrítico", "p": 0.05, "cor": "#1c7ed6"},  # <k> = 2.45
    {"nome": "Conexo",      "p": 0.12, "cor": "#2f9e44"},   # <k> = 5.88 > ln(50)
]


# --------------------------------------------------------------------------- #
# 1 — Construção da rede aleatória G(n, p)  (Passo 1–3, slide 15)
# --------------------------------------------------------------------------- #
def gerar_gnp(n: int, p: float, rng: np.random.Generator) -> nx.Graph:
    """Constrói uma rede aleatória G(n,p) de ER segundo o algoritmo do slide 15.

    Passo 1: começar com n nós isolados.
    Passo 2: para cada par de nós (u, v), gerar r ~ U(0,1); se r <= p, ligar.
    Passo 3: repetir para os C(n,2) = n(n-1)/2 pares.

    (Equivale a nx.gnp_random_graph, mas implementado à mão para espelhar a
    matéria. Cada aresta é incluída de forma independente com probabilidade p.)
    """
    G = nx.Graph()
    G.add_nodes_from(range(n))                      # Passo 1
    for u in range(n):                              # Passo 3: todos os pares u<v
        for v in range(u + 1, n):
            if rng.random() <= p:                   # Passo 2: moeda com viés p
                G.add_edge(u, v)
    return G


# --------------------------------------------------------------------------- #
# 2 — Grandezas teóricas e limiares de fase
# --------------------------------------------------------------------------- #
def limiares(n: int) -> dict:
    """Probabilidade crítica p_c, limiar de conexão e ln(n)."""
    return {
        "p_c": 1.0 / n,              # slide 39
        "p_conexo": math.log(n) / n,  # slide 42
        "ln_n": math.log(n),
    }


def grau_medio_teorico(n: int, p: float) -> float:
    """<k> = p·(n-1)  (slide 22)."""
    return p * (n - 1)


def classificar_regime(n: int, p: float) -> str:
    """Classifica o regime topológico a partir de <k> e p (slides 38–42)."""
    k = grau_medio_teorico(n, p)
    lim = limiares(n)
    # tolerância para o ponto crítico <k> ≈ 1  (p ≈ 1/n)
    if abs(k - 1.0) < 0.1 or abs(p - lim["p_c"]) < 1e-9:
        return "Crítico"
    if k < 1 and p < lim["p_c"]:
        return "Subcrítico"
    if k > lim["ln_n"] and p > lim["p_conexo"]:
        return "Conexo"
    if k > 1 and lim["p_c"] < p < lim["p_conexo"]:
        return "Supercrítico"
    return "Indeterminado"


def ordem_cluster_gigante_teorica(n: int, p: float) -> str:
    """Estimativa teórica da ordem N_G do maior aglomerado (slides 39–42)."""
    k = grau_medio_teorico(n, p)
    lim = limiares(n)
    if k < 1 and p < lim["p_c"]:
        return f"N_G ≈ ln(n) = {math.log(n):.1f}"
    if abs(k - 1.0) < 0.1:
        return f"N_G ≈ n^(2/3) = {n ** (2 / 3):.1f}"
    if k > lim["ln_n"] and p > lim["p_conexo"]:
        return f"N_G = n = {n}"
    # supercrítico: estimativa válida só numa vizinhança de <k>=1 (slide 41)
    return (f"N_G ≈ (p - p_c)·n = {(p - lim['p_c']) * n:.1f} "
            f"(estimativa só válida perto de ⟨k⟩=1; longe disso subestima)")


# --------------------------------------------------------------------------- #
# 3 — Análise empírica de uma realização de G(n, p)
# --------------------------------------------------------------------------- #
@dataclass
class Analise:
    nome: str
    p: float
    k_teorico: float
    k_empirico: float
    m: int
    m_teorico: float
    densidade: float
    n_componentes: int
    ordem_gigante: int
    conexo: bool
    cc_empirico: float
    cc_teorico: float
    d_empirico_gigante: float
    d_teorico: float


def analisar(G: nx.Graph, nome: str, p: float) -> Analise:
    """Calcula todas as medidas pedidas nas alíneas 2a–2d para a rede G."""
    n = G.number_of_nodes()
    m = G.number_of_edges()
    graus = np.array([d for _, d in G.degree()])

    # componentes conexas e maior aglomerado (componente gigante)
    componentes = sorted(nx.connected_components(G), key=len, reverse=True)
    gigante_nos = componentes[0]
    G_gig = G.subgraph(gigante_nos)

    # comprimento médio de caminhos: só faz sentido na componente gigante
    # (numa rede desconexa a distância entre componentes é infinita)
    if G_gig.number_of_nodes() > 1:
        d_emp = nx.average_shortest_path_length(G_gig)
    else:
        d_emp = float("nan")

    # estimativa teórica (slide 25): d ≈ ln(n)/ln<k>, válida p/ <k> > 1
    k_teo = grau_medio_teorico(n, p)
    d_teo = math.log(n) / math.log(k_teo) if k_teo > 1 else float("nan")

    return Analise(
        nome=nome,
        p=p,
        k_teorico=k_teo,
        k_empirico=float(graus.mean()),
        m=m,
        m_teorico=(n * (n - 1) / 2) * p,                    # <m> = N·p (slide 20)
        densidade=nx.density(G),
        n_componentes=len(componentes),
        ordem_gigante=len(gigante_nos),
        conexo=nx.is_connected(G),
        cc_empirico=nx.average_clustering(G),
        cc_teorico=p,                                       # cc(G) = p (slide 28)
        d_empirico_gigante=d_emp,
        d_teorico=d_teo,
    )


# --------------------------------------------------------------------------- #
# 4 — Gráficos
# --------------------------------------------------------------------------- #
def plot_distribuicoes_graus(resultados: list[tuple[nx.Graph, Analise, dict]]) -> Path:
    """2b — distribuição dos graus: histograma empírico + Bin(n-1,p) + Poisson(<k>)."""
    fig, axs = plt.subplots(2, 2, figsize=(12, 9))
    for ax, (G, a, reg) in zip(axs.ravel(), resultados):
        n = G.number_of_nodes()
        graus = np.array([d for _, d in G.degree()])
        kmax = max(int(graus.max()), int(a.k_teorico) + 8, 6)
        ks = np.arange(0, kmax + 1)

        # empírico (frequência relativa = P(grau = k))
        ax.hist(
            graus, bins=np.arange(-0.5, kmax + 1.5, 1),
            density=True, color=reg["cor"], alpha=0.55,
            edgecolor="white", label="Empírico (realização)",
        )
        # teórico: binomial exata  Bin(n-1, p)
        ax.plot(ks, binom.pmf(ks, n - 1, a.p), "o-", color="#862e9c",
                lw=1.6, ms=4, label=f"Binomial Bin({n-1}, {a.p})")
        # aproximação de Poisson com parâmetro <k>
        ax.plot(ks, poisson.pmf(ks, a.k_teorico), "s--", color="#0c8599",
                lw=1.4, ms=4, label=f"Poisson(⟨k⟩={a.k_teorico:.2f})")

        ax.axvline(a.k_teorico, color="black", ls=":", lw=1,
                   label=f"⟨k⟩ = {a.k_teorico:.2f}")
        ax.set_title(f"{a.nome}  —  p = {a.p}", fontsize=12, fontweight="bold")
        ax.set_xlabel("grau  k")
        ax.set_ylabel("P(δ(v) = k)")
        ax.legend(fontsize=8)
        ax.grid(alpha=0.25)

    fig.suptitle(
        f"Distribuição dos graus de G(n,p) de Erdős–Rényi  (n = {N})",
        fontsize=14, fontweight="bold",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    out = FIG_DIR / "distribuicao_graus.png"
    fig.savefig(out, dpi=140)
    plt.close(fig)
    return out


def plot_redes(resultados: list[tuple[nx.Graph, Analise, dict]]) -> Path:
    """2a — visualização das 4 redes; a componente gigante aparece destacada."""
    fig, axs = plt.subplots(2, 2, figsize=(12, 11))
    for ax, (G, a, reg) in zip(axs.ravel(), resultados):
        pos = nx.spring_layout(G, seed=SEED, k=0.9)
        gigante = max(nx.connected_components(G), key=len)
        cores = [reg["cor"] if v in gigante else "#ced4da" for v in G.nodes()]
        nx.draw_networkx_edges(G, pos, ax=ax, alpha=0.4, width=0.8)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=cores,
                               node_size=90, edgecolors="white", linewidths=0.5)
        ax.set_title(
            f"{a.nome}  (p = {a.p},  ⟨k⟩ = {a.k_teorico:.2f})\n"
            f"m = {a.m} ligações · {a.n_componentes} componentes · "
            f"maior = {a.ordem_gigante}/{N} nós",
            fontsize=10.5, fontweight="bold",
        )
        ax.axis("off")

    fig.suptitle(
        f"Redes aleatórias G(n,p) de Erdős–Rényi nos 4 regimes  (n = {N})",
        fontsize=14, fontweight="bold",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    out = FIG_DIR / "redes.png"
    fig.savefig(out, dpi=140)
    plt.close(fig)
    return out


def plot_transicao_fase(
    n: int, resultados: list[tuple[nx.Graph, Analise, dict]]
) -> Path:
    """Curva da transição de fases: fração do maior cluster N_G/n vs ⟨k⟩.

    Reproduz a figura dos slides 38–42 e situa os 4 regimes escolhidos.
    """
    rng = np.random.default_rng(SEED)
    ks = np.linspace(0.0, 8.0, 60)
    fracoes = []
    for k in ks:
        p = k / (n - 1)
        # média sobre várias realizações para suavizar a curva
        vals = []
        for _ in range(30):
            G = nx.gnp_random_graph(n, p, seed=int(rng.integers(1e9)))
            vals.append(len(max(nx.connected_components(G), key=len)) / n)
        fracoes.append(np.mean(vals))

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(ks, fracoes, "-", color="#364fc7", lw=2.2,
            label="N_G / n  (média de 30 realizações)")
    ax.axvline(1, color="#e8590c", ls="--", lw=1.4,
               label="⟨k⟩ = 1  (ponto crítico, p_c = 1/n)")
    ax.axvline(math.log(n), color="#2f9e44", ls="--", lw=1.4,
               label=f"⟨k⟩ = ln(n) = {math.log(n):.2f}  (limiar de conexão)")

    # bandas de fase
    ax.axvspan(0, 1, color="#6c757d", alpha=0.10)
    ax.axvspan(1, math.log(n), color="#fab005", alpha=0.12)
    ax.axvspan(math.log(n), 8, color="#2f9e44", alpha=0.10)
    ax.text(0.5, 0.92, "Subcrítico", ha="center", color="#495057")
    ax.text((1 + math.log(n)) / 2, 0.92, "Supercrítico", ha="center", color="#b08900")
    ax.text((math.log(n) + 8) / 2, 0.92, "Conexo", ha="center", color="#2b8a3e")

    # os 4 pontos escolhidos no TPC
    # (as mesmas realizações do relatório e das outras figuras)
    for _, a, reg in resultados:
        k, p = a.k_teorico, a.p
        frac = a.ordem_gigante / n
        ax.scatter([k], [frac], s=90, color=reg["cor"], zorder=5,
                   edgecolors="black", linewidths=0.8)
        ax.annotate(f"{reg['nome']}\n(p={p})", (k, frac),
                    textcoords="offset points", xytext=(8, -20), fontsize=8)

    ax.set_xlabel("grau médio  ⟨k⟩ = p·(n-1)")
    ax.set_ylabel("fração de nós no maior aglomerado,  N_G / n")
    ax.set_title(
        f"Transição topológica (de fases) de G(n,p) de ER  (n = {n})",
        fontsize=13, fontweight="bold",
    )
    ax.set_ylim(-0.02, 1.02)
    ax.legend(loc="center right", fontsize=9)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    out = FIG_DIR / "transicao_fase.png"
    fig.savefig(out, dpi=140)
    plt.close(fig)
    return out


# --------------------------------------------------------------------------- #
# 5 — Relatório na consola
# --------------------------------------------------------------------------- #
def imprimir_relatorio(analises: list[Analise], n: int) -> None:
    lim = limiares(n)
    print("=" * 78)
    print(f"  TPC 1 — Redes aleatórias G(n,p) de Erdős–Rényi   |   n = {n}")
    print("=" * 78)
    print(f"  Limiares:  p_c = 1/n = {lim['p_c']:.4f}   |   "
          f"ln(n)/n = {lim['p_conexo']:.4f}   |   ln(n) = {lim['ln_n']:.4f}")
    print(f"  Nº total de pares de nós:  N = C({n},2) = {n*(n-1)//2}")
    print("=" * 78)

    for a in analises:
        print(f"\n▶ REGIME {a.nome.upper()}   (p = {a.p})")
        print("-" * 70)
        print("  2a) Caracterização do regime")
        print(f"      <k> = p·(n-1) = {a.k_teorico:.3f}   "
              f"(empírico: {a.k_empirico:.3f})")
        print(f"      classificação -> {classificar_regime(n, a.p)}")
        print(f"      <m> = N·p = {a.m_teorico:.1f}  ligações esperadas  "
              f"(realização: m = {a.m})")
        print(f"      densidade ρ = 2m/(n(n-1)) = {a.densidade:.4f}")
        print(f"      componentes conexas: {a.n_componentes}  |  "
              f"maior aglomerado: {a.ordem_gigante}/{n} nós  |  "
              f"conexa? {'SIM' if a.conexo else 'não'}")
        print(f"      estimativa teórica: {ordem_cluster_gigante_teorica(n, a.p)}")
        print(f"  2b) Distribuição dos graus  ->  Bin(n-1, p); "
              f"aprox. Poisson(<k>)  (ver figura)")
        print("  2c) Comprimento médio de caminhos")
        if math.isnan(a.d_empirico_gigante):
            print("      empírico (componente gigante): — (gigante trivial)")
        else:
            print(f"      empírico (componente gigante): d = {a.d_empirico_gigante:.3f}")
        if math.isnan(a.d_teorico):
            print("      teórico ln(n)/ln<k>: não aplicável (<k> <= 1)")
        else:
            print(f"      teórico   ln(n)/ln<k> = {a.d_teorico:.3f}")
        print("  2d) Coeficiente de aglomeração (clustering)")
        print(f"      empírico: cc = {a.cc_empirico:.4f}   |   "
              f"teórico cc = p = {a.cc_teorico:.4f}   (≈ <k>/n = {a.k_teorico/n:.4f})")

    # tabela-resumo
    print("\n" + "=" * 78)
    print("  RESUMO")
    print("=" * 78)
    cab = f"{'Regime':<13}{'p':>7}{'<k>':>7}{'m':>6}{'comp':>6}" \
          f"{'gig.':>6}{'d_emp':>8}{'d_teo':>8}{'cc_emp':>8}{'cc_teo':>8}"
    print(cab)
    print("-" * 78)
    for a in analises:
        d_emp = "—" if math.isnan(a.d_empirico_gigante) else f"{a.d_empirico_gigante:.2f}"
        d_teo = "—" if math.isnan(a.d_teorico) else f"{a.d_teorico:.2f}"
        print(f"{a.nome:<13}{a.p:>7}{a.k_teorico:>7.2f}{a.m:>6}"
              f"{a.n_componentes:>6}{a.ordem_gigante:>6}"
              f"{d_emp:>8}{d_teo:>8}{a.cc_empirico:>8.3f}{a.cc_teorico:>8.3f}")
    print("=" * 78)


# --------------------------------------------------------------------------- #
# 6 — Robustez: médias sobre muitas realizações
# --------------------------------------------------------------------------- #
def imprimir_medias(n: int, repeticoes: int = 1000) -> None:
    """Uma única rede de 50 nós flutua muito; aqui faz-se a média de várias."""
    print(f"\n  MÉDIAS DE {repeticoes} REALIZAÇÕES (± desvio-padrão)")
    print("-" * 78)
    print(f"{'Regime':<13}{'maior aglom.':>16}{'P(conexa)':>11}"
          f"{'d (gigante)':>16}{'cc':>17}")
    for i, reg in enumerate(REGIMES):
        gig, con, dist, cc = [], [], [], []
        for r in range(repeticoes):
            G = nx.gnp_random_graph(n, reg["p"], seed=100_000 * (i + 1) + r)
            H = G.subgraph(max(nx.connected_components(G), key=len))
            gig.append(len(H))
            con.append(len(H) == n)
            if len(H) > 1:
                dist.append(nx.average_shortest_path_length(H))
            cc.append(nx.average_clustering(G))
        print(f"{reg['nome']:<13}{np.mean(gig):>9.1f} ± {np.std(gig):<4.1f}"
              f"{np.mean(con):>11.3f}{np.mean(dist):>9.2f} ± {np.std(dist):<4.2f}"
              f"{np.mean(cc):>10.3f} ± {np.std(cc):<5.3f}")


# --------------------------------------------------------------------------- #
# 7 — Programa principal
# --------------------------------------------------------------------------- #
def main() -> None:
    FIG_DIR.mkdir(exist_ok=True)

    resultados = []
    analises = []
    for i, reg in enumerate(REGIMES):
        # semente própria por regime (reprodutível e independente)
        rng_reg = np.random.default_rng(SEED + i)
        G = gerar_gnp(N, reg["p"], rng_reg)
        a = analisar(G, reg["nome"], reg["p"])
        resultados.append((G, a, reg))
        analises.append(a)

    imprimir_relatorio(analises, N)
    imprimir_medias(N)

    print("\nA gerar figuras em:", FIG_DIR)
    print("  •", plot_redes(resultados).name)
    print("  •", plot_distribuicoes_graus(resultados).name)
    print("  •", plot_transicao_fase(N, resultados).name)
    print("\nConcluído.")


if __name__ == "__main__":
    main()
