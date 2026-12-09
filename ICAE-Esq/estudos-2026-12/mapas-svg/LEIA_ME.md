# Atlas vetorial complementar — 09/12/2026

Foram produzidas nove cartas SVG reproduzíveis a partir de 128 geometrias municipais de uma **reprodução pública da API IBGE (não homologada para 2024)** e dos valores municipais agregados da variante ICAE-Esq estudada em dezembro/2026.

Arquivos: RMR_indice.svg, RMR_exploratorio.svg, RMR_fdr.svg; Mata_indice.svg, Mata_exploratorio.svg, Mata_fdr.svg; Agreste_indice.svg, Agreste_exploratorio.svg, Agreste_fdr.svg. O GeoJSON correspondente está em `../geojson/`.

**Cartografia preliminar:** não são os PNGs originais do relatório. Os SVGs representam novas cartas vetoriais derivadas do mesmo conjunto analítico e de geometrias simplificadas. Para inspeção detalhada, abrir no QGIS o GeoJSON e recuperar a malha IBGE 2024 oficial.

**Escopo analítico**: Mata 10 municípios Alto–Alto sem correção; zero após FDR; Agreste zero em ambos os critérios padronizados; RMR 11 Alto–Alto após FDR. Os municípios focais foram indicados independentemente do LISA. Hachuras marcam séries incompletas.

A fórmula desta variante é `H × T × (0,5 + 0,5P)`, distinta de `T(H+P−HP)` no cálculo consolidado anterior. Não mesclar os valores de versões diferentes.
