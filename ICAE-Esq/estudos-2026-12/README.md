# Estudos do ICAE-Esq — dezembro de 2026

**Status: documentação de uma análise exploratória de apoio à programação quadrienal (2027–2030).** Materiais registram os achados discutidos e revisões metodológicas; não substituem a matriz numérica original nem uma execução atual dos scripts.

### Fórmula desta variante
ICAE-Esq = H × T × (0,5 + 0,5P), com H, T e P em [0,1]. No relatório técnico de dezembro, H corresponde ao componente hidroclimático, T ao térmico, P ao de paisagem. A nomenclatura, as funções ambientais e a fonte de cada componente devem ser conferidas no banco de entrada antes de qualquer recálculo. **A fórmula é distinta do modelo anterior neste repositório**: T × (H + P − HP). Nunca anexar os resultados de um modelo ao outro sem recalcular.

### Conteúdo publicado
- [resultados_regionais.md](resultados_regionais.md): recortes da RMR, Mata e Agreste e resultados de Moran Local.
- [rmr_indicadores_exploratorios.csv](rmr_indicadores_exploratorios.csv): 14 municípios da RMR, valores e classes de referência estadual reproduzidos da tabela de auditoria.
- [mata_alto_alto_exploratorio_10.csv](mata_alto_alto_exploratorio_10.csv): dez agrupamentos exploratórios da Mata sem sobrevivência à FDR.
- [agreste_17_municipios_focais.csv](agreste_17_municipios_focais.csv): focais segundo SES-PE 2026 e seu status de série/LISA.
- [top10_componentes_HTP_moran.csv](top10_componentes_HTP_moran.csv): componentes e classes LISA dos dez municípios de maior índice, agregados municipais.
- [proposta_quadrienal_2027_2030.md](proposta_quadrienal_2027_2030.md): diretriz, meios de integração epidemiológico-ambiental e resultados previstos.
- [auditoria_limitacoes.md](auditoria_limitacoes.md): limitações, conflitos de versões, pendências de fonte e decisão de publicação.
- [bibliografia_curada.md](bibliografia_curada.md): seleção bibliográfica pertinente.
- [scripts/moran_local_referencia_estadual.py](scripts/moran_local_referencia_estadual.py): implementação reexecutável com entradas oficiais, não execução nova.
- [requirements.txt](requirements.txt): dependências sugeridas.
- [inventario_entregas.md](inventario_entregas.md): arquivos produzidos na análise mas ainda não carregados neste repositório.

### Critérios fundamentais
- Série 2021–2024, média somente quando os quatro anos estão completos, sem converter ausência em zero.
- Moran Local municipal de 168 municípios com quadriênio completo no universo de referência estadual.
- Matriz KNN k=4, 4.999 permutações condicionais, p exploratório < 0,05 e FDR Benjamini–Hochberg em todos os testes estaduais.
- Mesorregiões funcionam como recorte **de apresentação**, não como universo do cálculo estadual.
- Classificação de município focal é dado epidemiológico externo e **não** entra no ICAE-Esq.
- Geometrias reproduzidas da API do IBGE foram usadas nos primeiros mapas; a edição vetorial oficial de 2024 requer validação final.
- ICAE-Esq não representa transmissão observada, prevalência ou risco clínico calculado.

**Não publicar PDFs institucionais, dados SISPCE/SINAN por localidade ou contratos OPAS neste repositório público sem revisão de acesso e autorização.**
