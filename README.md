# Projeto Final — Dispêndio estadual em Ciência e Tecnologia em Santa Catarina

**Maria Laura Corrêa da Silva · T3 · Visualização de Dados e Business Intelligence**

![Fluxo da análise](imagens/fluxo_da_analise.jpeg)



---

## 📌 Navegação

| Investigação | Evidência | Entrega |
|---|---|---|
| [Objetivo](#-objetivo) | [Análise](#-análise) | [Aplicações de BI](#️-aplicações-de-bi) |
| [Pergunta](#-pergunta-de-investigação) | [Resultados](#-resultados) | [Comparação](#-comparação-entre-as-ferramentas) |
| [Escopo](#-escopo-e-resultados-esperados) | [Discussão e conclusão](#-discussão-e-conclusão) | [Links de entrega](#-links-de-entrega) |
| [Dados](#️-dados) | [Aplicação profissional](#-aplicação-profissional) | [Como executar](#️-como-executar) |
| [Modelagem](#️-modelagem) | [Limitações](#️-limitações-e-melhorias-futuras) | [Estrutura](#-estrutura) |
| [Metodologia](#-metodologia) | [Tecnologias](#️-tecnologias-e-ferramentas) | [Versionamento](#-versionamento) |
| [Glossário](#-glossário) | [Créditos e referências](#-créditos-e-referências) | [Licença](#-licença) |


[↑ Voltar à navegação](#-navegação)

---

## 🎯 Objetivo



Analisar a evolução do dispêndio do governo estadual de Santa Catarina em Ciência e Tecnologia (C&T) entre 2000 e 2023, a partir de dados públicos do Ministério da Ciência, Tecnologia e Inovação (MCTI).

**Por que importa:** quem decide e financia ciência em Santa Catarina precisa distinguir crescimento em reais correntes de peso relativo nas receitas. Sem essa régua, um valor recorde pode esconder participação menor no orçamento estadual e posição frágil frente aos vizinhos do Sul.

O projeto percorre o caminho completo — conhecimento da fonte, modelagem dimensional, banco SQLite, consultas SQL, análise exploratória em Python e duas frentes de BI, Streamlit e Looker Studio, respondendo à mesma pergunta. A análise é descritiva e não estabelece relações de causa e efeito. A inovação é o campo em que o tema se insere; os indicadores do núcleo medem C&T, não inovação diretamente.

> **Trajetória do projeto:** começou como proposta para o projeto avaliativo do Módulo 1, com a estruturação da fonte e a modelagem. Naquela etapa, o edital definiu um dataset específico (base de RH) e o projeto foi pausado. No Módulo 2, com tema livre, foi retomado e reestruturado como projeto final.


[↑ Voltar à navegação](#-navegação)

---

## 🔎 Pergunta de investigação



**Como se comportou, entre 2000 e 2023, o dispêndio estadual de Santa Catarina em Ciência e Tecnologia, e como ele se compara ao dos estados do Paraná e do Rio Grande do Sul e em relação à Região Sul como um todo?**

P&D é pesquisa e desenvolvimento; ACTC, atividades científicas e técnicas correlatas. Na base do MCTI, o dispêndio em C&T se divide nesses dois componentes.

“Estadual” é o dispêndio do **governo estadual**, incluindo suas instituições estaduais de ensino superior, levantado nos Balanços Gerais dos Estados — não todo o gasto realizado no território catarinense. Dispêndios federais e empresariais em Santa Catarina ficam fora do recorte, conforme as [notas metodológicas do MCTI](https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/recursos-aplicados/notas-metodologicas/recursos-aplicados-governos-estaduais-notas-metodologicas).

**Subperguntas:**

1. **Evolução** — Qual foi a trajetória do dispêndio entre 2000 e 2023, e em quais anos houve viradas, acelerações ou retrações?
2. **Composição** — Como o dispêndio se divide entre P&D e ACTC ao longo do tempo?
3. **Peso nas receitas** — Qual foi o peso do dispêndio em C&T e em P&D nas receitas totais do estado?
4. **Posição relativa** — Como Santa Catarina se posiciona frente aos estados do Paraná e do Rio Grande do Sul e em relação à Região Sul como um todo? O quadro se fecha com o Brasil — total dos governos estaduais — como referência nacional, para situar Santa Catarina em relação aos demais territórios.

Os valores monetários da base são correntes (nominais): em 24 anos, misturam esforço real com inflação. Por isso, a medida principal da evolução é o **percentual em relação às receitas totais**; os valores em R$ servem à composição P&D × ACTC e a comparações dentro do mesmo ano. Deflacionar com índice externo é possibilidade futura, que exigiria documentar uma segunda fonte.

**Recorte analítico:**

- **UF:** Santa Catarina, com os estados do Paraná e do Rio Grande do Sul ao lado, a Região Sul como um todo em volta e o Brasil — total dos governos estaduais — como quadro de fechamento
- **Tema:** dispêndio estadual em C&T, dividido em P&D e ACTC
- **Período:** 2000 a 2023 — a série termina em 2023, embora a publicação da base seja de 2025
- **Granularidade:** um indicador em determinado ano
- **Indicadores do núcleo:** lista explícita no ETL (detalhes em Modelagem); orçamento executado em P&D, pós-graduação e UDESC ficam como complemento
- **Público:** em camadas de aderência:
  - quem decide e financia — SCTI, FAPESC, Secretaria de Estado do Planejamento, prefeituras e agentes municipais do SC Mais Inovação;
  - quem produz conhecimento — UDESC, UFSC, IFSC, IFC, EPAGRI, Fundação CERTI;
  - quem observa e monitora — observatórios e centros de estudos de C&T e inovação, como o OTD do CGEE/MCTI, que transformam indicadores em leitura para política pública;
  - quem articula o ecossistema — ACATE e seus polos regionais, Rede Catarinense de Centros de Inovação, Sebrae/SC e associações comerciais com núcleos de inovação;
  - quem usa o ambiente para inovar — empresas de tecnologia e startups catarinenses.

### Contexto de campo

O contexto institucional detalhado será registrado em relatório próprio em `docs/territorio-e-ecossistema.pdf`, separado da evidência quantitativa da base do MCTI. Esta seção resume apenas o enquadramento necessário à leitura do projeto.


Este projeto nasce dentro do ecossistema catarinense de inovação, onde a autora se insere a partir do SCTEC, programa estadual de qualificação profissional executado pelo SENAI/SC, no qual desenvolve este trabalho. Em paralelo, o estado mantém o **SC Mais Inovação**, programa da Secretaria de Estado da Ciência, Tecnologia e Inovação (SCTI) voltado ao fortalecimento do ecossistema nas 21 microrregiões, com centros e agentes de inovação, conexão entre empresas, startups, academia e governo, financiamento, governança e mapeamento de demandas municipais.

São programas de naturezas diferentes: o SCTEC forma pessoas; o SC Mais Inovação articula o território. Este projeto se situa no encontro dos dois — uma análise de dados sobre o financiamento público da ciência catarinense, produzida dentro do próprio ecossistema que ela estuda.

Essas informações entram como **contexto qualitativo para a interpretação**, sem serem incorporadas à série do MCTI como dados quantitativos: de um lado, o que os dados públicos mostram sobre o dispêndio em C&T; do outro, como a política de inovação está sendo apresentada e operacionalizada no território.


[↑ Voltar à navegação](#-navegação)

---

## 🎯 Escopo e resultados esperados



**O que será analisado:** as quatro subperguntas acima, a partir dos indicadores estaduais da base do MCTI.

**Entregas pretendidas:** base tratada única e reproduzível, notebooks de EDA e estatística, aplicação Streamlit publicada e painel Looker Studio respondendo à mesma pergunta, resultados com evidências indicadas e discussão que diferencie observação, hipótese e recomendação.

**O que não será tratado:** causalidade entre investimento e resultados econômicos ou sociais; avaliação de impacto de políticas públicas; comparação entre estados em valores absolutos — a posição relativa usa o percentual das receitas totais; soma de indicadores de tipos diferentes para fabricar um total que a fonte não oferece.


[↑ Voltar à navegação](#-navegação)

---

## 🗂️ Dados



- **Instituição:** Ministério da Ciência, Tecnologia e Inovação — MCTI
- **Base:** Indicadores Nacionais de Ciência, Tecnologia e Inovação
- **Arquivo:** `data/INDICADORES_CeT_PUB_2025.xlsx`
- **Fonte oficial:** https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores
- **Página em dados abertos:** https://www.gov.br/mcti/pt-br/acesso-a-informacao/dados-abertos/dados-abertos/paginas/indicadores-nacionais-de-ciencia-tecnologia-e-inovacao
- **Responsável pela publicação:** Coordenação de Indicadores de Ciência e Tecnologia (COICT) — CGDI/DGIT/SEXEC/MCTI
- **Periodicidade:** anual; a publicação 2025 reúne os dados publicados pelo MCTI até dezembro de 2025
- **Data de acesso:** 21 de agosto de 2026
- **Licença e termos de uso:** base pública de dados abertos do MCTI, aberta desde o primeiro Plano de Dados Abertos do Ministério (2016–2018), de livre utilização, consumo e cruzamento, com citação da fonte, no âmbito da Lei de Acesso à Informação (Lei nº 12.527/2011) e da Política de Dados Abertos do Poder Executivo Federal (Decreto nº 8.777/2016). Não foi localizada licença nomeada específica para esta base; nenhum selo de licença é declarado além dessas condições.
- **Método de captura:** download do arquivo público em Excel a partir da página oficial. Sem API, paginação, scraping ou coleta recorrente — uma fotografia única da base. Os filtros do recorte são aplicados depois, no ETL; a conferência de integridade (abas, campos, períodos e faltantes) é feita no conhecimento da fonte.

A base não contém dados pessoais. O arquivo `docs/referencias/MCTI/Leiame.txt` é o leiame oficial que a acompanha.

**Série histórica fechada, 2000–2023, fonte única MCTI:** trata-se de série encerrada no recorte analisado, sem atualização contínua; por isso os painéis informam fonte, período e valores correntes, e não data de última atualização. **Por que uma única fonte:** os Indicadores do MCTI são a série oficial brasileira de dispêndio em C&T, com metodologia documentada e comparabilidade entre estados e ao longo do tempo — o que a pergunta exige. As fontes primárias dessa consolidação não são refeitas aqui (Balanços Gerais, levantamentos das secretarias, dados de receitas), pois isso perderia a padronização que permite comparar SC, PR, RS, Sul e o total dos governos estaduais do mesmo jeito. Em verificação de 12 de dezembro de 2026, o SC Mais Inovação disponibilizava guias e números de atividade, sem relatório ou base aberta de dispêndio em C&T; por isso entra como contexto qualitativo, não como fonte quantitativa concorrente.

Estruturas centrais:

| Estrutura | Conteúdo |
| --- | --- |
| `INDICADORES` | Catálogo de indicadores e metadados |
| `INDICADORES_VALOR` | Valores anuais de cada indicador |

A ligação entre elas é a coluna `INDICADOR`. As estruturas auxiliares (`TABELA_UF`, `TABELA_UNIVERSIDADE`, `TABELAS` e `ESTUDO`) foram analisadas e não promovidas ao modelo principal, por não haver chave de ligação direta com a tabela fato que justificasse sua promoção a dimensões analíticas neste recorte.


[↑ Voltar à navegação](#-navegação)

---

## 🏗️ Modelagem



Star Schema simplificado, adequado à pergunta de investigação:

```mermaid
erDiagram
    DIM_INDICADOR ||--o{ FATO_INDICADORES_VALOR : "indicador"
    DIM_ANO ||--o{ FATO_INDICADORES_VALOR : "ano"
    DIM_TERRITORIO ||--o{ FATO_INDICADORES_VALOR : "territorio"

    DIM_INDICADOR {
        TEXT INDICADOR PK
        TEXT DESCRICAO_INDICADOR
        TEXT TIPO_INDICADOR
        TEXT GRUPO_INDICADOR
        TEXT FONTE_INDICADOR
        TEXT ELABORACAO_INDICADOR
        TEXT NOTAS_ESPECIFICAS
        TEXT LINK_NOTAS_METODOLOGICAS
    }

    DIM_ANO {
        INTEGER ANO PK
    }

    DIM_TERRITORIO {
        TEXT TERRITORIO PK
        TEXT NOME_TERRITORIO
        TEXT TIPO_TERRITORIO
        TEXT REGIAO
    }

    FATO_INDICADORES_VALOR {
        INTEGER ANO FK
        TEXT INDICADOR FK
        TEXT TERRITORIO FK
        REAL VALOR
    }
```

- **Fato:** `FATO_INDICADORES_VALOR` — grão de um indicador em determinado ano, métrica `VALOR`, chave lógica `ANO + INDICADOR`. O território é determinado pelo indicador, por isso a chave continua única mesmo com `TERRITORIO` como FK.
- **Dimensões:** `DIM_INDICADOR` (atributos de interpretação de cada indicador), `DIM_ANO` (evolução no tempo) e `DIM_TERRITORIO` (SC, PR e RS como estados, Região Sul como agregado regional e Brasil — total dos governos estaduais — como total estadual, com o nível declarado em `TIPO_TERRITORIO` e derivada do código do indicador na transformação do ETL).

O campo `VALOR` é numérico e sua interpretação depende de `TIPO_INDICADOR` (`Numero`, `Percentual`, `Valor_Corrente_BRL`, `Valor_Corrente_USD`, `Valor_Deflacionada_BRL`). Valores de tipos diferentes não são somados entre si. A carga do XLSX para o SQLite é feita por `carga_sqlite.py`; as colunas do banco são em maiúsculas, como no diagrama.

**Onde está Santa Catarina no modelo?** Na fonte, a UF está codificada no próprio indicador, no padrão `..._REG_<região>_<UF>` (ex.: `DISP_EST_CT_REG_S_SC`). O ETL usa uma **lista explícita de 25 indicadores** — não um filtro por sufixo: 5 de Santa Catarina (C&T, P&D e ACTC em valor corrente, mais C&T e P&D em percentual das receitas totais) e os mesmos 5 para Paraná, Rio Grande do Sul, Região Sul e Brasil — total dos governos estaduais. O Brasil entra como quadro de fechamento, no mesmo conceito estadual dos demais territórios: soma dos governos estaduais a partir dos Balanços Gerais, sem dispêndio federal ou empresarial. Na inspeção da base, os 25 códigos foram conferidos no catálogo e na tabela de valores: série completa de 2000 a 2023, 600 registros, sem faltantes e sem duplicados. A nomenclatura da fonte tem duas particularidades registradas: a Região Sul usa o sufixo `_REG_S` e o percentual das receitas do total estadual usa `_TOT_PCRT`. O catálogo tem oito indicadores catarinenses do grupo `Estadual`, com série de 2000 a 2023; os três restantes (orçamento executado em P&D, pós-graduação e UDESC) ficam como complemento, fora do núcleo.


[↑ Voltar à navegação](#-navegação)

---

## 🧭 Metodologia



**Fonte → conhecimento da base → arquitetura → modelagem → SQL → análise exploratória → tratamento → visualização → insights**

Princípio orientador: **pergunta → dado → estrutura → consulta → análise → evidência → interpretação**.

As consultas SQL relacionam as estruturas do modelo, aplicam o recorte, organizam a série temporal, agregam e investigam variações. O tratamento parte da análise exploratória, com transformações documentadas e sem alterar a fonte original. A contextualização de campo entra depois dos resultados quantitativos: **resultado quantitativo → contexto de campo → insight**.


[↑ Voltar à navegação](#-navegação)

---

## 🛠️ Tecnologias e ferramentas



| Ferramenta | Função no projeto |
| --- | --- |
| Python | ETL, análise e aplicação |
| Pandas | Leitura, tratamento e exploração dos dados |
| SQL | Consultas ao modelo dimensional |
| SQLite | Banco local do modelo dimensional |
| Beekeeper Studio | Inspeção do banco SQLite |
| Seaborn | Visualizações da EDA |
| Plotly | Gráficos interativos da aplicação Streamlit |
| Streamlit | Aplicação de BI publicada (exploração da investigação) |
| Looker Studio | Painel em ferramenta proprietária (síntese visual dos achados) |
| Git / GitHub | Versionamento e publicação do repositório |
| VS Code | Ambiente de desenvolvimento do projeto |

A ferramenta proprietária escolhida é o Looker Studio: gratuita, integrada ao ecossistema Google e adequada a painéis de síntese compartilháveis por link.

Documentação oficial: [Python](https://docs.python.org/pt-br/3/) · [Pandas](https://pandas.pydata.org/docs/) · [SQLite](https://www.sqlite.org/docs.html) · [Seaborn](https://seaborn.pydata.org/) · [Streamlit](https://docs.streamlit.io/) · [Plotly](https://plotly.com/python/) · [Looker Studio](https://support.google.com/looker-studio)

### Declaração de uso de IA generativa

O desenvolvimento deste projeto contou com o apoio de ferramentas de IA generativa — ChatGPT (OpenAI), Muse (Meta) e Claude (Anthropic) — utilizadas entre ago/2026 e jan/2027, e integradas ao fluxo de trabalho em diferentes etapas: organização do repositório, adequação e conferência de conformidade com o edital, documentação, exploração e discussão de alternativas analíticas, revisão de código e apoio à interpretação.

As ferramentas foram utilizadas como recursos de assistência, exploração e interlocução, sem substituir o conhecimento técnico, a avaliação crítica ou o julgamento da autora. As decisões metodológicas e analíticas, a seleção e validação das evidências e a interpretação dos resultados permaneceram sob sua responsabilidade.

O código e os textos sugeridos por IA foram revisados, testados e adaptados pela autora. Os números foram conferidos contra o notebook de análise e a fonte MCTI, e links e datas foram verificados manualmente. A postura de uso crítico da IA dialoga com a seção “Uso crítico da IA” da pesquisa da autora citada em Produção própria relacionada.

[↑ Voltar à navegação](#-navegação)

---

## 📊 Análise

Medidas estatísticas utilizadas e como lê-las: médias por janela, 2000–2023 e 2008–2023, descrevem nível médio sem apagar a trajetória; mediana de crescimento resume variação típica sem deixar um salto dominar; participação P&D/ACTC mostra composição dentro do mesmo ano; variação em pontos percentuais compara percentuais das receitas sem confundir com variação percentual.



O conhecimento da base está no notebook [`notebooks/01_conhecer_dados.ipynb`](notebooks/01_conhecer_dados.ipynb) e a análise exploratória no [`notebooks/02_eda.ipynb`](notebooks/02_eda.ipynb), organizado em um bloco por subpergunta, com pergunta, código, gráfico e leitura. As consultas SQL que respondem às mesmas subperguntas sobre o modelo dimensional estão em [`sql/consultas.sql`](sql/consultas.sql).

A análise exploratória contempla:

- estrutura e dimensões das tabelas do MCTI;
- tipos das variáveis e primeiro contato com os registros;
- valores ausentes e duplicidades;
- conferência dos 25 indicadores do escopo e da série completa;
- comportamento temporal e variações relevantes;
- composição entre P&D e ACTC;
- peso do dispêndio nas receitas totais;
- posição relativa entre estados, Região Sul e total dos governos estaduais.

### Visualizações

**Escolhas de visualização.** A linguagem visual foi concebida para manter unidade entre os gráficos e favorecer a identificação dos padrões relevantes em cada dimensão da análise. A diferenciação das séries combina recursos cromáticos, estilos de traço e identificação direta, evitando que a interpretação dependa exclusivamente da percepção das cores. Títulos descritivos, unidades de medida, fontes e referências temporais contextualizam cada representação. Ressalvas que afetam a interpretação dos resultados, como valores correntes, períodos de base reduzida e possíveis alterações na composição da receita da fonte, são incorporadas aos próprios gráficos. Nas comparações territoriais, a hierarquia visual destaca Santa Catarina, preservando os demais territórios como referência comparativa.


[↑ Voltar à navegação](#-navegação)

---

## 📈 Resultados



Resultados da análise exploratória. A evidência de cada achado está no notebook `notebooks/02_eda.ipynb`.

### Santa Catarina em marcos da série

| Ano | C&T (R$ milhões correntes) | P&D | ACTC | P&D no total | C&T nas receitas totais |
|---|---:|---:|---:|---:|---:|
| 2000 | 5,6 | 2,2 | 3,4 | 39,3% | 0,10% |
| 2007 | 83,3 | 65,5 | 17,9 | 78,6% | 0,90% |
| 2008 | 278,0 | 96,1 | 181,9 | 34,6% | 2,41% |
| 2009 | 302,4 | 138,8 | 163,6 | 45,9% | **2,63%**, máximo da série |
| 2022 | 780,9 | 494,1 | 286,8 | 63,3% | 1,32% |
| 2023 | **904,8** | 617,2 | 287,6 | **68,2%** | 1,53% |

> Os valores em reais são correntes. A leitura no tempo usa o percentual das receitas totais; os valores em R$ servem à composição e à comparação no mesmo ano.

### Evolução

O dispêndio estadual de Santa Catarina em C&T saiu de R$ 5,6 milhões correntes em 2000 para R$ 904,8 milhões em 2023. A trajetória tem três tempos: valores baixos e oscilantes até 2007, salto em 2008, de R$ 83,3 milhões para R$ 278,0 milhões, e crescimento quase contínuo depois, com retrações em 2016 e patamar entre 2017 e 2020, antes da aceleração final.

![Evolução do dispêndio estadual de Santa Catarina em C&T em valores correntes, 2000 a 2023](imagens/evolucao-dispendio.png)

### Composição

A divisão entre P&D e ACTC oscila muito nos primeiros anos, quando a base é pequena: P&D varia de 90,1% do total em 2001 a 31,1% em 2004. Depois de 2008, a divisão se acomoda perto do meio a meio por vários anos. A partir de 2017, a participação de P&D cresce, com um salto em 2018, e chega a 68,2% em 2023, contra 39,3% em 2000. Em valores correntes, o ACTC recuou de R$ 356,3 milhões em 2014 para R$ 287,6 milhões em 2023, enquanto o P&D avançou de R$ 236,9 milhões para R$ 617,2 milhões no mesmo intervalo. De 2019 a 2023, 88,7% do aumento do dispêndio total correspondeu ao P&D; de 2022 para 2023, 99,4%. A soma de P&D e ACTC difere do total em até R$ 100 mil em alguns anos, diferença compatível com o arredondamento da fonte e registrada na verificação do ETL.

![Composição do dispêndio de Santa Catarina entre P&D e ACTC, 2000 a 2023](imagens/composicao-pd-actc.png)

### Peso nas receitas

O percentual das receitas totais saiu de 0,10% em 2000, saltou para 2,41% em 2008 e atingiu o máximo da série em 2009, com 2,63%. Depois recuou até 1,32% em 2022, com recuperação para 1,53% em 2023. A leitura desse recuo exige cautela: entre 2012 e 2013, o dispêndio cresceu 13,8% em valores correntes, enquanto a receita total implícita no percentual cresceu 53,6%, o que sugere possível mudança de cobertura ou de definição da receita total na fonte. A mesma receita implícita também salta em 2013 nos demais territórios, 31,5% na Região Sul, 29,6% no Paraná, 23,0% no Rio Grande do Sul e 22,4% no total dos governos estaduais, bem acima da mediana anual de cada um, em torno de 10% ao ano. Em Santa Catarina, a alta chega a aproximadamente 5,6 vezes sua mediana de 9,5%, o que reforça a hipótese de alteração na série da fonte, embora não permita identificar sua causa. O percentual pode recuar porque a receita cresce mais que o gasto, e não porque o gasto é cortado.

![Peso do dispêndio em C&T e P&D nas receitas totais de Santa Catarina, 2000 a 2023](imagens/peso-nas-receitas.png)

### Posição relativa

A posição relativa é lida em duas janelas, sempre identificadas: a média de **2000–2023**, que considera toda a série histórica, e a média de **2008–2023**, que considera o período posterior ao salto catarinense de 2008, quando Santa Catarina muda de patamar. As duas médias não são intercambiáveis: a primeira carrega os anos de base pequena, a segunda descreve o comportamento depois da quebra.

| Território | Peso médio de C&T nas receitas, 2000–2023 (série completa) |
|---|---:|
| Paraná | 2,35% |
| Brasil — total dos governos estaduais | 1,86% |
| Santa Catarina | 1,49% |
| Região Sul como um todo | 1,40% |
| Rio Grande do Sul | 0,60% |

Na média de **2008–2023** (período posterior ao salto catarinense), o peso médio foi de 2,35% no Paraná, 1,94% no total dos governos estaduais, 1,93% em Santa Catarina, 1,50% na Região Sul e 0,63% no Rio Grande do Sul.

Pelo percentual das receitas totais, o Paraná sustenta o maior peso em C&T durante quase toda a série e o Rio Grande do Sul permanece bem abaixo dos demais. Santa Catarina começa no menor patamar, salta em 2008, ultrapassa a Região Sul como um todo e permanece acima da região de 2008 a 2021, empata em 2022 e fica abaixo em 2023, quando ocupa a quarta posição entre os cinco territórios comparados, acima apenas do Rio Grande do Sul. O salto de 2008 aparece só em Santa Catarina: os demais territórios não apresentam quebra naquele ano, o que aponta para um fenômeno estadual, a investigar em contexto, sem inferir causalidade.

![Peso do dispêndio em C&T nas receitas de Santa Catarina, Paraná, Rio Grande do Sul, Região Sul e total dos governos estaduais, 2000 a 2023](imagens/posicao-relativa.png)

### Insight

O valor em reais, isoladamente, não explica o esforço do estado em ciência e tecnologia.

Em reais correntes, o dispêndio cresce quase sem parar. No peso nas receitas, a prioridade relativa foi maior no fim dos anos 2000 do que em 2023: mais dinheiro, menor parcela das receitas. Diante de um número absoluto, as perguntas são de quanto, comparado com quando e comparado com quem.


[↑ Voltar à navegação](#-navegação)

---

## 💬 Discussão e conclusão

A pergunta foi como se comportou, entre 2000 e 2023, o dispêndio estadual de Santa Catarina em Ciência e Tecnologia, e como ele se compara ao Paraná, ao Rio Grande do Sul e à Região Sul. A resposta, em uma frase, é a manchete deste trabalho: mais recursos em valores correntes, menor peso relativo nas receitas. Em 2023, o dispêndio foi de R$ 904,8 milhões correntes e 1,53% das receitas totais, abaixo do pico de 2,63% em 2009 e da Região Sul no mesmo ano, 1,59%. Essa diferença entre volume e peso relativo é a principal chave de leitura do estudo.

**Interpretação e limites.** A trajetória apresenta descontinuidades que não podem ser explicadas apenas pelos indicadores disponíveis. O salto de 2008 permanece sem causa identificada: pode refletir esforço real, reclassificação ou mudança de cobertura. Em 2013, o dispêndio subiu 13,8% e o crescimento da receita implícita foi de 53,6%, aproximadamente 5,6 vezes a mediana anual de crescimento de 9,5% observada no período, com altas semelhantes nos demais territórios, o que sugere, sem provar, mudança de cobertura ou de definição da receita. São sinais que justificam investigação adicional e cautela na comparação temporal, não atribuição de causas. Esta análise descritiva não estabelece causalidade, não mede impacto de políticas e não avalia programas posteriores ao fim da série.

**Contexto.** O número não mora sozinho. O dispêndio estadual em C&T ganha significado quando lido no território e no ecossistema de ciência, tecnologia e inovação de Santa Catarina: quem decide, quem financia, quem produz conhecimento, quem articula e onde cada ator se posiciona nesse mapa. Esse aprofundamento, com observação, registro institucional e interpretação separados, está no relatório *Território e ecossistema*. O contexto não substitui a evidência da série histórica nem autoriza concluir relação entre crescimento do setor e dispêndio público.

**Conclusão e recomendação.** A investigação deixa uma referência para leituras futuras: acompanhar o volume de recursos é importante, mas compreender sua participação nas receitas e sua distribuição entre P&D e ACTC oferece perspectiva mais consistente. Para quem decide e financia, ficam três perguntas diante de qualquer número: quanto, comparado com quando e comparado com quem? Quando a série do MCTI avançar para além de 2023, será prudente parear o dispêndio com o contexto institucional e econômico no mesmo ano, sem inferir causalidade. Até lá, este trabalho deixa a linha de base: a trajetória que antecede as políticas recentes e permite, no futuro, observar o movimento com a mesma régua.


[↑ Voltar à navegação](#-navegação)

---

## 🏢 Aplicação profissional



Em ambiente profissional, este pipeline serviria como rotina anual de leitura do financiamento estadual em C&T, não como painel vivo. A cada nova publicação do MCTI, uma pessoa responsável baixaria a base, preservaria a versão anterior com nome datado, rodaria o ETL e só liberaria painéis e relatório depois de conferir indicadores, territórios e eventuais quebras de série. Também verificaria mudanças nas definições, na metodologia e na cobertura dos indicadores, para garantir que comparações entre diferentes edições da base fossem consistentes.

O acesso seria separado por função: edição restrita a quem mantém, leitura pública ou interna conforme a organização, credenciais fora do código e nenhum dado interno misturado à série pública sem registro de origem. Mudanças em indicadores, manchetes ou conclusões passariam por revisão analítica, com fonte, data e motivo documentados.

O valor potencial é transformar publicação anual em leitura comparável para decisão, sem depender de memória individual. Os riscos são mudança de definição na fonte, leitura causal indevida, mistura de dado interno sem origem registrada e painel desatualizado apresentado como atual.

Mantida essa governança, a troca de ferramenta não muda a investigação. O que se preserva é a régua: quanto, comparado com quando e comparado com quem.


[↑ Voltar à navegação](#-navegação)

---

## 🖥️ Aplicações de BI



As duas aplicações de BI respondem à mesma pergunta, a partir da mesma base tratada: Looker Studio, painel de decisão; Streamlit, ambiente de exploração.

- **Streamlit:** [Scout Journal · Edição C&T](https://scout-journal-ct.streamlit.app)
- **Looker Studio:** [Dispêndio estadual em C&T — Santa Catarina](https://datastudio.google.com/reporting/3bfbe4c6-4d86-4826-b46b-569e0325c844)

**Streamlit, funcionalidades e navegação:** capa Scout Journal com manchete, radar e indicadores; portas 01 Trajetória, 02 Composição, 03 Ritmo e 04 Contexto com texto, gráfico interativo e ressalva; porta Território e ecossistema com relatório em PDF para leitura e download; botão voltar à capa ao fim de cada porta. Fonte, período e valores correntes aparecem no rodapé.

**Looker Studio, funcionalidades e navegação:** página única com cartões de 2023 e blocos Trajetória, Composição, Ritmo e Contexto; seletor de período no topo; clicar em um ano filtra a página inteira, desfazer no X da etiqueta. Cartões fixos de 2023 podem mostrar ausência de dados quando outro ano está filtrado.


[↑ Voltar à navegação](#-navegação)

---

## ⚖️ Comparação entre as ferramentas

### Looker Studio — experiência hands-on

Desenvolvi um painel de consulta com indicadores de 2023 e quatro dimensões analíticas. A experiência envolveu conexão de fontes, configuração de filtros, campos calculados, formatação de percentuais e interações. A ferramenta facilita a construção e o compartilhamento de painéis sem exigir programação, mas a personalização depende dos componentes disponíveis na plataforma. Utilizei a modalidade gratuita.

### Streamlit — experiência code-on

Em Python, desenvolvi o Scout Journal · Edição C&T, com capa, indicadores, navegação e relatório incorporado, utilizando a mesma base tratada. O código ampliou meu controle sobre interface, identidade visual e narrativa. Os commits permitem acompanhar as alterações. Em contrapartida, cada ajuste exige edição, testes, gerenciamento de dependências e nova publicação.

### O que a experiência revelou

O Looker mostrou-se mais adequado à consulta rápida de indicadores e ao compartilhamento com diferentes públicos. O Streamlit ofereceu maior liberdade para construir uma experiência de exploração guiada e com identidade própria. Essa liberdade exige planejamento e controle de escopo: sem limites definidos, os ajustes podem se multiplicar. Nas duas aplicações, a definição prévia da pergunta, das dimensões e da hierarquia da informação orientou o desenvolvimento.

A escolha depende do propósito, do nível de personalização desejado e dos recursos disponíveis para manutenção e publicação.

| Critério | Looker Studio | Streamlit |
|---|---|---|
| Tempo e esforço | Construção visual mais rápida; esforço concentrado em fontes, filtros e formatação | Mais tempo de construção e testes; esforço em código, dependências e publicação |
| Flexibilidade e personalização | Limitada aos componentes e às fontes da plataforma | Ampla: interface, identidade visual, narrativa e comportamento definidos em código |
| Curva de aprendizado | Ferramenta proprietária, fontes, filtros e campos calculados | Python, código, testes e publicação |
| Custo e licença | Gratuito neste projeto, conta Google | Gratuito neste projeto, Community Cloud |
| Dependência do fornecedor | Ecossistema Google e componentes da plataforma | Plataforma de hospedagem e bibliotecas Python |
| Versionamento | Painel não vai para o Git; link e capturas em `bi/` | Código, base e relatório versionados por commits |
| Reprodutibilidade | Depende da base tratada e da documentação do processo | Repositório reproduz aplicação a partir da base tratada |
| Governança e segurança | Permissões de compartilhamento por link, leitura pública | Repositório público, sem credenciais no código |
| Quando escolher | Consulta rápida e compartilhamento com diferentes públicos | Narrativa, identidade editorial e exploração guiada |


[↑ Voltar à navegação](#-navegação)

---

## ▶️ Como executar



Pré-requisitos: Python 3.x e Git.

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
python src/transform.py
python carga_sqlite.py
streamlit run app.py
```

Sem credenciais, sem `.env`: a aplicação lê apenas arquivos versionados do repositório.

O `src/transform.py` lê `data/INDICADORES_CeT_PUB_2025.xlsx`, aplica o recorte dos 25 indicadores por lista explícita e grava a base tratada em `data/processed/dispendio_ct_tratado.csv`, a mesma lida pela EDA, pelo Streamlit e pelo Looker Studio. Decisões do ETL registradas: 51 registros ausentes na fonte foram excluídos por não tocarem os 25 indicadores do núcleo, 27 sem indicador e 24 sem valor; tipos foram padronizados, duplicidades verificadas e a lista explícita de indicadores define o recorte, sem inferir inclusão por nome parecido. A base tratada final tem 600 registros completos, 2000–2023, sem faltantes nem duplicados no recorte.

O `carga_sqlite.py` lê a mesma planilha e gera o banco SQLite em `data/`, com `DIM_INDICADOR`, `DIM_ANO` e `FATO_INDICADORES_VALOR`. A `DIM_TERRITORIO` é derivada na transformação (`src/transform.py`), não na carga. O banco é regenerável e não é versionado.


[↑ Voltar à navegação](#-navegação)

---

## ⚠️ Limitações e melhorias futuras



- A análise é descritiva e não estabelece causalidade.
- A série termina em 2023, embora a publicação da base seja de 2025. Há um desencontro de calendário com o contexto: o SC Mais Inovação foi lançado em 2024 e o SCTEC em dezembro de 2025, com turmas a partir de 2026 — nenhum gasto desses programas aparece nos dados. O projeto lê a trajetória que os antecede: a linha de base para leituras futuras da série, sem avaliar efeitos ou impacto dos programas.
- Os valores monetários são correntes (nominais); a evolução é lida pelo percentual das receitas totais, e os valores em R$ servem à composição e à comparação no mesmo ano.
- Comparar estados em valores absolutos seria injusto pelo tamanho diferente de cada um; a posição relativa usa o percentual das receitas totais.
- Dispêndio em C&T não é investimento em educação: o ensino básico e médio da rede estadual é despesa da função orçamentária Educação e fica fora desta régua. O levantamento do MCTI capta secretarias de C&T, fundações de amparo à pesquisa, institutos de pesquisa, universidades estaduais e projetos da função Ciência e Tecnologia; o ensino superior entra pela parcela de pesquisa e pós-graduação.
- A interpretação de cada valor depende do tipo do indicador; valores correntes e deflacionados não são diretamente comparáveis sem tratamento.
- Santa Catarina está dentro da Região Sul e do total dos governos estaduais do Brasil; os agregados não são territórios independentes para soma ou comparação como se fossem pares.
- O contexto de campo é qualitativo e não substitui a evidência da série histórica.
- <!-- Completar com lacunas de dados, possíveis vieses e limitações observadas na análise. -->

**Melhorias futuras:** <!-- melhorias técnicas e análises futuras. --> Uma delas já está desenhada: quando a série do MCTI avançar para além de 2023, cruzar o dispêndio com o movimento das políticas públicas que hoje são apenas contexto — SC Mais Inovação, SCTEC e os centros de inovação nas microrregiões. É “subir o drone e observar o movimento”: sair da série isolada e enxergar o ecossistema inteiro, com o financiamento de um lado e a articulação territorial do outro, sem inferir causalidade entre eles.


[↑ Voltar à navegação](#-navegação)

---

## 📁 Estrutura



```text
05_Projeto_Final_MariaLauraDaSilva_T3/
├── bi/
│   ├── looker-studio.md
│   └── capturas/
│       ├── looker-trajetoria.png
│       ├── looker-composicao-ritmo.png
│       └── looker-contexto.png
├── data/
│   ├── processed/
│   │   └── dispendio_ct_tratado.csv
│   └── INDICADORES_CeT_PUB_2025.xlsx
├── docs/
│   ├── territorio-e-ecossistema.pdf
│   └── referencias/
│       └── MCTI/
│           └── Leiame.txt
├── imagens/
│   ├── composicao-pd-actc.png
│   ├── evolucao-dispendio.png
│   ├── fluxo_da_analise.jpeg
│   ├── peso-nas-receitas.png
│   ├── posicao-relativa.png
│   └── radar-cti.png
├── notebooks/
│   ├── 01_conhecer_dados.ipynb
│   └── 02_eda.ipynb
├── sql/
│   └── consultas.sql
├── src/
│   ├── extract.py
│   └── transform.py
├── .gitignore
├── app.py
├── carga_sqlite.py
├── README.md
└── requirements.txt
```


[↑ Voltar à navegação](#-navegação)

---

## 🌿 Versionamento



Commits pequenos e mensagens objetivas, separados por etapa. A história do repositório registra a origem no Módulo 1, a pausa e a retomada como projeto final do Módulo 2.

**Branches:** `develop` é a branch de trabalho; cada etapa nasce numa branch própria (`feature/conhecer-dados`, `feature/etl`, `feature/eda`, `feature/streamlit`, `feature/looker`) e é integrada à `develop` ao fechar; `main` é a branch estável de entrega, atualizada a partir da `develop` nos marcos do projeto.


[↑ Voltar à navegação](#-navegação)

---

## 📖 Glossário



| Sigla | Significado |
| --- | --- |
| **C&T** | Ciência e Tecnologia — o total medido neste projeto: P&D + ACTC |
| **P&D** | Pesquisa e Desenvolvimento — criar conhecimento novo ou aplicá-lo para criar algo novo |
| **ACTC** | Atividades Científicas e Técnicas Correlatas — formação, divulgação, serviços técnicos e a infraestrutura que sustenta a pesquisa |
| **CT&I** | Ciência, Tecnologia e Inovação — o campo mais amplo em que o tema se insere |
| **PCRT** | Percentual em relação às receitas totais do estado — a medida de esforço usada na evolução e na comparação entre estados |
| **MCTI** | Ministério da Ciência, Tecnologia e Inovação — fonte dos dados |
| **COICT** | Coordenação de Indicadores de Ciência e Tecnologia do MCTI — responsável pela publicação da base |
| **ETL** | Extract, Transform, Load — extração, transformação e carga dos dados |
| **EDA** | Análise exploratória de dados |
| **BI** | Business Intelligence — visualização e painéis de indicadores |
| **UF** | Unidade da Federação |


[↑ Voltar à navegação](#-navegação)

---

## 🙏 Créditos e referências



**Fonte e método**

- **BRASIL. Ministério da Ciência, Tecnologia e Inovação (MCTI).** *Indicadores Nacionais de Ciência, Tecnologia e Inovação*. Base `INDICADORES_CeT_PUB_2025.xlsx`, publicação de 2025. Disponível em: https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores. Acesso em: 21 ago. 2026.
- **Notas metodológicas dos recursos aplicados pelos governos estaduais:** https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/recursos-aplicados/notas-metodologicas/recursos-aplicados-governos-estaduais-notas-metodologicas. Acesso em: 12 dez. 2026.

**Programas de contexto**

- **SC Mais Inovação (21 microrregiões, agentes e centros de inovação):** SCTI — https://www.scti.sc.gov.br/ e Guia Executivo do DemandaSC, https://www.scmaisinovacao.scti.sc.gov.br/materiais/guia_demandasc.pdf. Acesso em: 12 dez. 2026.
- **SCTEC (programa estadual de qualificação profissional executado pelo SENAI/SC):** https://sctec.scti.sc.gov.br/. Acesso em: 12 dez. 2026.
- **Datas de lançamento:** SC Mais Inovação, outubro de 2024 — https://ciasc.sc.gov.br/sc-mais-inovacao-ciasc-prestigia-lancamento-do-programa-do-governo-do-estado-que-visa-ampliar-rede-de-centros-de-inovacao/ ; SCTEC, dezembro de 2025, turmas a partir de 2026 — https://fiesc.com.br/pt-br/imprensa/governo-do-estado-oferece-155-mil-vagas-gratuitas-em-cursos-de-tecnologia-e-ia. Acesso em: 12 dez. 2026.

**Fontes do relatório Território e ecossistema**

O relatório `docs/territorio-e-ecossistema.pdf` traz lista própria de referências. As fontes de contexto nele utilizadas incluem:

- **Observatório ACATE 2026:** https://www.acate.com.br/noticias/observatorio-acate-2026-santa-catarina-se-torna-segundo-maior-polo-de-empregos-em-tecnologia-do-brasil/. Acesso em: 22 dez. 2026.
- **FAPESC, missão e valores:** https://fapesc.sc.gov.br/missao-e-valores/. Acesso em: 22 dez. 2026.
- **Ranking de Competitividade dos Estados 2026**, Centro de Liderança Pública (CLP) e Tendências Consultoria, citado no relatório com ano, posição e ressalva de indicadores de anos variados.

**Visualização de dados**

- **SCHWABISH, Jonathan.** *Better Data Visualizations: A Guide for Scholars, Researchers, and Wonks*. New York: Columbia University Press, 2021.

**Produção própria relacionada**

CORRÊA DA SILVA, Maria Laura. *Um Olhar de Quem Está no Campo: trajetórias, competências e transformações no trabalho em tecnologia*. Relatório de pesquisa de campo. Novembro de 2026. Disponível em: https://github.com/mlsfinternacional-cpu/06_Um_olhar_de_quem_esta_no_campo. Acesso em: 29 dez. 2026.

Pesquisa exploratória sobre trajetórias profissionais, competências e práticas de uso de IA generativa no trabalho em tecnologia. Utilizada como referência de reflexão sobre uso crítico de IA — seção “Uso crítico da IA”, que informa a postura registrada na declaração de uso de IA generativa deste projeto —, responsabilidade profissional e articulação entre análise quantitativa, qualitativa e comunicação.

**Ferramentas**

- **Bibliotecas e ferramentas:** ver seção Tecnologias e ferramentas.
- **Fontes tipográficas:** Oswald e Fraunces, Google Fonts, sob SIL Open Font License.
- <!-- Materiais consultados e contribuições externas, incluindo o apoio de IA generativa registrado acima. -->


[↑ Voltar à navegação](#-navegação)

---

## 🔗 Links de entrega



- **Aplicação Streamlit:** https://scout-journal-ct.streamlit.app
- **Painel Looker Studio:** https://datastudio.google.com/reporting/3bfbe4c6-4d86-4826-b46b-569e0325c844
- **Vídeo explicativo (até 3 minutos):** <!-- link -->
- **Postagem no LinkedIn:** <!-- link -->


[↑ Voltar à navegação](#-navegação)

---

## 📄 Licença



Os dados são do MCTI, base pública de dados abertos de livre utilização com citação da fonte, conforme registrado na seção Dados. <!-- Definir a licença do código e dos textos deste projeto. -->
