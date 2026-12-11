# Projeto Final — Dispêndio em Ciência, Tecnologia e Inovação em Santa Catarina

**Maria Laura Corrêa da Silva · T3 · Visualização de Dados e Business Intelligence**

![Fluxo da análise](imagens/Fluxo_da_analise.jpeg)

---

## 📌 Navegação

- [Objetivo](#-objetivo)
- [Pergunta de investigação](#-pergunta-de-investigação)
- [Dados](#️-dados)
- [Modelagem](#️-modelagem)
- [Metodologia](#-metodologia)
- [Análise](#-análise)
- [Painéis](#️-painéis)
- [Resultados](#-resultados)
- [Limitações](#️-limitações)
- [Tecnologias e ferramentas](#️-tecnologias-e-ferramentas)
- [Estrutura](#-estrutura)
- [Como executar](#️-como-executar)
- [Versionamento](#-versionamento)
- [Vídeo](#-vídeo)
- [Licença](#-licença)

---

## 🎯 Objetivo

Analisar como evoluiu o dispêndio estadual em Ciência, Tecnologia e Inovação (CT&I) em Santa Catarina ao longo do tempo, a partir de dados públicos do Ministério da Ciência, Tecnologia e Inovação (MCTI).

O projeto constrói o caminho completo: conhecimento da fonte, modelagem dimensional, banco SQLite, consultas SQL, análise exploratória em Python e visualização em duas frentes de BI — Streamlit e Looker Studio — respondendo à mesma pergunta.

A análise é descritiva e não estabelece relações de causa e efeito.

> **Trajetória do projeto:** este trabalho começou como proposta para o projeto avaliativo do Módulo 1, com a estruturação da fonte e a modelagem. Naquela etapa, o edital definiu um dataset específico (base de RH) e o projeto foi pausado. No Módulo 2, com tema livre, ele foi retomado e reestruturado como projeto final.

---

## 🔎 Pergunta de investigação

**Como evoluiu o dispêndio estadual em Ciência, Tecnologia e Inovação em Santa Catarina ao longo do tempo?**

**Recorte analítico:**

- **UF:** Santa Catarina — SC
- **Tema:** dispêndio estadual em Ciência, Tecnologia e Inovação
- **Dimensão temporal:** ano
- **Granularidade:** um indicador em determinado ano
- **Público:** gestores públicos, empresas e agentes do ecossistema de inovação catarinense interessados em acompanhar o investimento estadual em CT&I

### Contexto de campo

Durante o desenvolvimento deste projeto, participei de uma reunião da ACIF na qual foi apresentada a política **SC Mais Inovação**, da Secretaria de Ciência, Tecnologia e Inovação de Santa Catarina, incluindo desenvolvimento regional, centros e agentes de inovação, conexão entre empresas, startups, academia e governo, financiamento, governança e mapeamento de demandas.

Essas informações **não são incorporadas à série histórica do MCTI como dados quantitativos**. Elas são utilizadas como **contexto qualitativo para a interpretação dos resultados**, mantendo separadas a evidência da base e as observações de campo:

> **o que os dados públicos mostram sobre o dispêndio em CT&I** e **como a política de inovação está sendo apresentada e operacionalizada no território.**

---

## 🗂️ Dados

**Instituição:** Ministério da Ciência, Tecnologia e Inovação — MCTI

**Base:** Indicadores Nacionais de Ciência, Tecnologia e Inovação

**Arquivo:** `data/INDICADORES_CeT_PUB_2025.xlsx`

**Fonte oficial:** https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores

A base é pública, reúne indicadores e seus valores históricos, e não contém dados pessoais. O arquivo `docs/referencias/MCTI/Leiame.txt` é o leiame oficial que acompanha a base.

Estruturas centrais identificadas no conhecimento da fonte:

| Estrutura | Conteúdo |
| --- | --- |
| `INDICADORES` | Catálogo de indicadores e metadados |
| `INDICADORES_VALOR` | Valores anuais de cada indicador |

A ligação entre as estruturas é a coluna `INDICADOR`. Estruturas auxiliares (`TABELA_UF`, `TABELA_UNIVERSIDADE`, `TABELAS` e `ESTUDO`) foram analisadas e não promovidas ao modelo principal, por não haver chave de ligação direta com a tabela fato que justificasse sua promoção a dimensões analíticas no recorte adotado.

---

## 🏗️ Modelagem

A partir da estrutura da fonte, foi definido um **Star Schema simplificado**, adequado à pergunta de investigação.

![Modelo decidido](imagens/Modelo_decidido.jpeg)

```mermaid
erDiagram
    DIM_INDICADOR ||--o{ FATO_INDICADORES_VALOR : "indicador"
    DIM_ANO ||--o{ FATO_INDICADORES_VALOR : "ano"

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

    FATO_INDICADORES_VALOR {
        INTEGER ANO FK
        TEXT INDICADOR FK
        REAL VALOR
    }
```

- **Tabela fato:** `FATO_INDICADORES_VALOR` — grão de um indicador em determinado ano; métrica `VALOR`; chave lógica `ANO + INDICADOR`.
- **Dimensão indicador:** `DIM_INDICADOR` — atributos para contextualizar e interpretar cada indicador.
- **Dimensão temporal:** `DIM_ANO` — organiza a evolução dos indicadores no tempo.

O campo `VALOR` é numérico e sua interpretação depende de `TIPO_INDICADOR` (`Numero`, `Percentual`, `Valor_Corrente_BRL`, `Valor_Corrente_USD`, `Valor_Deflacionada_BRL`). Valores de tipos diferentes não são somados entre si.

A carga do XLSX para o banco SQLite é feita pelo script `carga_sqlite.py`.

---

## 🧭 Metodologia

**Fonte → conhecimento da base → arquitetura → modelagem → SQL → análise exploratória → tratamento → visualização → insights**

Princípio orientador:

**pergunta → dado → estrutura → consulta → análise → evidência → interpretação**

As consultas SQL são utilizadas para relacionar as estruturas do modelo, aplicar o recorte analítico, organizar a série temporal, realizar agregações, investigar variações e produzir evidências relacionadas à pergunta.

O tratamento é realizado a partir dos resultados da análise exploratória, com transformações documentadas para preservar a rastreabilidade. A fonte original não é alterada.

A contextualização de campo entra após os resultados quantitativos:

**resultado quantitativo → contexto de campo → insight**

---

## 📊 Análise

A análise exploratória considera:

- quantidade de registros e de indicadores;
- período disponível;
- valores ausentes e duplicidades;
- estatísticas descritivas;
- distribuição dos valores;
- comportamento temporal;
- variações relevantes;
- possíveis valores atípicos.

<!-- Em construção: notebooks de EDA e visualização. -->

---

## 🖥️ Painéis

As duas frentes de BI respondem à mesma pergunta, a partir da mesma base tratada:

- **Streamlit:** <!-- link da aplicação publicada -->
- **Looker Studio:** <!-- link do painel -->

<!-- Em construção: comparação entre as ferramentas. -->

---

## 📈 Resultados

<!-- Em construção: resultados com números e evidências, discussão e conclusão. -->

---

## ⚠️ Limitações

- A análise é descritiva e não estabelece causalidade.
- A interpretação de cada valor depende do tipo do indicador; valores correntes e deflacionados não são diretamente comparáveis sem tratamento.
- O contexto de campo é qualitativo e não substitui a evidência da série histórica.
- <!-- Completar com as limitações observadas na análise. -->

---

## 🛠️ Tecnologias e ferramentas

### Análise e desenvolvimento

- Python
- Pandas
- SQL
- SQLite
- Beekeeper Studio
- Seaborn
- Streamlit
- Looker Studio
- Git / GitHub

### IA generativa

<!-- Registrar o apoio de IA generativa ao desenvolvimento, como no projeto do Módulo 1. -->

---

## 📁 Estrutura

```text
05_Projeto_Final_MariaLauraDaSilva_T3/
├── data/
│   └── INDICADORES_CeT_PUB_2025.xlsx
├── docs/
│   └── referencias/
│       └── MCTI/
│           └── Leiame.txt
├── imagens/
│   ├── Fluxo_da_analise.jpeg
│   └── Modelo_decidido.jpeg
├── .gitignore
├── carga_sqlite.py
└── README.md
```

---

## ▶️ Como executar

### Pré-requisitos

- Python 3.x
- Git

### Ambiente virtual

```bash
python -m venv .venv
```

No Windows:

```bash
.venv\Scripts\activate
```

### Instalação

```bash
pip install pandas openpyxl
```

### Gerar o banco SQLite

```bash
python carga_sqlite.py
```

O script lê `data/INDICADORES_CeT_PUB_2025.xlsx` e gera o banco SQLite em `data/`, com as tabelas `DIM_INDICADOR`, `DIM_ANO` e `FATO_INDICADORES_VALOR`. O banco é regenerável e não é versionado.

---

## 🌿 Versionamento

O projeto é desenvolvido com commits pequenos e mensagens objetivas, separados por etapa. A história do repositório registra a origem da estruturação no Módulo 1, a pausa e a retomada como projeto final do Módulo 2.

---

## 🎥 Vídeo

<!-- Link do vídeo explicativo de até 3 minutos. -->

---

## 📄 Licença

<!-- Definir a licença do projeto e registrar a licença/termos da base do MCTI. -->
