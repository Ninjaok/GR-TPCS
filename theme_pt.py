"""Portuguese texts of the figures, applied by theme.save when PLOT_LANG=pt."""

import re

from matplotlib.text import Text

# applied in order: whole phrases first, single words last
TEXTS = [
    ("Barabási–Albert with m = 3: assignment figure and sixth step",
     "Barabási–Albert com m = 3: figura do enunciado e sexto passo"),
    ("orange: 3 edges of the new node; blue: 6 internal edges",
     "laranja: 3 ligações do nó novo; azul: 6 ligações internas"),
    ("Generalised BA", "BA generalizado"),
    ("generalised BA", "BA generalizado"),
    (" with a = 2", " com a = 2"),
    ("6th step", "6.º passo"),
    ("Phase transition of", "Transição de fases de"),
    ("fraction in largest component", "fração no maior aglomerado"),
    ("mean of 30 networks", "média de 30 redes"),
    ("mean degree", "grau médio"),
    ("Small worlds in", "Pequenos mundos em"),
    ("Means of 8 networks; the band goes from minimum to maximum.",
     "Médias de 8 redes; a banda vai do mínimo ao máximo."),
    ("1 expected shortcut", "1 atalho esperado"),
    ("normalised value", "valor normalizado"),
    ("probability p", "probabilidade p"),
    ("clustering cc", "aglomeração cc"),
    ("distance d(p)", "distância d(p)"),
    ("rewired:", "trocadas:"),
    ("fraction of nodes", "fração de nós"),
    ("3 networks with n = 10,000", "3 redes com n = 10 000"),
    ("Degrees in a large network", "Graus numa rede grande"),
    ("Degrees in", "Graus em"),
    ("sampled network", "rede obtida"),
    ("power law", "lei de potência"),
    ("slope", "declive"),
    ("Growth of the mean distance", "Crescimento da distância média"),
    ("number of nodes n", "número de nós n"),
    ("mean distance", "distância média"),
    ("same n and m", "mesmos n e m"),
    ("Degrees", "Graus"),
    ("degree k", "grau k"),
    ("degree", "grau"),
    ("Subcritical", "Subcrítico"),
    ("Supercritical", "Supercrítico"),
    ("Critical", "Crítico"),
    ("Connected", "Conexo"),
    ("subcritical", "subcrítico"),
    ("supercritical", "supercrítico"),
    ("critical", "crítico"),
    ("connected", "conexo"),
    ("components:", "componentes:"),
    ("largest:", "maior:"),
    ("edges =", "ligações ="),
]


def translate(figure) -> None:
    for item in figure.findobj(Text):
        text = item.get_text()
        for english, portuguese in TEXTS:
            text = re.sub(rf"(?<![A-Za-z]){re.escape(english)}(?![A-Za-z])",
                          lambda _: portuguese, text)
        item.set_text(text)
