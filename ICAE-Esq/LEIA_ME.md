# ICAE-Esq — cálculo consolidado dos três eixos
Produto 1 — Pernambuco, 2014–2024. Fechamento operacional em 01/12/2026.

Fórmula: ICAE-Esq = T(H+P-HP), em escala de 0 a 1.
H: precipitação anual APAC padronizada por P05/P95 estaduais fixos.
T: temperatura média anual NASA transformada pela curva térmica publicada de Aslan et al. (2024, DOI 10.1371/journal.pntd.0011836), normalizada pelo máximo.
P: inversão da cobertura vegetal natural MapBiomas padronizada por P05/P95 fixos.

A incidência não entra no cálculo. P expressa menor cobertura relativa, não urbanização. H e P têm direção operacional assumida; a transformação térmica usa temperatura do ar como aproximação. O escore é índice relativo ambiental, não probabilidade de transmissão nem indicador epidemiologicamente validado. A fórmula compensatória permite H=0 e índice positivo quando P>0, porque H=0 indica apenas extremo inferior relativo, não ausência de água. Não foram criadas classes nem metas de exames.

## Resultados auditados
- 184 municípios continentais, 11 anos, 2.024 chaves.
- 1.955 índices calculados (96,59%); 69 sem dado pluviométrico anual completo. Campos ausentes não equivalem a zero.
- Média de registros calculados: 0,64721538; mediana: 0,74088557.
- Janelas para 184 municípios: 736 chaves. Matriz operacional para 136 municípios: 544 chaves (101 endêmicos, 35 focais). A classificação foi anexada após cálculo só para delimitar escopo, sem comparação.
- Média do ICAE de cada janela é a média aritmética dos escores anuais, somente quando TODOS os anos da janela estão completos. 2022–2024 é período parcial de três anos; 2021–2024 é janela móvel.
- Sem imputação; sem reescala por ano, GERES ou classificação. Sem cálculos comparativos epidemiológicos.

## Arquivos de resultado
ICAE_Esq_Anual_184_Municipios.csv: resultados anuais.
ICAE_Esq_Janelas_184_Municipios.csv: médias por janela estadual.
ICAE_Esq_Matriz_Quadrienal_136_Municipios.csv: matriz operacional atualizada.
ICAE_Esq_Auditoria_Anual.csv e ICAE_Esq_Auditoria.json: completude e estatísticas descritivas.
ICAE_Esq_Tres_Eixos.sqlite: base integrada, índices de chave únicos e integridade verificada.
Os outros arquivos são metodologia, insumos e scripts. CSV UTF-8 com BOM e separador ponto e vírgula, decimal vírgula (curva original com separador vírgula e decimal ponto); campos vazios indicam dado indisponível.
## Reprodução
Python, pandas, numpy. Execute calcular_componentes.py e depois calcular_icae.py no diretório do pacote. Os cálculos usam somente os três eixos.
