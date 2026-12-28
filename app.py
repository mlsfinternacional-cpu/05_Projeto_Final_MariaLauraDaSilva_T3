"""Scout Journal · Edição C&T
Dispêndio estadual em C&T em Santa Catarina · SCTEC T3
Fonte única: MCTI, série histórica fechada 2000–2023, valores correntes.
"""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Scout Journal · Edição C&T", layout="wide")

CREME = "#FAF6EE"
ROXO = "#5B21B6"
VERDE_PETROLEO = "#0F766E"
AREIA = "#E7DCC8"
VERMELHO = "#DC2626"
TINTA = "#262030"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600&family=Fraunces:opsz,wght@9..144,400;9..144,600&display=swap');
    .stApp {{ background: {CREME}; color: {TINTA}; font-family: Fraunces, serif; }} .block-container {{ padding-top: 3.5rem; }} button, input, select, textarea {{ font-family: Oswald, sans-serif !important; }}
    .st-key-porta_0 button {{ background-color: #C4B5D9 !important; border: none !important; color: #262030 !important; }}
    .st-key-porta_1 button {{ background-color: #D8A7C3 !important; border: none !important; color: #262030 !important; }}
    .st-key-porta_2 button {{ background-color: #8FB8B2 !important; border: none !important; color: #262030 !important; }}
    .st-key-porta_3 button {{ background-color: #9DBE9C !important; border: none !important; color: #262030 !important; }}
    .st-key-porta_4 button {{ background-color: #D9C08A !important; border: none !important; color: #262030 !important; }}
    h1, h2, h3, .rotulo {{ font-family: Oswald, sans-serif; letter-spacing: .02em; }}
    .frase, .numero {{ font-family: Fraunces, serif; }}
    .rotulo {{ text-transform: uppercase; font-size: .85rem; color: {VERDE_PETROLEO}; }}
    .numero {{ font-size: 2.2rem; font-weight: 600; line-height: 1; }}
    .cartao {{ border: 1px solid {TINTA}; padding: 1rem; background: #FFFDF8; }}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def carregar():
    return pd.read_csv("data/processed/dispendio_ct_tratado.csv")


df = carregar()
sc = df[df["territorio"] == "Santa Catarina"]


def valor_2023(medida):
    linha = sc[(sc["ano"] == 2023) & (sc["medida"] == medida)]
    return float(linha["valor"].iloc[0])


def milhoes(v):
    return f"R$ {v/1e6:,.1f} mi".replace(",", "X").replace(".", ",").replace("X", ".")


def rodape_e_volta(chave):
    st.divider()
    esquerda, direita = st.columns([4, 1])
    with esquerda:
        st.caption(
            "Scout Journal · Edição C&T · Fonte: MCTI, série histórica fechada 2000–2023 · valores correntes"
        )
    with direita:
        if st.button("← Capa", key=chave, use_container_width=True):
            st.session_state.pagina = "capa"
            st.rerun()


if "pagina" not in st.session_state:
    st.session_state.pagina = "capa"

# ---------- CAPA ----------
if st.session_state.pagina == "capa":
    topo1, topo2 = st.columns([3, 1])
    with topo1:
        st.markdown(
            '<div style="font-family:Oswald;font-size:2rem;font-weight:600">SCOUT JOURNAL</div><div style="font-family:Fraunces;color:#DC2626;font-size:1.2rem">Onde o sinal vira decisão</div>',
            unsafe_allow_html=True,
        )
    with topo2:
        st.markdown(
            '<div style="border:2px solid #5B21B6;color:#5B21B6;font-family:Oswald;text-align:center;padding:.6rem">EDIÇÃO C&T</div>',
            unsafe_allow_html=True,
        )
    st.divider()
    esquerda, direita = st.columns([1.15, 1])
    with esquerda:
        st.markdown(
            '<div style="font-family:Oswald;font-size:3.6rem;line-height:.95;font-weight:600">O DISPÊNDIO<br>DE SANTA<br>CATARINA<br><span style="color:#5B21B6">EM C&T</span></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="frase" style="font-size:2rem">foi de R$ 904,8 milhões em 2023</p>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="frase" style="font-size:1.6rem;color:#262030;border-left:4px solid #DC2626;padding-left:.8rem">Mais recursos, menor peso relativo.</p>',
            unsafe_allow_html=True,
        )
        st.caption("Dispêndio estadual em C&T em Santa Catarina · SCTEC T3")
        st.caption("Fonte: MCTI · valores correntes")
    with direita:
        st.image("imagens/radar-cti.png", use_container_width=True)

    kpis = [
        ("Peso nas receitas", "1,53%", "pico 2,63% em 2009"),
        ("Posição 2023", "4ª de 5", "acima só do RS"),
        ("Salto 2008", "R$ 278,0 mi", "de R$ 83,3 mi em 2007"),
        ("Composição", "P&D 68%", "ACTC 32%"),
    ]
    for col, (rotulo, numero, apoio) in zip(st.columns(4), kpis):
        with col:
            st.markdown(
                f'<div class="cartao"><div class="rotulo" style="color:#5B21B6">{rotulo}</div><div class="numero">{numero}</div><div>{apoio}</div></div>',
                unsafe_allow_html=True,
            )

    st.write("")
    st.markdown(
        '<p class="rotulo" style="font-size:1.2rem;color:#262030">Explore a edição</p>',
        unsafe_allow_html=True,
    )
    portas = [
        "01 Trajetória",
        "02 Composição",
        "03 Ritmo",
        "04 Contexto",
        "Território e ecossistema",
    ]
    for i, (col, porta) in enumerate(zip(st.columns(5), portas)):
        with col:
            if st.button(porta, key=f"porta_{i}", use_container_width=True):
                st.session_state.pagina = (
                    porta.split(" ", 1)[-1] if porta[0].isdigit() else porta
                )
                st.rerun()
    st.divider()
    st.caption(
        "Scout Journal · Edição C&T · Fonte: MCTI, série histórica fechada 2000–2023 · valores correntes"
    )

# ---------- TRAJETÓRIA ----------
elif st.session_state.pagina == "Trajetória":
    if st.button("← Capa"):
        st.session_state.pagina = "capa"
        st.rerun()
    st.markdown(
        '<p class="rotulo" style="color:#5B21B6">Trajetória</p>', unsafe_allow_html=True
    )
    st.header("Evolução do dispêndio em C&T, 2000–2023")
    st.write(
        "O dispêndio estadual de Santa Catarina em C&T saiu de R$ 5,6 milhões correntes em 2000 para R$ 904,8 milhões em 2023. A trajetória tem três tempos: valores baixos e oscilantes até 2007, salto em 2008, de R$ 83,3 milhões para R$ 278,0 milhões, e crescimento quase contínuo depois, com retrações em 2016 e patamar entre 2017 e 2020, antes da aceleração final."
    )

    serie = sc[sc["medida"] == "CT"].sort_values("ano")
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=serie["ano"],
            y=serie["valor"] / 1e6,
            mode="lines",
            name="C&T",
            line=dict(color=ROXO, width=3),
            hovertemplate="%{x}: R$ %{y:.1f} mi<extra></extra>",
        )
    )
    fig.update_layout(
        paper_bgcolor=CREME,
        plot_bgcolor="#FFFDF8",
        xaxis_title="Ano",
        yaxis_title="R$ milhões correntes",
        font=dict(family="Oswald", color=TINTA),
        margin=dict(l=60, r=30, t=30, b=50),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.caption(
        "Valores correntes, sem correção da inflação. Salto de 2008 em aberto: esforço real, reclassificação ou cobertura."
    )
    rodape_e_volta("volta_trajetoria")

# ---------- DEMAIS PORTAS ----------
else:
    if st.button("← Capa"):
        st.session_state.pagina = "capa"
        st.rerun()
    pagina = st.session_state.pagina
    cores = {
        "Composição": "#A21C71",
        "Ritmo": "#0F766E",
        "Contexto": "#16A34A",
        "Território e ecossistema": "#92400E",
    }
    st.markdown(
        f'<p class="rotulo" style="color:{cores.get(pagina, "#5B21B6")}">{pagina}</p>',
        unsafe_allow_html=True,
    )

    def grafico(traces, eixo_y):
        fig = go.Figure()
        for nome, serie, cor, traco, largura in traces:
            fig.add_trace(
                go.Scatter(
                    x=serie["ano"],
                    y=serie["valor"],
                    mode="lines",
                    name=nome,
                    line=dict(color=cor, width=largura, dash=traco),
                    hovertemplate="%{x}: %{y:.2f}<extra>" + nome + "</extra>",
                )
            )
        fig.update_layout(
            paper_bgcolor=CREME,
            plot_bgcolor="#FFFDF8",
            xaxis_title="Ano",
            yaxis_title=eixo_y,
            font=dict(family="Oswald", color=TINTA),
            legend=dict(orientation="h", y=1.08),
            margin=dict(l=60, r=30, t=50, b=50),
        )
        st.plotly_chart(fig, use_container_width=True)

    if pagina == "Composição":
        st.header("P&D cresce, ACTC recua")
        st.write(
            "A divisão entre P&D e ACTC oscila muito nos primeiros anos, quando a base é pequena. Depois de 2008, acomoda-se perto do meio a meio por vários anos. A partir de 2017, a participação de P&D cresce, com salto em 2018, e chega a 68,2% em 2023, contra 39,3% em 2000. Em valores correntes, o ACTC recuou de R$ 356,3 milhões em 2014 para R$ 287,6 milhões em 2023, enquanto o P&D avançou de R$ 236,9 milhões para R$ 617,2 milhões. De 2019 a 2023, 88,7% do aumento do dispêndio total correspondeu ao P&D."
        )
        pd_ = sc[sc["medida"] == "PD"].sort_values("ano").copy()
        pd_["valor"] /= 1e6
        actc = sc[sc["medida"] == "ACTC"].sort_values("ano").copy()
        actc["valor"] /= 1e6
        grafico(
            [("P&D", pd_, "#A21C71", "dash", 3), ("ACTC", actc, "#EC4899", "solid", 3)],
            "R$ milhões correntes",
        )
        st.caption(
            "P&D = Pesquisa e Desenvolvimento. ACTC = Atividades Científicas e Técnicas Correlatas. C&T é a soma dos dois."
        )
        rodape_e_volta("volta_composicao")

    elif pagina == "Ritmo":
        st.header("Peso nas receitas: pico em 2009, recuo depois")
        st.write(
            "O percentual das receitas totais saiu de 0,10% em 2000, saltou para 2,41% em 2008 e atingiu o máximo da série em 2009, com 2,63%. Depois recuou até 1,32% em 2022, com recuperação para 1,53% em 2023. A leitura desse recuo exige cautela: entre 2012 e 2013, o dispêndio cresceu 13,8% em valores correntes, enquanto a receita total implícita no percentual cresceu 53,6%, o que sugere possível mudança de cobertura ou de definição da receita total na fonte. O percentual pode recuar porque a receita cresce mais que o gasto, e não porque o gasto é cortado."
        )
        ct = sc[sc["medida"] == "CT_PCRT"].sort_values("ano")
        pdp = sc[sc["medida"] == "PD_PCRT"].sort_values("ano")
        grafico(
            [("C&T", ct, ROXO, "solid", 3), ("P&D", pdp, "#A21C71", "dash", 2)],
            "% das receitas totais",
        )
        st.caption("ACTC não tem percentual das receitas na fonte; só C&T e P&D.")
        rodape_e_volta("volta_ritmo")

    elif pagina == "Contexto":
        st.header("Posição relativa: quarta entre cinco em 2023")
        st.write(
            "Pelo percentual das receitas totais, o Paraná sustenta o maior peso em C&T durante quase toda a série e o Rio Grande do Sul permanece bem abaixo dos demais. Santa Catarina começa no menor patamar, salta em 2008, ultrapassa a Região Sul como um todo e permanece acima da região de 2008 a 2021, empata em 2022 e fica abaixo em 2023, quando ocupa a quarta posição entre os cinco territórios comparados, acima apenas do Rio Grande do Sul."
        )
        traces = []
        for territorio in [
            "Paraná",
            "Rio Grande do Sul",
            "Região Sul",
            "Brasil — total dos governos estaduais",
        ]:
            serie = df[
                (df["territorio"] == territorio) & (df["medida"] == "CT_PCRT")
            ].sort_values("ano")
            traces.append((territorio, serie, "#9CA3AF", "solid", 1.5))
        serie_sc = sc[sc["medida"] == "CT_PCRT"].sort_values("ano")
        traces.append(("Santa Catarina", serie_sc, ROXO, "solid", 3.5))
        grafico(traces, "% das receitas totais")
        st.caption(
            "Brasil é o total dos governos estaduais, moldura de fechamento. Comparação pelo peso nas receitas, não por reais."
        )
        rodape_e_volta("volta_contexto")

    else:
        st.header(pagina)
        st.write(
            "Leitura longa de contexto: instituições, ecossistema e território. Esta porta leva ao relatório Território e ecossistema."
        )
        import base64

        with open("docs/territorio-e-ecossistema.pdf", "rb") as arquivo:
            pdf_bytes = arquivo.read()
        pdf_base64 = base64.b64encode(pdf_bytes).decode()
        st.markdown(
            f'<iframe src="data:application/pdf;base64,{pdf_base64}" width="100%" height="900" type="application/pdf"></iframe>',
            unsafe_allow_html=True,
        )
        st.download_button(
            "Baixar relatório Território e ecossistema (PDF)",
            pdf_bytes,
            file_name="territorio-e-ecossistema.pdf",
            mime="application/pdf",
        )
        rodape_e_volta("volta_territorio")
