# Auditoria e limitações documentadas — dezembro de 2026

## Evidência efetivamente recuperada
- Matrizes ambientais municipais 2014–2024 e resultados calculados, com janelas 2021–2024 para a variante usada nas análises regionais.
- Registros de chuva APAC por posto e séries municipais, temperatura NASA em grade/coordenadas e estatísticas municipais de cobertura MapBiomas.
- Acesso a geometria de Paulista IBGE 2024 e reprodução pública de geometrias para outros municípios; comparações cartográficas foram preliminares.
- Séries históricas de inquéritos coproscópicos do SISPCE; resultado operacional documentado: 2.448 localidades distintas em 2021–2024; em 2024, 1.197 localidades com registro, 1.105 anteriormente documentadas e 92 com primeiro registro no acervo.
- Para municípios endêmicos/focais, documentos consolidados de datas distintas apontam **42 versus 48** municípios com exames registrados em no máximo um dos anos 2021–2024. Divergência não conciliada.

## Pendências para conclusão científica
1. Original oficial da malha municipal IBGE edição 2024 e validação dos polígonos reproduzidos pela API.
2. Pixels originais do MapBiomas, resolução ambiental e metadados completos; temperatura do ar NASA tem grade grosseira para áreas internas dos municípios.
3. Coordenação exata dos postos históricos APAC e metadados de cobertura do período.
4. Validação biológica e análise de sensibilidade das funções H,T,P e do cenário T(H+P−HP) versus H×T×(0,5+0,5P).
5. Reconciliação das divergências entre versões SISPCE, cobertura populacional e registros de locais; conferir fichas primárias.
6. Auditoria dos p-valores condicionais, multiplicidade FDR e sensibilidade a k e desenho de vizinhança antes de declarar os mapas definitivos.
7. Conferência oficial de classificações endêmico/focal/vulnerável para o ano utilizado; nenhuma classificação retrospectiva automática.
8. Definição institucional das metas, da elegibilidade e da capacidade laboratorial.

## Proibições de interpretação
- ICAE-Esq não equivale a incidência, risco individual, detecção confirmada ou intensidade comprovada de transmissão.
- Ausência de dado não significa zero; ausência de investigação registrada não prova ausência de atividade.
- SISPCE e Sinan não devem ser somados como duplicatas do mesmo evento.
- Padrão Alto–Alto do Moran não comprova causa, foco ou indicação automática de intervenção.

## Publicação aberta
Este projeto é público. Não publicar a base SQLite restrita OPAS, extratos por localidade do SISPCE/Sinan, planilhas de divergência operacional, documentos de contrato, PDFs do Produto 1 com informação administrativa, ou relatórios institucionais ainda não autorizados. Esta pasta contém exclusivamente sínteses técnicas e valores municipais exploratórios.
