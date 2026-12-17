-- Consultas SQL do projeto final
-- Banco SQLite gerado por carga_sqlite.py a partir de INDICADORES_CeT_PUB_2025.xlsx.
-- Cada consulta responde a uma subpergunta da investigação, sobre o recorte
-- explícito de 25 indicadores do ETL. Valores monetários são correntes.

-- 1. Evolução: dispêndio estadual de Santa Catarina em C&T, 2000-2023
SELECT ANO,
       ROUND(VALOR / 1000000.0, 1) AS CT_RS_MILHOES_CORRENTES
FROM FATO_INDICADORES_VALOR
WHERE INDICADOR = 'DISP_EST_CT_REG_S_SC'
ORDER BY ANO;

-- 2. Composição: participação de P&D e ACTC no C&T de Santa Catarina
SELECT ct.ANO,
       ROUND(pd.VALOR / ct.VALOR * 100, 1) AS PD_PCT_DO_TOTAL,
       ROUND(actc.VALOR / ct.VALOR * 100, 1) AS ACTC_PCT_DO_TOTAL
FROM FATO_INDICADORES_VALOR ct
JOIN FATO_INDICADORES_VALOR pd
  ON pd.ANO = ct.ANO AND pd.INDICADOR = 'DISP_EST_PD_REG_S_SC'
JOIN FATO_INDICADORES_VALOR actc
  ON actc.ANO = ct.ANO AND actc.INDICADOR = 'DISP_EST_ACTC_REG_S_SC'
WHERE ct.INDICADOR = 'DISP_EST_CT_REG_S_SC'
ORDER BY ct.ANO;

-- 3. Peso nas receitas: C&T e P&D de Santa Catarina em % das receitas totais
SELECT ct.ANO,
       ct.VALOR AS CT_PCT_RECEITAS,
       pd.VALOR AS PD_PCT_RECEITAS
FROM FATO_INDICADORES_VALOR ct
JOIN FATO_INDICADORES_VALOR pd
  ON pd.ANO = ct.ANO AND pd.INDICADOR = 'DISP_EST_PD_PCRT_REG_S_SC'
WHERE ct.INDICADOR = 'DISP_EST_CT_PCRT_REG_S_SC'
ORDER BY ct.ANO;

-- O território é derivado do código do indicador, como no modelo:
-- a tabela fato guarda ANO, INDICADOR e VALOR, sem coluna de território.

-- 4. Posição relativa: peso nas receitas por território em 2023
SELECT CASE INDICADOR
           WHEN 'DISP_EST_CT_PCRT_REG_S_SC' THEN 'Santa Catarina'
           WHEN 'DISP_EST_CT_PCRT_REG_S_PR' THEN 'Paraná'
           WHEN 'DISP_EST_CT_PCRT_REG_S_RS' THEN 'Rio Grande do Sul'
           WHEN 'DISP_EST_CT_PCRT_REG_S'    THEN 'Região Sul'
           WHEN 'DISP_EST_CT_TOT_PCRT'      THEN 'Brasil — total dos governos estaduais'
       END AS TERRITORIO,
       VALOR AS CT_PCT_RECEITAS_2023
FROM FATO_INDICADORES_VALOR
WHERE ANO = 2023
  AND INDICADOR IN (
      'DISP_EST_CT_PCRT_REG_S_SC',
      'DISP_EST_CT_PCRT_REG_S_PR',
      'DISP_EST_CT_PCRT_REG_S_RS',
      'DISP_EST_CT_PCRT_REG_S',
      'DISP_EST_CT_TOT_PCRT'
  )
ORDER BY VALOR DESC;

-- 5. Posição relativa no tempo: média do peso nas receitas, 2008-2023
SELECT CASE INDICADOR
           WHEN 'DISP_EST_CT_PCRT_REG_S_SC' THEN 'Santa Catarina'
           WHEN 'DISP_EST_CT_PCRT_REG_S_PR' THEN 'Paraná'
           WHEN 'DISP_EST_CT_PCRT_REG_S_RS' THEN 'Rio Grande do Sul'
           WHEN 'DISP_EST_CT_PCRT_REG_S'    THEN 'Região Sul'
           WHEN 'DISP_EST_CT_TOT_PCRT'      THEN 'Brasil — total dos governos estaduais'
       END AS TERRITORIO,
       ROUND(AVG(VALOR), 2) AS MEDIA_CT_PCT_RECEITAS_2008_2023
FROM FATO_INDICADORES_VALOR
WHERE ANO BETWEEN 2008 AND 2023
  AND INDICADOR IN (
      'DISP_EST_CT_PCRT_REG_S_SC',
      'DISP_EST_CT_PCRT_REG_S_PR',
      'DISP_EST_CT_PCRT_REG_S_RS',
      'DISP_EST_CT_PCRT_REG_S',
      'DISP_EST_CT_TOT_PCRT'
  )
GROUP BY INDICADOR
ORDER BY MEDIA_CT_PCT_RECEITAS_2008_2023 DESC;
