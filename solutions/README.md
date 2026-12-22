# Homework solutions

[Português](README.pt.md)

| Homework | Topic | Assignment | Report | Theory | Code |
|---|---|---|---|---|---|
| 1 | Erdős–Rényi networks | [assignment](../docs/assignments/homework_1.md) | [report](homework_1/solution.md) · [PDF](homework_1/solution.pdf) | [theory](homework_1/theory.md) | [Python](homework_1/solution.py) |
| 2 | Watts–Strogatz and small worlds | [assignment](../docs/assignments/homework_2.md) | [report](homework_2/solution.md) · [PDF](homework_2/solution.pdf) | [theory](homework_2/theory.md) | [Python](homework_2/solution.py) |
| 3 | Barabási–Albert and Dorogovtsev–Mendes | [assignment](../docs/assignments/homework_3.md) | [report](homework_3/solution.md) · [PDF](homework_3/solution.pdf) | [theory](homework_3/theory.md) | [Python](homework_3/solution.py) |

## How to run

```bash
# from the repository root
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python solutions/homework_1/solution.py   # same for homework_2 and homework_3
```

Seeds are fixed, so results are reproducible with the same library versions.
