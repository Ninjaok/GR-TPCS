"""Checks the algorithms of the three solutions and the values cited in the reports."""

import importlib.util
import re
import sys
import unittest
from pathlib import Path

import networkx as nx
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def load(n):
    name = f"homework_{n}_solution"
    spec = importlib.util.spec_from_file_location(
        name, ROOT / "solutions" / f"homework_{n}" / "solution.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


hw1, hw2, hw3 = load(1), load(2), load(3)


class Homework1(unittest.TestCase):
    def test_report_summary(self):
        expected = [(13, 37, 4), (25, 25, 13), (69, 5, 45), (166, 1, 50)]
        for i, (reg, values) in enumerate(zip(hw1.REGIMES, expected)):
            G = hw1.generate_gnp(hw1.N, reg["p"], np.random.default_rng(hw1.SEED + i))
            a = hw1.analyse(G, reg["name"], reg["p"])
            self.assertEqual((a.m, a.n_components, a.giant_size), values)
            self.assertEqual(hw1.classify_regime(hw1.N, reg["p"]), reg["name"])


class Homework2(unittest.TestCase):
    def test_model_keeps_edges_without_self_loops(self):
        for p in (0.0, 0.3, 1.0):
            adj, _ = hw2.generate_ws(200, 8, p, np.random.default_rng(1))
            self.assertEqual(sum(map(len, adj)), 200 * 8)
            self.assertTrue(all(u not in s for u, s in enumerate(adj)))
            self.assertTrue(all(u in adj[w] for u, s in enumerate(adj) for w in s))

    def test_regular_network_and_formulas(self):
        adj, _ = hw2.generate_ws(40, 6, 0.0, np.random.default_rng(1))
        G = hw2.to_networkx(adj)
        self.assertAlmostEqual(nx.average_clustering(G), hw2.cc_regular(6))
        self.assertAlmostEqual(nx.average_shortest_path_length(G),
                               hw2.d_regular_exact(40, 6))

    def test_measures_match_networkx(self):
        adj, _ = hw2.generate_ws(120, 8, 0.2, np.random.default_rng(2))
        G, A = hw2.to_networkx(adj), hw2.to_matrix(adj)
        self.assertAlmostEqual(hw2.clustering(A), nx.average_clustering(G))
        self.assertAlmostEqual(hw2.mean_distance(A, np.arange(120)),
                               nx.average_shortest_path_length(G))


class Homework3(unittest.TestCase):
    def test_reproduces_the_figure(self):
        choices = hw3.grow(1797, 8)
        for node, targets in hw3.FIGURE.items():
            self.assertEqual(choices[node], targets)
        self.assertEqual(choices[8], {2, 5, 6})

    def test_generalised_network(self):
        G, history = hw3.generate_generalised(12, 6, 3, 2, np.random.default_rng(42))
        self.assertEqual((len(G), G.number_of_edges(), len(history)), (12, 54, 6))
        self.assertAlmostEqual(nx.average_shortest_path_length(G), 78 / 66)


class Documents(unittest.TestCase):
    def test_links_and_images_exist(self):
        for md in ROOT.rglob("*.md"):
            if ".venv" in md.parts:
                continue
            text = md.read_text(encoding="utf-8")
            for found in re.findall(r'\]\(([^)#\s]+)|src="([^"]+)"', text):
                target = found[0] or found[1]
                if not target.startswith("http"):
                    self.assertTrue((md.parent / target).exists(), f"{md.name}: {target}")


if __name__ == "__main__":
    unittest.main()
