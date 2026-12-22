# Resoluções dos TPC

| TPC | Tema | Enunciado | Resolução | Código |
|---|---|---|---|---|
| 1 | Redes de Erdős–Rényi | [enunciado](../documentos/enunciados/tpc_1.md) | [resolução](tpc_1/tpc_1_resolucao.md) | [Python](tpc_1/tpc_1_resolucao.py) |
| 2 | Watts–Strogatz e pequenos mundos | [enunciado](../documentos/enunciados/tpc_2.md) | [resolução](tpc_2/tpc_2_resolucao.md) | [Python](tpc_2/tpc_2_resolucao.py) |
| 3 | Barabási–Albert e Dorogovtsev–Mendes | [enunciado](../documentos/enunciados/tpc_3.md) | [resolução](tpc_3/tpc_3_resolucao.md) | [Python](tpc_3/tpc_3_resolucao.py) |

## Como correr

```bash
# na raiz do repositório
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd resolucoes/tpc_1 && python tpc_1_resolucao.py   # idem para tpc_2 e tpc_3
```

As sementes são fixas, por isso os resultados são reprodutíveis com as mesmas versões das bibliotecas.
