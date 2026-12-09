# Estudos do ICAE-Esq — dezembro de 2026

**Trabalho exploratório de apoio ao planejamento quadrienal de exames coproscópicos (2027–2030).**

## Entregas cartográficas acessíveis
- [Download: pacote cartográfico PNG + GPKG + PDF (ZIP)](exportados/Pacote_Cartografico_ICAE_Esq_2021_2024.zip)
- [Atlas de 15 mapas em PDF](exportados/Atlas_ICAE_Esq_Mapas_Vetoriais.pdf)
- [15 mapas PNG](exportados/png/) • [15 SVG editáveis](mapas-svg/) • [2 GeoPackages](exportados/gpkg/) • [2 GeoJSON](geojson/)
- [Manifesto das exportações](exportados/manifesto.json)
- [Inventário do publicado e do que ainda falta](inventario_entregas.md)

## Resultados e reprodução
- [Síntese das três mesorregiões](resultados_regionais.md).
- [Tabela municipal da RMR](rmr_indicadores_exploratorios.csv).
- [Dez Alto–Alto exploratórios na Mata](mata_alto_alto_exploratorio_10.csv).
- [17 municípios focais do Agreste](agreste_17_municipios_focais.csv).
- [Top 10 municipal H/T/P](top10_componentes_HTP_moran.csv).
- [Proposta de programação quadrienal](proposta_quadrienal_2027_2030.md).
- [Auditoria das limitações e de lacunas](auditoria_limitacoes.md).
- [Bibliografia](bibliografia_curada.md).
- [Código de Moran Local](scripts/moran_local_referencia_estadual.py) e [dependências](requirements.txt).

## Versionamento metodológico obrigatório
As cartas da análise de dezembro foram apresentadas com **ICAE-Esq = H × T × (0,5 + 0,5P)**, distinta da versão consolidada anterior deste repositório: **ICAE-Esq = T × (H + P − H × P)**. Não misturar índices de versões diferentes. Confrontar definições, fontes ambientais, anos e dados antes de realizar nova inferência.

## Especificação estatística
Médias de 2021–2024 com observação anual completa; Moran Local calculado na referência estadual de 168 municípios, KNN k=4, 4.999 permutações, p exploratório <0,05 e correção FDR-BH. RMR (14 municípios / 13 completos): 11 Alto–Alto após FDR. Mata (43/38): 10 Alto–Alto exploratórios, zero após FDR. Agreste (71/63): zero significativos pelo critério estadual, 17 focais segundo classificação epidemiológica SES-PE.

## Qualidade cartográfica e confidencialidade
As geometrias foram **reproduzidas da API IBGE**, com simplificações para visualização; ainda **não homologadas** contra a malha oficial IBGE 2024. Essas cartas são novas exportações programáticas, não os PNGs originais. Não interpretar adequabilidade como transmissão confirmada. O repositório é **público**: não inserir bancos SISPCE/SINAN restritos, documentos contratuais ou materiais institucionais não autorizados.
