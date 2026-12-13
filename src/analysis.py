"""Análise: leituras das quatro subperguntas sobre a base tratada.

1. Evolução   -> percentual das receitas totais ao longo do tempo
2. Composição -> participações de P&D e ACTC no total de C&T
3. Peso       -> PCRT de C&T e de P&D
4. Posição    -> SC x PR x RS x Sul no PCRT (nunca em R$ absolutos)
"""
import pandas as pd


def serie_percentual_receitas(base: pd.DataFrame, territorio: str = "SC") -> pd.DataFrame:
    mascara = base["INDICADOR"].str.contains("PCRT") & (base["TERRITORIO"] == territorio)
    return base[mascara].pivot(index="ANO", columns="INDICADOR", values="VALOR")


def composicao_pd_actc(base: pd.DataFrame, territorio: str = "SC") -> pd.DataFrame:
    # A Região Sul não tem sufixo de UF no código: DISP_EST_CT_REG_S.
    sufixo = "" if territorio == "SUL" else f"_{territorio}"
    codigos = [f"DISP_EST_{c}_REG_S{sufixo}" for c in ("CT", "PD", "ACTC")]
    recorte = base[base["INDICADOR"].isin(codigos)]
    tabela = recorte.pivot(index="ANO", columns="INDICADOR", values="VALOR")
    total = tabela[codigos[0]]
    tabela["PART_PD"] = tabela[codigos[1]] / total
    tabela["PART_ACTC"] = tabela[codigos[2]] / total
    return tabela
