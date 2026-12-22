"""Verifica os algoritmos das três resoluções e os valores citados nos documentos."""

import importlib.util
import sys
import unittest
from pathlib import Path

import networkx as nx
import numpy as np

RAIZ = Path(__file__).resolve().parents[1]


def carregar(n):
    nome = f"tpc_{n}_resolucao"
    spec = importlib.util.spec_from_file_location(
        nome, RAIZ / "resolucoes" / f"tpc_{n}" / f"{nome}.py")
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome] = modulo
    spec.loader.exec_module(modulo)
    return modulo


tpc1, tpc2, tpc3 = carregar(1), carregar(2), carregar(3)


class TPC1(unittest.TestCase):
    def test_resumo_do_documento(self):
        esperado = [(13, 37, 4), (25, 25, 13), (69, 5, 45), (166, 1, 50)]
        for i, (reg, valores) in enumerate(zip(tpc1.REGIMES, esperado)):
            G = tpc1.gerar_gnp(tpc1.N, reg["p"], np.random.default_rng(tpc1.SEED + i))
            a = tpc1.analisar(G, reg["nome"], reg["p"])
            self.assertEqual((a.m, a.n_componentes, a.ordem_gigante), valores)
            self.assertEqual(tpc1.classificar_regime(tpc1.N, reg["p"]), reg["nome"])


class TPC2(unittest.TestCase):
    def test_modelo_conserva_arestas_sem_lacetes(self):
        for p in (0.0, 0.3, 1.0):
            viz, _ = tpc2.gerar_ws(200, 8, p, np.random.default_rng(1))
            self.assertEqual(sum(map(len, viz)), 200 * 8)
            self.assertTrue(all(u not in s for u, s in enumerate(viz)))
            self.assertTrue(all(u in viz[w] for u, s in enumerate(viz) for w in s))

    def test_rede_regular_e_formulas(self):
        viz, _ = tpc2.gerar_ws(40, 6, 0.0, np.random.default_rng(1))
        G = tpc2.para_networkx(viz)
        self.assertAlmostEqual(nx.average_clustering(G), tpc2.cc_regular(6))
        self.assertAlmostEqual(nx.average_shortest_path_length(G),
                               tpc2.d_regular_exata(40, 6))

    def test_medidas_coincidem_com_networkx(self):
        viz, _ = tpc2.gerar_ws(120, 8, 0.2, np.random.default_rng(2))
        G, A = tpc2.para_networkx(viz), tpc2.matriz(viz)
        self.assertAlmostEqual(tpc2.aglomeracao(A), nx.average_clustering(G))
        self.assertAlmostEqual(tpc2.distancia_media(A, np.arange(120)),
                               nx.average_shortest_path_length(G))


class TPC3(unittest.TestCase):
    def test_reproduz_a_figura(self):
        escolhas = tpc3.crescer(1797, 8)
        for no, alvos in tpc3.FIGURA.items():
            self.assertEqual(escolhas[no], alvos)
        self.assertEqual(escolhas[8], {2, 5, 6})

    def test_rede_generalizada(self):
        G, historico = tpc3.gerar_generalizado(12, 6, 3, 2, np.random.default_rng(42))
        self.assertEqual((len(G), G.number_of_edges(), len(historico)), (12, 54, 6))
        self.assertAlmostEqual(nx.average_shortest_path_length(G), 78 / 66)


class Documentos(unittest.TestCase):
    def test_ligacoes_e_imagens_existem(self):
        import re
        for md in RAIZ.rglob("*.md"):
            if ".venv" in md.parts:
                continue
            texto = md.read_text(encoding="utf-8")
            for alvo in re.findall(r'\]\(([^)#\s]+)|src="([^"]+)"', texto):
                alvo = alvo[0] or alvo[1]
                if not alvo.startswith("http"):
                    self.assertTrue((md.parent / alvo).exists(), f"{md.name}: {alvo}")


if __name__ == "__main__":
    unittest.main()
