# Arquivos cartográficos convertidos — ICAE-Esq 2021–2024

**Exportação concluída com sucesso pelo GitHub Actions, em 09/12/2026.**

- [Pacote cartográfico completo (ZIP)](Pacote_Cartografico_ICAE_Esq_2021_2024.zip): 15 mapas PNG, 2 GeoPackages e atlas PDF.
- [Atlas de mapas (PDF)](Atlas_ICAE_Esq_Mapas_Vetoriais.pdf): 15 páginas.
- [Mapas em PNG](png/): ICAE-Esq, LISA exploratório e FDR por RMR/Mata/Agreste; 6 painéis H/T/P dos 10 municípios.
- [Bases GPKG](gpkg/): 128 municípios nos três recortes e 10 municípios no painel H/T/P.
- [Manifesto técnico com checksums SHA-256](manifesto.json).

Os PNGs, GeoPackages e PDF foram **gerados a partir dos SVG e GeoJSON deste repositório**, não transferidos dos arquivos originais da sessão de análise. Os mapas são **cartográficos preliminares**, com contornos extraídos de uma reprodução da API de malhas do IBGE. A equivalência com o pacote vetorial IBGE 2024 não foi homologada.

A formulação ambiental dos mapas regionais desta pasta pertence à variante `H × T × (0,5 + 0,5P)`. Não substituir nem misturar com a versão consolidada `T(H+P−HP)` do repositório. Não interpretar o índice como risco epidemiológico validado.

A classificação epidemiológica focal é um atributo externo da SES-PE; as classes LISA se referem a **municípios**, não a bairros ou focos internos. A ausência de dados não é zero.
