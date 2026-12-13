"""Extração: lê as abas da base do MCTI sem alterar a fonte."""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
ARQUIVO = BASE / "data" / "INDICADORES_CeT_PUB_2025.xlsx"


def ler_indicadores() -> pd.DataFrame:
    return pd.read_excel(ARQUIVO, sheet_name="INDICADORES", usecols="A:H")


def ler_valores() -> pd.DataFrame:
    return pd.read_excel(ARQUIVO, sheet_name="INDICADORES_VALOR")
