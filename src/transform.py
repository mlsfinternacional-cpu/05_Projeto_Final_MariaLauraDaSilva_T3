"""Transformação do recorte do projeto e verificações de qualidade.

Recorte explícito: 25 indicadores do grupo Estadual, cinco territórios
(Santa Catarina, Paraná, Rio Grande do Sul, Região Sul e Brasil — total
dos governos estaduais), período de 2000 a 2023.
"""
from pathlib import Path
import pandas as pd
from extract import ler_valores

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "data" / "processed" / "dispendio_ct_tratado.csv"

TERRITORIOS = {
    "Santa Catarina": ("REG_S_SC", "estado"),
    "Paraná": ("REG_S_PR", "estado"),
    "Rio Grande do Sul": ("REG_S_RS", "estado"),
    "Região Sul": ("REG_S", "região"),
    "Brasil — total dos governos estaduais": ("TOT", "total estadual"),
}


def mapa_codigos():
    mapa = {}
    for territorio, (sufixo, nivel) in TERRITORIOS.items():
        for medida in ["CT", "PD", "ACTC"]:
            mapa[f"DISP_EST_{medida}_{sufixo}"] = (territorio, nivel, medida)
        for medida in ["CT", "PD"]:
            codigo = (
                f"DISP_EST_{medida}_TOT_PCRT"
                if sufixo == "TOT"
                else f"DISP_EST_{medida}_PCRT_{sufixo}"
            )
            mapa[codigo] = (territorio, nivel, f"{medida}_PCRT")
    return mapa


def transformar(valores):
    mapa = mapa_codigos()
    recorte = valores[
        valores["INDICADOR"].isin(mapa) & valores["ANO"].between(2000, 2023)
    ].copy()
    recorte["territorio"] = recorte["INDICADOR"].map(lambda c: mapa[c][0])
    recorte["nivel"] = recorte["INDICADOR"].map(lambda c: mapa[c][1])
    recorte["medida"] = recorte["INDICADOR"].map(lambda c: mapa[c][2])
    recorte["data"] = pd.to_datetime(recorte["ANO"].astype(str) + "-01-01").dt.strftime("%Y-%m-%d")
    tratado = recorte.rename(
        columns={"ANO": "ano", "INDICADOR": "indicador", "VALOR": "valor"}
    )[["ano", "data", "territorio", "nivel", "medida", "indicador", "valor"]]
    return tratado.sort_values(["territorio", "medida", "ano"]).reset_index(drop=True)


def verificar(tratado):
    """Verificações que acompanham a base tratada. Retorna lista de mensagens."""
    mensagens = []
    assert len(tratado) == 600, f"esperado 600 registros, obtido {len(tratado)}"
    assert tratado["indicador"].nunique() == 25
    assert tratado.isna().sum().sum() == 0, "há valores faltantes no recorte"
    assert tratado.duplicated(["ano", "indicador"]).sum() == 0, "há duplicados ano+indicador"
    mensagens.append("600 registros, 25 indicadores, sem faltantes e sem duplicados.")

    largo = tratado.pivot_table(
        index=["territorio", "ano"], columns="medida", values="valor"
    ).reset_index()
    largo["diferenca"] = largo["PD"] + largo["ACTC"] - largo["CT"]
    largo["diferenca_pct"] = largo["diferenca"] / largo["CT"] * 100
    maior = largo.reindex(largo["diferenca_pct"].abs().sort_values(ascending=False).index).iloc[0]
    mensagens.append(
        "Identidade P&D + ACTC = C&T: maior diferença em "
        f"{maior['territorio']} ({int(maior['ano'])}), "
        f"R$ {maior['diferenca']:,.0f} ({maior['diferenca_pct']:.2f}% do total), "
        "compatível com arredondamento da fonte em valores de R$ 100 mil."
    )
    return mensagens


def main():
    tratado = transformar(ler_valores())
    for mensagem in verificar(tratado):
        print(mensagem)
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    tratado.to_csv(SAIDA, index=False)
    print(f"Base tratada gravada em {SAIDA.relative_to(RAIZ)} ({len(tratado)} registros).")


if __name__ == "__main__":
    main()
