# GN - Graphs and Networks

<p align="center">
  <img src="docs/logo/logo_isel.png" alt="ISEL logo" width="100%">
</p>

---

**Institution:** [Instituto Politécnico de Lisboa](https://www.ipl.pt/)  
**School:** [ISEL - Instituto Superior de Engenharia de Lisboa](https://www.isel.pt/)  
**Repository:** [GR-TPCS](https://github.com/Ninjaok/GR-TPCS)  
**Degree:** [MSc in Applied Mathematics for Industry](https://www.isel.pt/curso/mestrado/mestrado-em-matematica-aplicada-para-industria)  
**Course:** [Graphs and Networks (Grafos e Redes)](https://www.isel.pt/mmai/grafos-e-redes)  
**Lecturers:** J. Leonel Rocha and Sónia Carvalho  

---

<p align="center">
  <b>English</b><img src="docs/logo/spacer.png" alt="" width="15%" height="1"><a href="README.pt.md">Portuguese</a>
</p>

## Contents

1. [Author](#author)
2. [Keywords](#keywords)
3. [Description](#description)
4. [How to Run](#how-to-run)
5. [Goal](#goal)
   - [Course syllabus](#course-syllabus)
   - [Repository structure](#repository-structure)
6. [Assignments and solutions](#assignments-and-solutions)
7. [Homework 1: Erdős–Rényi networks](#homework-1-erdősrényi-networks)
8. [Homework 2: Watts–Strogatz networks](#homework-2-wattsstrogatz-networks)
9. [Homework 3: scale-free networks](#homework-3-scale-free-networks)
10. [Conclusion](#conclusion)
11. [References](#references)
12. [License](#license)

## Author

- [Luan Ribeiro](https://github.com/Ninjaok) - 54993

## Keywords

Random Graphs; Erdős–Rényi; Watts–Strogatz; Small World; Barabási–Albert; Scale-Free Networks; Preferential Attachment; Degree Distribution; Clustering Coefficient; Average Path Length.

## Description

This repository contains the assignments and solutions of the three homework sets (TPC) of Graphs and Networks. Each solution has a report with the results and their interpretation (Markdown and PDF), a separate theory file, and a Python script that produces every figure and number shown.

## How to Run

Each homework has its own script. Seeds are fixed, so results are reproducible with the same library versions.

**Requirements:** Python 3.9 or later, with `networkx`, `numpy`, `scipy` and `matplotlib` (see [`requirements.txt`](requirements.txt)).

<p align="center">
  <img hspace="12" alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img hspace="12" alt="NetworkX" src="https://img.shields.io/badge/NetworkX-2C5AA0?style=flat-square">
  <img hspace="12" alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white">
  <img hspace="12" alt="SciPy" src="https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white">
  <img hspace="12" alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-11557C?style=flat-square">
</p>

```bash
git clone https://github.com/Ninjaok/GR-TPCS.git
cd GR-TPCS

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python solutions/homework_1/solution.py
python solutions/homework_2/solution.py
python solutions/homework_3/solution.py
```

## Goal

To build and compare the three classic random network models, measuring in each the degree distribution, the mean distance and the clustering coefficient. Simulated values are compared with the theoretical formulas, also showing where these stop being valid.

### Course syllabus

| Topic | Contents | In this repository |
| --- | --- | :---: |
| Graph theory | terminology, representation, connectivity, isomorphisms, trees, metrics and spectral theory | |
| Network analysis | degree distribution, assortativity, clustering and centrality measures | Homework 1–3 |
| Random networks | Erdős–Rényi, Watts–Strogatz and Barabási–Albert | Homework 1–3 |
| Social networks | centrality and prestige, structural balance, cohesive subgroups and affiliation networks | |

**Assessment:** final exam (40%, minimum 9.5), individual homework (20%) and group assignment with report and oral discussion (40%).

### Repository structure

```text
GR-TPCS/
├── docs/
│   ├── assignments/      assignments (English Markdown, original PDF)
│   ├── figures/          figures (en, pt), plot theme and its description
│   └── logo/             images of the README header
├── solutions/
│   └── homework_N/       solution (.md, .pdf, .py), theory.md
├── tests/                checks of the algorithms
└── requirements.txt
```

Tests run from the root with `python -m unittest discover tests`. The figure style is described in [`docs/figures/plot_theme.md`](docs/figures/plot_theme.md).

## Assignments and solutions

| Homework | Model | Assignment | Solution | Code |
| :---: | --- | --- | --- | --- |
| 1 | Erdős–Rényi, $G_{(n,p)}$ | [English](docs/assignments/homework_1.md) · [PDF](docs/assignments/homework_1.pdf) | [Report](solutions/homework_1/solution.md) · [PDF](solutions/homework_1/solution.pdf) · [Theory](solutions/homework_1/theory.md) | [Python](solutions/homework_1/solution.py) |
| 2 | Watts–Strogatz, $G_{(n,k,p)}$ | [English](docs/assignments/homework_2.md) · [PDF](docs/assignments/homework_2.pdf) | [Report](solutions/homework_2/solution.md) · [PDF](solutions/homework_2/solution.pdf) · [Theory](solutions/homework_2/theory.md) | [Python](solutions/homework_2/solution.py) |
| 3 | Barabási–Albert, $G_{(n,n_0,m)}$ | [English](docs/assignments/homework_3.md) · [PDF](docs/assignments/homework_3.pdf) | [Report](solutions/homework_3/solution.md) · [PDF](solutions/homework_3/solution.pdf) · [Theory](solutions/homework_3/theory.md) | [Python](solutions/homework_3/solution.py) |

## Homework 1: Erdős–Rényi networks

Networks with $n = 50$ nodes in the four topological regimes. As $p$ grows, isolated clusters merge into a giant component that eventually contains every node.

<p align="center">
  <img src="docs/figures/en/homework_1/line_charts/09_phase_transition.png" alt="Fraction of nodes in the largest component versus mean degree, with the four regimes marked" width="75%">
</p>

| Regime | $p$ | Theoretical mean degree | Largest component | Mean distance | Clustering |
| --- | :---: | :---: | :---: | :---: | :---: |
| Subcritical | 0.01 | 0.49 | 4/50 | 1.67 | 0.000 |
| Critical | 0.02 | 0.98 | 13/50 | 3.56 | 0.000 |
| Supercritical | 0.05 | 2.45 | 45/50 | 3.34 | 0.043 |
| Connected | 0.12 | 5.88 | 50/50 | 2.24 | 0.150 |

The mean distance is measured on the largest component. These are values of one network per regime; means over 1000 networks are in the [report](solutions/homework_1/solution.md).

## Homework 2: Watts–Strogatz networks

With $n = 10^4$ and $k = 16$, the small-world property holds on $]10^{-3}, 10^{-1}[$: the mean distance drops from 27.7 to 4.8 steps while clustering keeps at least 73% of the regular network value.

<p align="center">
  <img src="docs/figures/en/homework_2/line_charts/01_small_world.png" alt="Normalised mean distance and clustering versus p, with the small-world interval and the crossing point" width="75%">
</p>

- **Crossing point:** $p_c \approx 0.79$ with the algorithm of the slides. The figure in the assignment reads about 0.5; the report discusses a possible explanation.
- **Small networks ($n = 40$, $k = 6$):** the best trade-off between short distance and high clustering is at $p = 0.2$.

## Homework 3: scale-free networks

The sequence in the assignment matches the Barabási–Albert model with $m = 3$. The program reproduces the five steps and proposes the sixth.

<p align="center">
  <img src="docs/figures/en/homework_3/networks/01_ba_sequence.png" alt="Five construction steps of the Barabási–Albert network and one solution for the sixth" width="100%">
</p>

For the network $G_{(12,6,3)}$, built with the generalised algorithm and $a = 2$:

- **Theoretical exponent:** $\alpha = 2.2$, inside the ultra-small-world range $]2, 3[$.
- **Mean distance:** 1.18, far below the 4.99 of the asymptotic formula, because the network is small and has 82% of the possible edges.
- **Degree distribution:** no power law is visible with 12 nodes. Networks with 10,000 nodes show a heavy tail, with estimated exponent between 1.92 and 2.07.

## Conclusion

The three models explain different properties of real networks. Erdős–Rényi shows how connectivity emerges and has short distances but little clustering. Watts–Strogatz combines short distances with high clustering, because a few shortcuts bring the whole network closer. Barabási–Albert adds growth and preferential attachment, which produce hubs.

The theoretical formulas are mostly results for large networks. They work well in Homework 2, with 10,000 nodes, and clearly fail for the 12-node network of Homework 3. That is why each report shows the measured value next to the theoretical one.

## References

1. **Barabási, A.-L. and Albert, R.** (1999). Emergence of scaling in random networks. *Science*, 286(5439), 509-512.
2. **Rocha, J. L. and Carvalho, S.** *Grafos e Redes*: lecture slides (in Portuguese). ISEL, Department of Mathematics. Chapters 7 (random networks), 8 (small worlds) and 9 (scale-free networks).
3. **Watts, D. J. and Strogatz, S. H.** (1998). Collective dynamics of small-world networks. *Nature*, 393, 440-442.

## License

The code, texts and figures of the solutions are under the [MIT license](LICENSE).

The MIT license does not cover third-party material included in the repository: the **ISEL logo** and the **homework assignments**, with their translations and figures (in `docs/assignments/` and `docs/logo/`), belong to their respective owners.
