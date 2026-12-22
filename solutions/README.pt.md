# Resoluções dos TPC

[English](README.md)

| TPC | Tema | Enunciado | Relatório | Teoria | Código |
|---|---|---|---|---|---|
| 1 | Redes de Erdős–Rényi | [enunciado](../docs/assignments/homework_1.pt.md) | [relatório](homework_1/solution.pt.md) · [PDF](homework_1/solution.pt.pdf) | [teoria](homework_1/theory.pt.md) | [Python](homework_1/solution.py) |
| 2 | Watts–Strogatz e pequenos mundos | [enunciado](../docs/assignments/homework_2.pt.md) | [relatório](homework_2/solution.pt.md) · [PDF](homework_2/solution.pt.pdf) | [teoria](homework_2/theory.pt.md) | [Python](homework_2/solution.py) |
| 3 | Barabási–Albert e Dorogovtsev–Mendes | [enunciado](../docs/assignments/homework_3.pt.md) | [relatório](homework_3/solution.pt.md) · [PDF](homework_3/solution.pt.pdf) | [teoria](homework_3/theory.pt.md) | [Python](homework_3/solution.py) |

## Como correr

```bash
# na raiz do repositório
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python solutions/homework_1/solution.py                # figuras em inglês (figures/)
PLOT_LANG=pt python solutions/homework_1/solution.py   # figuras em português (figures_pt/)
```

O mesmo para `homework_2` e `homework_3`. As sementes são fixas, por isso os resultados são reprodutíveis com as mesmas versões das bibliotecas.
