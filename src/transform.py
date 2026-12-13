"""Transformação: recorte por lista explícita e território derivado do código.

O recorte NÃO usa filtro por sufixo: os indicadores do núcleo e das
referências de comparação estão listados um a um, para o ETL ser
reprodutível e auditável. O território (UF ou agregado) é derivado
do padrão ..._REG_<região>_<UF> do código do indicador.
"""
import pandas as pd

# Núcleo catarinense (complementos UDESC e orçamento executado fora do núcleo)
INDICADORES_SC = [
    "DISP_EST_CT_REG_S_SC",       # C&T total — valor corrente
    "DISP_EST_PD_REG_S_SC",       # P&D — valor corrente
    "DISP_EST_ACTC_REG_S_SC",     # ACTC — valor corrente
    "DISP_EST_CT_PCRT_REG_S_SC",  # C&T % das receitas totais
    "DISP_EST_PD_PCRT_REG_S_SC",  # P&D % das receitas totais
]

# Referências de comparação, mesma estrutura e período (2000-2023)
INDICADORES_COMPARACAO = [
    "DISP_EST_CT_REG_S_PR", "DISP_EST_PD_REG_S_PR", "DISP_EST_ACTC_REG_S_PR",
    "DISP_EST_CT_PCRT_REG_S_PR", "DISP_EST_PD_PCRT_REG_S_PR",
    "DISP_EST_CT_REG_S_RS", "DISP_EST_PD_REG_S_RS", "DISP_EST_ACTC_REG_S_RS",
    "DISP_EST_CT_PCRT_REG_S_RS", "DISP_EST_PD_PCRT_REG_S_RS",
    "DISP_EST_CT_REG_S", "DISP_EST_PD_REG_S", "DISP_EST_ACTC_REG_S",
    "DISP_EST_CT_PCRT_REG_S", "DISP_EST_PD_PCRT_REG_S",
]

INDICADORES_NUCLEO = INDICADORES_SC + INDICADORES_COMPARACAO

TERRITORIOS = {
    "SC": ("Santa Catarina", "UF", "Sul"),
    "PR": ("Paraná", "UF", "Sul"),
    "RS": ("Rio Grande do Sul", "UF", "Sul"),
    "SUL": ("Região Sul", "Região", "Sul"),
}


def derivar_territorio(codigo: str) -> str:
    """DISP_EST_CT_REG_S_SC -> SC ; DISP_EST_CT_REG_S -> SUL."""
    partes = codigo.split("_REG_")
    if len(partes) != 2:
        return "TOTAL"
    resto = partes[1].split("_")
    return resto[1] if len(resto) > 1 else "SUL"


def montar_base_tratada(indicadores: pd.DataFrame, valores: pd.DataFrame) -> pd.DataFrame:
    recorte = valores[valores["INDICADOR"].isin(INDICADORES_NUCLEO)].copy()
    recorte["TERRITORIO"] = recorte["INDICADOR"].map(derivar_territorio)
    base = recorte.merge(
        indicadores[["INDICADOR", "DESCRICAO_INDICADOR", "TIPO_INDICADOR"]],
        on="INDICADOR",
        how="left",
    )
    return base.sort_values(["TERRITORIO", "INDICADOR", "ANO"]).reset_index(drop=True)


def montar_dim_territorio() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "TERRITORIO": codigo,
                "NOME_TERRITORIO": nome,
                "TIPO_TERRITORIO": tipo,
                "REGIAO": regiao,
            }
            for codigo, (nome, tipo, regiao) in TERRITORIOS.items()
        ]
    )
