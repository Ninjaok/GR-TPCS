"""Shared plot theme. Full description in docs/figures/plot_theme.md."""

from __future__ import annotations

import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import networkx as nx

FIGURES = Path(__file__).resolve().parent     # figures are in en/ and pt/

TEXT, MUTED, GRID, GRID_MINOR, OUTLINE = (
    "#191919", "#666666", "#e6e6e6", "#f2f2f2", "#999999")
BLUE, ORANGE, GREEN, PURPLE, YELLOW = (
    "#257de0", "#e4572e", "#008a17", "#9467bd", "#e09b00")
EDGE = "#cccccc"                          # existing edges
LINE = (0.4, 0.4, 0.4, 0.5)               # transparent gray, instead of black

REGIME_COLORS = {"Subcritical": PURPLE, "Critical": YELLOW,
                 "Supercritical": BLUE, "Connected": GREEN}
P_COLORS = {0.0: PURPLE, 0.02: YELLOW, 0.2: BLUE, 1.0: GREEN}
MODEL_COLORS = {"ER": MUTED, "BA": BLUE}

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white",
    "text.color": TEXT, "axes.labelcolor": MUTED, "axes.edgecolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "font.size": 10,
    "axes.titlesize": 13.8, "axes.titleweight": "bold", "axes.titlepad": 12,
})


def apply_theme(ax, title=None, x_label=None, y_label=None,
                grid="both", legend_columns=None):
    """Centred title, gray axes, grid behind the data and legend below."""
    if title:
        ax.set_title(title, color=TEXT)
    if x_label:
        ax.set_xlabel(x_label)
    if y_label:
        ax.set_ylabel(y_label)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis=grid, which="major", color=GRID)
    if "log" in (ax.get_xscale(), ax.get_yscale()):
        ax.grid(axis=grid, which="minor", color=GRID_MINOR)
    names = ax.get_legend_handles_labels()[1]
    if names:
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), frameon=False,
                  ncol=legend_columns or min(len(names), 3), labelcolor=MUTED)


def note(ax, text):
    """Discreet italic note below the legend."""
    ax.text(0.5, -0.31, text, transform=ax.transAxes, ha="center", va="top",
            style="italic", alpha=0.5, fontsize=9)


def network_figure(title, subtitle=None, size=(5.5, 5.8)):
    """Figure without axes, for drawing a network."""
    figure, ax = plt.subplots(figsize=size)
    figure.suptitle(title, fontsize=13.8, fontweight="bold")
    if subtitle:
        ax.set_title(subtitle, fontsize=10, fontweight="normal", color=MUTED)
    ax.axis("off")
    return figure, ax


def draw_edges(G, pos, ax, edge_list=None, color=EDGE, width=1.0, style="solid"):
    nx.draw_networkx_edges(G, pos, ax=ax, edgelist=edge_list, edge_color=color,
                           width=width, style=style)


def save(figure, folder: Path, name: str) -> str:
    """Saves a PNG (150 dpi) to folder/name and closes the figure.

    folder is inside FIGURES / "en". With PLOT_LANG=pt the texts are translated
    and saved in the same place under pt/.
    """
    folder = Path(folder)
    if os.environ.get("PLOT_LANG") == "pt":
        import theme_pt
        theme_pt.translate(figure)
        folder = FIGURES / "pt" / folder.relative_to(FIGURES / "en")
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(figure)
    return name
