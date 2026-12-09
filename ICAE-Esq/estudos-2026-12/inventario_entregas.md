# Inventário atualizado de entregas — dezembro de 2026

## Disponíveis neste repositório
- **15 mapas SVG** reconstituídos de geometrias reproduzidas da API IBGE e resultados municipais agregados; não são cópias dos PNGs originais do Produto 1.
- **15 mapas PNG** exportados automaticamente, em `exportados/png/`.
- **2 arquivos GeoPackage** exportados, em `exportados/gpkg/`: 128 municípios (RMR, Mata e Agreste) e 10 municípios para H/T/P.
- **2 GeoJSON** (128 e 10 municípios), em `geojson/`.
- **Atlas PDF** das 15 cartas vetoriais e **pacote ZIP** dos arquivos cartográficos em `exportados/`.
- Scripts Python de Moran Local e exportação; dependências; tabelas H/T/P, RMR, Mata exploratória e municípios focais do Agreste; metodologia, limitações e bibliografia.

### Acesso
[Pacote ZIP](exportados/Pacote_Cartografico_ICAE_Esq_2021_2024.zip) · [PDF atlas](exportados/Atlas_ICAE_Esq_Mapas_Vetoriais.pdf) · [Mapas PNG](exportados/png/) · [GeoPackages](exportados/gpkg/) · [GeoJSON](geojson/).

## Arquivos originais não transferidos
Os arquivos **originais** de análise usados na sessão (e não os derivados vetoriais publicados) ainda não estão presentes no repositório: `REVISAO_RMR_MORAN_ICAE_ESQ_2021_2024.zip`, `MORAN_ICAE_MATA_AGRESTE_REVISAO_ESTADUAL_FOCAIS_2021_2024.zip`, `AGRESTE_LISA_REFERENCIA_ESTADUAL_PADRONIZADO_2021_2024.zip`, `MORAN_MUNICIPAL_HTP_TOP10_2021_2024.zip`, `SIG_AUDITORIA_REAL_TOP10_2024.zip`, `ICAE_TOP10_MALHAS_T_NASA_AUDITORIA_2021_2024.zip`, PNG originais e documentos técnicos internos. Não afirmar que as exportações equivalem bit a bit aos originais.

## Arquivos de acesso condicionado
Não foram enviados ao **repositório público** os bancos restritos SISPCE/SINAN, planilhas operacionais por localidade, documentos contratuais da OPAS ou o relatório institucional integral. Qualquer publicação depende da verificação de restrições de dados, licenças e autorização pertinente.

## Limitações
Os mapas são produtos exploratórios. A malha vetorial original do IBGE 2024 deve ser validada; a diferença de fórmulas do ICAE-Esq deve ser resolvida; o Moran usa universo estadual de 168 municípios no recorte com séries completas.
