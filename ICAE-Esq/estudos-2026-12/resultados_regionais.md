# Revisão dos resultados espaciais — ICAE-Esq municipal, 2021–2024

**Universo comparável:** Pernambuco, 168 municípios com quatro anos válidos; KNN k=4; 4.999 permutações; significância local exploratória p<0,05; controle de falsas descobertas FDR-BH q<0,05 aplicado ao universo estadual. A apresentação foi recortada em três mesorregiões históricas. Resultados exploratórios e sujeitos a validação cartográfica, ambiental e de versão de índice.

| Recorte | Municípios totais | Com 4 anos | ICAE médio do recorte | Alto–Alto após FDR | Alto–Alto exploratório |
|---|---:|---:|---:|---:|---:|
| Região Metropolitana do Recife | 14 | 13 | 0,6302 | 11 | conferir base municipal |
| Mata Pernambucana | 43 | 38 | 0,4083 | 0 | 10 |
| Agreste Pernambucano | 71 | 63 | 0,3070 | 0 | 0 |

**RMR.** Alto–Alto após FDR: Paulista, Jaboatão dos Guararapes, Cabo de Santo Agostinho, Recife, Ilha de Itamaracá, Igarassu, Olinda, Abreu e Lima, São Lourenço da Mata, Camaragibe e Moreno. Ipojuca e Itapissuma não significativos após FDR; Araçoiaba sem quadriênio completo. Recife: ICAE médio 0,692535, I local ~7,5415, p=0,0002, q-FDR ~0,0042, classe Alto–Alto; classificação epidemiológica oficial **focal**.

**Mata.** Dez municípios Alto–Alto em teste exploratório sem FDR com universo estadual: Barreiros, Rio Formoso, Paudalho, Goiana, Buenos Aires, Lagoa do Carro, Escada, Lagoa de Itaenga, Glória do Goitá e Vitória de Santo Antão. Nenhum permanece após FDR. Há resultados anteriores com quadrantes diferentes ao restringir a vizinhança à própria mesorregião; não combinar os dois métodos. A classificação de 2026 consultada não listou município focal nesta mesorregião.

**Agreste.** O **recálculo padronizado com referência estadual** não encontrou municípios significativos sequer em p<0,05 sem correção (menor p local informado ~0,052), nem após FDR. O mapa anterior de 3 Alto–Alto e 5 Baixo–Baixo foi calculado com **vizinhança intrarregional**, e portanto não é comparável ao estudo estadual revisado. A classificação epidemiológica informou 17 municípios focais (independentemente de LISA). Camocim de São Félix tem série incompleta e não integra o Moran de 168 elegíveis.

**Não utilizar como comparáveis:** os índices de Moran globais +0,063 (Mata) e +0,333 (Agreste) que apareceram nos mapas intrarregionais anteriores. Eram estatísticas de outro universo e outra matriz de vizinhança.

### Interpretação
A adequabilidade relativa elevada e agrupamentos locais são medidas ambientais agregadas: não provam focos de transmissão, não implicam classificação endêmica/focal e não determinam meta automática de exames. A marcação dos focais é um atributo epidemiológico adicional para revisão territorial.

### Fontes e verificação pendente
Matriz ambiental municipal 2021–2024 preparada na análise; classificação SES-PE, Nota Técnica nº 4/2026; API de geometrias IBGE (reprodução). Para publicação científica, confrontar polígonos com o pacote oficial IBGE 2024, homologar os componentes e documentar a execução computacional exata, inclusive a definição dos p-valores das permutações e o controle FDR.
