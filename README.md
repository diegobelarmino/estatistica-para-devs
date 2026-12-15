# Estatística para Devs 📊

[![CI](https://github.com/diegobelarmino/estatistica-para-devs/actions/workflows/ci.yml/badge.svg)](https://github.com/diegobelarmino/estatistica-para-devs/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Desafio do módulo **Estatística para Devs** da jornada de *Machine Learning e Inteligência Artificial* da [Rocketseat](https://app.rocketseat.com.br/projects/desenvolvimento-de-ia-estatistica-para-devs).

O objetivo é tratar um dicionário de faturamento com **Pandas** e gerar visualizações com **Matplotlib**.

## 🎯 Requisitos do desafio

- [x] Trazer a **média das vendas**
- [x] Criar um **gráfico de barras vertical** mostrando o mês de referência e o valor
- [x] Criar um **gráfico de linhas** mostrando o mês de referência e o valor

## 🛠️ Tecnologias

- Python 3.11
- Pandas
- Matplotlib

## ▶️ Como executar

```bash
# 1. Crie e ative o ambiente virtual
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # Linux/macOS

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute o script
python desafio.py
```

Os gráficos são salvos na pasta `graficos/`.

Também é possível abrir o notebook [`exercicio_resolucao.ipynb`](exercicio_resolucao.ipynb) — ele já está executado, com a média e os gráficos embutidos.

## 📓 Arquivos

| Arquivo | Descrição |
| ------- | --------- |
| `desafio.py` | Solução em script, gera os PNGs em `graficos/` |
| `exercicio_resolucao.ipynb` | Mesma solução em notebook (formato usado pela Rocketseat) |

## 📈 Resultado

Dados de faturamento ordenados cronologicamente:

| Mês de referência | Valor (R$) |
| ----------------- | ---------: |
| fev/2020          |    890.000 |
| jul/2020          |    800.000 |
| mar/2021          |    760.000 |
| ago/2021          |    500.000 |
| abr/2022          |    430.000 |
| set/2022          |    200.000 |
| nov/2022          |    570.000 |
| jan/2023          |    400.000 |
| mai/2023          |    920.000 |
| jun/2023          |    340.000 |
| out/2023          |    900.000 |
| dez/2023          |    995.000 |

**Média das vendas: R$ 642.083,33**

### Gráfico de barras

![Gráfico de barras do faturamento](graficos/faturamento_barras.png)

### Gráfico de linhas

![Gráfico de linhas do faturamento](graficos/faturamento_linhas.png)

## 📁 Estrutura

```
estatistica-para-devs/
├── desafio.py                  # Script com a solução do desafio
├── exercicio_resolucao.ipynb   # Solução em notebook (executado)
├── requirements.txt            # Dependências do projeto
├── graficos/                   # Gráficos gerados
│   ├── faturamento_barras.png
│   └── faturamento_linhas.png
├── .github/workflows/ci.yml    # CI: roda o script e valida os gráficos
├── LICENSE                     # MIT
└── README.md
```

## Licença

MIT — veja [LICENSE](LICENSE).

---

Feito com 💜 para o desafio da Rocketseat.
