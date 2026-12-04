"""
Desafio Rocketseat - Estatística para Devs

Objetivo:
    1. Trazer a média das vendas.
    2. Criar um gráfico de barras vertical (mês de referência x valor).
    3. Criar um gráfico de linhas (mês de referência x valor).
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Garante acentuação correta no terminal do Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

MESES = [
    "jan",
    "fev",
    "mar",
    "abr",
    "mai",
    "jun",
    "jul",
    "ago",
    "set",
    "out",
    "nov",
    "dez",
]

# Dicionário de faturamento (código base do desafio)
dict_faturamento = {
    "data_ref": [
        "2023-01-01",
        "2020-02-01",
        "2021-03-01",
        "2022-04-01",
        "2023-05-01",
        "2023-06-01",
        "2020-07-01",
        "2021-08-01",
        "2022-09-01",
        "2023-10-01",
        "2022-11-01",
        "2023-12-01",
    ],
    "valor": [
        400000,
        890000,
        760000,
        430000,
        920000,
        340000,
        800000,
        500000,
        200000,
        900000,
        570000,
        995000,
    ],
}

SAIDA = Path(__file__).parent / "graficos"


def main() -> None:
    # 1. Tratamento dos dados ------------------------------------------------
    df = pd.DataFrame(dict_faturamento)

    # Converte a coluna de datas para o tipo datetime
    df["data_ref"] = pd.to_datetime(df["data_ref"])

    # Ordena cronologicamente para que os gráficos façam sentido
    df = df.sort_values("data_ref").reset_index(drop=True)

    # Mês de referência no formato "jan/2023"
    df["mes_ref"] = (
        df["data_ref"].dt.month.map(lambda mes: MESES[mes - 1])
        + "/"
        + df["data_ref"].dt.year.astype(str)
    )

    # 2. Média das vendas ----------------------------------------------------
    media_vendas = df["valor"].mean()

    print("Faturamento por mês de referência:")
    print(df[["mes_ref", "valor"]].to_string(index=False))
    print(f"\nMédia das vendas: R$ {media_vendas:,.2f}")

    # 3. Gráficos ------------------------------------------------------------
    SAIDA.mkdir(exist_ok=True)
    eixo_x = df["mes_ref"]
    eixo_y = df["valor"]

    # Formata o eixo Y em milhões (ex.: 0,8M) em vez de notação científica
    formatar_milhoes = plt.FuncFormatter(lambda x, _: f"{x / 1_000_000:.1f}M".replace(".", ","))


    # 3.1 Gráfico de barras vertical
    plt.figure(figsize=(12, 6))
    plt.bar(eixo_x, eixo_y, color="#7159c1")
    plt.axhline(
        media_vendas,
        color="#f2c94c",
        linestyle="--",
        linewidth=1.5,
        label=f"Média: R$ {media_vendas:,.2f}",
    )
    plt.title("Faturamento por mês de referência")
    plt.xlabel("Mês de referência")
    plt.ylabel("Valor (R$)")
    plt.gca().yaxis.set_major_formatter(formatar_milhoes)
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(SAIDA / "faturamento_barras.png", dpi=150)
    plt.close()

    # 3.2 Gráfico de linhas
    plt.figure(figsize=(12, 6))
    plt.plot(eixo_x, eixo_y, color="#7159c1", marker="o", linewidth=2)
    plt.axhline(
        media_vendas,
        color="#f2c94c",
        linestyle="--",
        linewidth=1.5,
        label=f"Média: R$ {media_vendas:,.2f}",
    )
    plt.title("Faturamento por mês de referência")
    plt.xlabel("Mês de referência")
    plt.ylabel("Valor (R$)")
    plt.gca().yaxis.set_major_formatter(formatar_milhoes)
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(SAIDA / "faturamento_linhas.png", dpi=150)
    plt.close()

    print(f"\nGráficos salvos em: {SAIDA}")


if __name__ == "__main__":
    main()
