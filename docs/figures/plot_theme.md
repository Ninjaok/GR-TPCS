# Plot theme

Standard colours and style for the figures of the three homework sets. The theme lives in [`theme.py`](theme.py) and is used by the three scripts. It follows the theme of the [MMIA-projeto-1](https://github.com/Ninjaok/MMIA-projeto-1/blob/main/docs/figures/plot_theme.md) project, with the same palette.

## Palette

| Colour | Hex | Constant |
| --- | :---: | --- |
| blue | `#257de0` | `BLUE` |
| reddish orange | `#e4572e` | `ORANGE` |
| green | `#008a17` | `GREEN` |
| medium purple | `#9467bd` | `PURPLE` |
| yellow | `#e09b00` | `YELLOW` |

## Meaning of the colours

Each concept keeps the same colour in every figure.

| Concept | Colour |
| --- | :---: |
| Subcritical regime, or p = 0 | purple |
| Critical regime, or p = 0.02 | yellow |
| Supercritical regime, or p = 0.2 | blue |
| Connected regime, or p = 1 | green |
| Mean distance | blue |
| Clustering coefficient | orange |
| New edge, shortcut or arriving node | orange |
| Internal edge (generalised BA) | blue |
| Existing edge | light gray `#cccccc` |
| Barabási–Albert / Erdős–Rényi, side by side | blue / gray |
| Theoretical curve | dashed or transparent gray |

## Neutral colours

| Use | Hex |
| --- | :---: |
| Titles | `#191919` |
| Axes, units, legends | `#666666` |
| Grid (minor grid on logarithmic axes) | `#e6e6e6` (`#f2f2f2`) |
| Outlines | `#999999` |
| Neutral lines (reference curves, dashed edges, node borders) | `#666666` at 50% (`LINE`) |
| Background | `#ffffff` |

## Style

- Centred bold title, 13.8 pt.
- No top or right spines; grid behind the data.
- Legend without a box, centred **below** the plot, so it never covers data.
- Italic notes, alpha 0.5, below everything.
- One plot per file when panels are independent, shown in a two-column `<table>` in the reports. Time sequences (construction steps) stay in a single figure.
- PNG at 150 dpi, tightly cropped (`save`).

## Organisation

The figures are in `docs/figures/en/homework_N/` (English) and `docs/figures/pt/homework_N/` (Portuguese), with one subfolder per kind of plot. Files are named `NN_description.png`, numbered in order of appearance.

| Subfolder | Contents |
| --- | --- |
| `networks/` | network drawings |
| `line_charts/` | curves and evolution |
| `bar_charts/` | degree distributions |
