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
import sys
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # backend não-interativo (guardar figuras sem janela)

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from scipy.stats import binom, poisson

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import tema  # noqa: E402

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
    {"nome": "Subcrítico",  "p": 0.01, "cor": tema.CORES_REGIMES["Subcrítico"]},   # <k> = 0.49
    {"nome": "Crítico",     "p": 0.02, "cor": tema.CORES_REGIMES["Crítico"]},   # <k> = 0.98 ≈ 1
    {"nome": "Supercrítico", "p": 0.05, "cor": tema.CORES_REGIMES["Supercrítico"]},  # <k> = 2.45
    {"nome": "Conexo",      "p": 0.12, "cor": tema.CORES_REGIMES["Conexo"]},   # <k> = 5.88 > ln(50)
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
# 4 — Gráficos (tema comum em tema.py)
# --------------------------------------------------------------------------- #
SIGLAS = ["subcritico", "critico", "supercritico", "conexo"]


def plot_redes(resultados) -> list[str]:
    """2a — uma figura por regime; o maior aglomerado aparece destacado."""
    nomes = []
    for i, ((G, a, reg), sigla) in enumerate(zip(resultados, SIGLAS), start=1):
        fig, ax = tema.figura_rede(
            f"{a.nome}  (p = {a.p})",
            f"⟨k⟩ = {a.k_teorico:.2f} · m = {a.m} · componentes: {a.n_componentes} · "
            f"maior: {a.ordem_gigante}/{N}")
        pos = nx.spring_layout(G, seed=SEED, k=0.9)
        gigante = max(nx.connected_components(G), key=len)
        tema.arestas(G, pos, ax)
        nx.draw_networkx_nodes(
            G, pos, ax=ax, node_size=80, edgecolors="white", linewidths=0.5,
            node_color=[reg["cor"] if v in gigante else tema.CONTORNO for v in G])
        nomes.append(tema.guardar(fig, FIG_DIR, f"redes/0{i}_rede_{sigla}.png"))
    return nomes


def plot_distribuicoes_graus(resultados) -> list[str]:
    """2b — frequências empíricas, Bin(n-1, p) e Poisson(<k>), por regime."""
    nomes = []
    for i, ((G, a, reg), sigla) in enumerate(zip(resultados, SIGLAS), start=5):
        graus = np.array([d for _, d in G.degree()])
        ks = np.arange(0, max(int(graus.max()), int(a.k_teorico) + 6, 6) + 1)
        fig, ax = plt.subplots(figsize=(6.4, 4.4))
        ax.bar(ks, [(graus == k).mean() for k in ks], color=reg["cor"], alpha=0.55,
               label="rede obtida")
        ax.plot(ks, binom.pmf(ks, N - 1, a.p), "o-", color=tema.TEXTO, ms=4, lw=1.4,
                label=f"Bin({N - 1}, {a.p})")
        ax.plot(ks, poisson.pmf(ks, a.k_teorico), "s--", color=tema.LARANJA, ms=4,
                lw=1.2, label=f"Poisson({a.k_teorico:.2f})")
        tema.aplicar_tema(ax, f"Graus: {a.nome.lower()}", "grau k", "P[δ(v) = k]", "y")
        nomes.append(tema.guardar(fig, FIG_DIR, f"bar_charts/0{i}_graus_{sigla}.png"))
    return nomes


def plot_transicao_fase(n: int, resultados) -> str:
    """Fração do maior aglomerado em função de <k> (slides 38–42)."""
    rng = np.random.default_rng(SEED)
    ks = np.linspace(0.0, 8.0, 60)
    fracoes = []
    for k in ks:
        vals = []
        for _ in range(30):
            G = nx.gnp_random_graph(n, k / (n - 1), seed=int(rng.integers(1e9)))
            vals.append(len(max(nx.connected_components(G), key=len)) / n)
        fracoes.append(np.mean(vals))

    fig, ax = plt.subplots(figsize=(10, 5.6))
    faixas = [(0, 1, tema.ROXO, "Subcrítico"),
              (1, math.log(n), tema.AZUL, "Supercrítico"),
              (math.log(n), 8, tema.VERDE, "Conexo")]
    for x0, x1, cor, texto in faixas:
        ax.axvspan(x0, x1, color=cor, alpha=0.07)
        ax.text((x0 + x1) / 2, 1.04, texto, ha="center", color=cor)
    ax.plot(ks, fracoes, color=tema.TEXTO, lw=2, label="média de 30 redes")
    ax.axvline(1, color=tema.AMARELO, ls="--", label="⟨k⟩ = 1 (crítico)")
    ax.axvline(math.log(n), color=tema.VERDE, ls="--",
               label=f"⟨k⟩ = ln n = {math.log(n):.2f}")
    for _, a, reg in resultados:
        ax.scatter([a.k_teorico], [a.ordem_gigante / n], s=80, color=reg["cor"],
                   edgecolors=tema.TEXTO, zorder=5,
                   label=f"{a.nome} (p = {a.p})")
    ax.set_ylim(-0.02, 1.1)
    tema.aplicar_tema(ax, f"Transição de fases de G(n,p), n = {n}",
                      "grau médio ⟨k⟩ = p(n−1)", "fração no maior aglomerado")
    return tema.guardar(fig, FIG_DIR, "line_charts/09_transicao_de_fases.png")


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
    for nome in (plot_redes(resultados) + plot_distribuicoes_graus(resultados)
                 + [plot_transicao_fase(N, resultados)]):
        print("  •", nome)
    print("\nConcluído.")


if __name__ == "__main__":
    main()
