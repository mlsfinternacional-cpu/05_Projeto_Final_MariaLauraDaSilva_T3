"""Extração da fonte única do projeto: planilha de Indicadores de C&T do MCTI."""
from pathlib import Path
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
FONTE = RAIZ / "data" / "INDICADORES_CeT_PUB_2025.xlsx"


def ler_catalogo(caminho=FONTE):
    catalogo = pd.read_excel(caminho, sheet_name="INDICADORES")
    return catalogo.loc[:, ~catalogo.columns.astype(str).str.startswith("Unnamed")]


def ler_valores(caminho=FONTE):
    return pd.read_excel(caminho, sheet_name="INDICADORES_VALOR")
