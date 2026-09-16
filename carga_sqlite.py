import sqlite3
from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parent

arquivo_excel = base / "data" / "INDICADORES_CeT_PUB_2025.xlsx"
arquivo_banco = base / "data" / "analise_dispendio_ciencia_tecnologia_inovacao_sc.db"


indicadores = pd.read_excel(
    arquivo_excel,
    sheet_name="INDICADORES",
)

valores = pd.read_excel(
    arquivo_excel,
    sheet_name="INDICADORES_VALOR",
)


conn = sqlite3.connect(arquivo_banco)
conn.execute("PRAGMA foreign_keys = ON")


dim_indicador = (
    indicadores[
        [
            "INDICADOR",
            "DESCRICAO_INDICADOR",
            "TIPO_INDICADOR",
            "GRUPO_INDICADOR",
            "FONTE_INDICADOR",
            "ELABORACAO_INDICADOR",
            "NOTAS_ESPECIFICAS",
            "LINK_NOTAS_METODOLOGICAS",
        ]
    ]
    .dropna(subset=["INDICADOR"])
    .drop_duplicates("INDICADOR")
)


dim_indicador.to_sql(
    "DIM_INDICADOR",
    conn,
    if_exists="append",
    index=False,
)


dim_ano = valores[["ANO"]].dropna().drop_duplicates().sort_values("ANO")


dim_ano.to_sql(
    "DIM_ANO",
    conn,
    if_exists="append",
    index=False,
)


fato = valores.dropna(subset=["INDICADOR"])[["ANO", "INDICADOR", "VALOR"]]


fato.to_sql(
    "FATO_INDICADORES_VALOR",
    conn,
    if_exists="append",
    index=False,
)


conn.close()


print("Carga concluída.")
print(f"DIM_INDICADOR: {len(dim_indicador)}")
print(f"DIM_ANO: {len(dim_ano)}")
print(f"FATO_INDICADORES_VALOR: {len(fato)}")
