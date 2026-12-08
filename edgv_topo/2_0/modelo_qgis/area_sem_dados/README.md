# EDGV Topo 2.0: Modelos QGIS Área sem Dados

------------------------------------

Modelos e workflow do DSGTools para a área sem dados na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 em 2026-12-08, e alinhados na segunda rodada à regra `area_sem_dados` do DSG Topology.

## Classes utilizadas

- delimitador_area_sem_dados_l e centroide_area_sem_dados_p, as classes do tema;
- na construção do polígono, as linhas de restrição da regra `area_sem_dados` (`nucleo/regras/topo20.regras` do 1cgeo/dsg_topology, linhas 63 a 71): infra_via_deslocamento_l, infra_ferrovia_l, elemnat_trecho_drenagem_l, delimitador_massa_dagua_l, infra_barragem_l e llp_delimitacao_fisica_l;
- delimitador_massa_dagua_l, elemnat_trecho_drenagem_l, infra_barragem_l, infra_ferrovia_l e infra_via_deslocamento_l, que entram também no snap e nas linhas entrelaçadas;
- a moldura: aux_moldura_area_continua_a, aux_moldura_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição. Na construção do polígono a área contínua vem primeiro, porque a moldura da regra é o anel dela (cabeçalho do `topo20.regras`); nos demais passos a ordem é a da 1.4;
- os passos gerais rodam sobre toda camada carregada que não seja rascunho, revisão, validação, auxiliar, moldura ou flag.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/area_sem_dados.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/area_sem_dados/` (8). São os 4 do tema e as 4 variantes de modelos gerais que a área sem dados da 1.4 embutia diferentes do geral (geometria inválida com ângulos pequenos, erros de atributação, densidade de vértices e problemas de construção). Por decisão do chefe o comportamento dos gerais fica preservado e a variante mora na pasta do tema;
- modelos gerais usados pelo workflow: `edgv_topo/2_0/modelo_qgis/gerais/` (12). O workflow procura cada passo primeiro na pasta do tema e depois em `gerais/`.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `gerais/manipulacao_preliminar_geometria.model3` | - | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `area_sem_dados/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Unir linhas com mesmo conjunto de atributos | `gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | Identificar linhas entrelaçadas | `area_sem_dados/identifica_linhas_entrelacadas_delimitador_area_sem_dados_l.model3` | `flags_linhas_entrelacadas` | para | não |
| 5 | Limpeza suave das linhas | `gerais/limpeza_suave_linhas.model3` | - | para | sim |
| 6 | Identifica problemas de construção entre geometrias | `area_sem_dados/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 7 | Corrige compartilhamento de vértices entre camadas | `gerais/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 8 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `area_sem_dados/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 9 | Snap do Delimitador de Area sem Dados | `area_sem_dados/snap_area_sem_dados.model3` | - | para | não |
| 10 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós snap | `area_sem_dados/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 11 | Limpeza completa das linhas | `gerais/limpeza_completa_linhas.model3` | - | para | sim |
| 12 | Identifica problemas de construção entre geometrias pós limpeza completa | `area_sem_dados/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 13 | Simplificação de Douglas-Peucker | `gerais/simplificacao_linhas.model3` | - | para | sim |
| 14 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós simplificação | `area_sem_dados/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | - | para | não |
| 15 | Identifica problemas de compartilhamento de vértices | `gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 16 | Identificar geometrias com densidade incorreta de vértices | `area_sem_dados/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 17 | Identificar undershoot com moldura e conexão de linhas | `gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 18 | Identificar Z | `gerais/identifica_z.model3` | `flag_z` | para | não |
| 19 | Identificar overlaps dentro da mesma camada | `gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 20 | Identificar linhas segmentadas com mesmo conjunto de atributos | `gerais/identificar_linhas_nao_unidas_com_mesmo_atributo.model3` | `flag_linhas_nao_mergeadas` | para | não |
| 21 | Identificar pontas soltas pequenas nas linhas | `area_sem_dados/identificar_pontas_soltas_pequenas_delimitador_area_sem_dados_l.model3` | `flags_pontas_soltas_pequenas` | para | não |
| 22 | Identificar erros de ortografia no atributo nome | `gerais/identifica_erro_ortografia_atributo_nome.model3` | - | para | sim |
| 23 | Identificar erros de atributação | `area_sem_dados/identifica_erros_atributacao.model3` | - | para | sim |
| 24 | Construir poligono de Area sem Dados | `area_sem_dados/construcao_de_poligonos_area_sem_dados.model3` | `flag_delimitadores_nao_utilizados`, `flag_poligonos_sem_centroide`, `flag_vertices_invalidos` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow `area_sem_dados_cdgv_topo_14.workflow` da 1.4, que é o que roda na produção, já sem a credencial de banco que o snap guardava (commit `e0a424f`, em que o URI virou o nome da camada). O portado não tem URI de banco nem credencial em passo nenhum. Onze dos 20 .model3 distintos dos 24 passos estavam defasados do embutido na pasta da 1.4, entre eles três dos quatro do tema (linhas entrelaçadas, snap e pontas soltas), e `identificar_linhas_nao_unidas_com_mesmo_atributo` nem tinha .model3 na pasta.
2. **Camadas.** Todas passam com o mesmo nome, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0. `moldura` é a camada do SAP e não muda, e o filtro `infra_*` das pontas soltas casa com as tabelas `infra_` da 2.0.
3. **Lista negra de atributos** (manipulação preliminar, unir linhas, limpeza completa, simplificação, linhas não unidas e construção do polígono). Saem as quatro colunas de autoria, que deixaram o modelo na revisão 0.19.0, e os campos que não existem na 2.0. Entram as colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`) e, nas listas que já ignoravam o `texto_edicao`, os atributos de edição da 2.0. Na construção do polígono a lista da 1.4 era só `data_criacao`, e passa a ser a das colunas não chave: sem ela cada centroide carregaria o seu `geocodigo` e dois centroides na mesma face entrariam em conflito. O `id` não precisa entrar, porque o DSGTools já descarta a chave primária. Lista negra escrita como um item com vírgulas é sempre desmembrada, porque o QGIS lê o item como um único nome de campo. Num banco Topo 2.0 de teste, o unir linhas da 1.4 deixou duas linhas de mesmo atributo como estavam e o portado as uniu (9 para 8).
4. **Regras de atributo** embutidas em `identifica_erros_atributacao` (TEXT e RULEDATA): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` no HEAD (195 regras). Quando o arquivo mudar, regere o workflow.
5. **Rótulos.** O `model_group` dos modelos passa a `CDGV_EDGV_Topo_2_0`, onde a 1.4 misturava `CDGV_EDGV_Orto`, `CDGV_EDGV_Orto_2.5` e `CDGV_EDGV_Topo`. O `model_name` do passo das pontas soltas, que trazia o nome de transportes, passa a "Identifica pontas soltas pequenas nas linhas". O workflow passa a se chamar "Área sem Dados EDGV Topo 2.0", e o arquivo perde o sufixo `cdgv_topo_14`.

## Decisões da segunda rodada (2026-12-08)

1. **Construção do polígono alinhada à regra `area_sem_dados`** (`topo20.regras`, linhas 63 a 71, branch `main` do dsg_topology). Entra a `llp_delimitacao_fisica_l` (linha 70) nas linhas de restrição, na ordem da regra. O centroide (linha 63) já era `centroide_area_sem_dados_p`, e `sem_centroide=suprime` já era `SUPPRESS_AREA_WITHOUT_CENTROID_FLAG` verdadeiro. A regra não tem máscara nem filtro de atributo para esta classe.
2. **Moldura da construção.** A 1.4 apontava a expressão fixa `'aux_moldura_a'`. Sem essa camada no projeto o DSGTools não para: avisa que a camada não existe e constrói sem moldura, e a face que só a moldura fecha some em silêncio. O passo passa a usar a primeira camada com feição de `aux_moldura_area_continua_a`, `aux_moldura_a` e `moldura`, pela regra (linha 71 e o cabeçalho, em que a moldura é o anel de `aux_moldura_area_continua_a`).
3. **Passo 16, densidade de vértices**, na variante da pasta do tema: a lista fixa de transportes da 1.4 (`infra_ferrovia_l`, `infra_mobilidade_urbana_l`, `infra_travessia_hidroviaria_l`, `infra_via_deslocamento_l`) dá lugar ao `delimitador_area_sem_dados_l`, a linha que a subfase edita.
4. **Passos 20 e 24 declaram a camada de flag**, e o workflow para quando o modelo aponta. O passo 20 declara `flag_linhas_nao_mergeadas`, como os workflows de topônimos da 1.4 e da ferrovia da Orto 2.5. O passo 24 declara `flag_delimitadores_nao_utilizados`, `flag_poligonos_sem_centroide` e `flag_vertices_invalidos`. A quarta saída, `flag_llp_area_sem_dados_a`, é o polígono construído e não entra: declarada, ela marcaria flag em toda rodada limpa (a área sem dados da Orto 2.5 a declara).
5. **Prova.** Num banco Topo 2.0 de teste, com uma feição sintética por caso e o estado da primeira rodada contra o da segunda: a área sem dados em U fechada só pela delimitação física saiu do tamanho do U (3,6e-5 grau²), onde a primeira rodada construía a face aberta até a moldura (2,0e-3); sem `aux_moldura_a` no projeto, a área encostada na borda da moldura só é construída na segunda rodada; a densidade apontou 3 vértices no delimitador, contra 0; e, pela regra do `workflowItem.py` do DSGTools aplicada às saídas medidas, os passos 20 e 24 passam a terminar com flag, onde antes seguiam.

## Lacunas: o que a regra pede e o DSGTools não expressa

- **`obrigatorio` do `delimitador_massa_dagua_l`** (linha 68). O DSGTools só cobra o trecho que não separa face no `BOUNDARY_LINE_LAYER`, o `delimitador_area_sem_dados_l` (linha 64), pelo `CHECK_UNUSED_BOUNDARY_LINES`. A linha de restrição nunca é cobrada.
- **Moldura de área contínua no passo por unidade de trabalho.** A regra constrói sobre a área contínua. Quando o projeto da subfase carrega a `aux_moldura_area_continua_a` com feição além da unidade de trabalho, a face pode passar da moldura da unidade; quando não carrega, o passo cai para `aux_moldura_a` e para `moldura`.

## Pendências

- **Linha de produção** (fora do escopo do porte de modelos): a subfase "Extração de Área sem Dados" de `edgv_topo/2_0/linha_producao/lp_cdgv_edgv_30topo20.json` não carrega a `llp_delimitacao_fisica_l` nem camada de moldura nenhuma. O DSGTools pula em silêncio a camada de restrição que não está no projeto, então com a linha de produção como está a delimitação física não entra na construção. A subfase também não traz a `aux_moldura_area_continua_a` nem a `aux_moldura_a`, e a moldura vem da camada `moldura` do SAP.
- **O DSG Topology ainda não escreve em banco**, e por isso o passo de construção do DSGTools continua necessário.

## Defeitos herdados da 1.4 (não corrigidos no porte)

- **Unir linhas não fecha anel.** Duas linhas de mesmo atributo que fecham um anel continuam separadas depois do passo 3, e o passo 20 não as aponta. O par aberto se une.
- **Passos 22 e 23 sem camada de flag no workflow.** A ortografia e os erros de atributação não declaram camada, mas pausam depois, e o operador confere a saída.
- **Manipulação preliminar** não rodou fora da interface do QGIS 4 no teste: o passo de unicode pede o canvas, como no piloto da ferrovia. A limpeza suave, a limpeza completa e a simplificação usam o GRASS, que o runner de teste não configura. Na segunda rodada os quatro rodaram de novo com o projeto em EPSG:4674, o CRS do projeto que o SAP monta, e falharam pelos mesmos motivos (canvas e GRASS), não por erro de camada nem de reprojeção: a classificação como limite do ambiente de teste fica. A conferência deles fica para o operador, no QGIS com a interface.

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 21, `area_sem_dados/identificar_pontas_soltas_pequenas_delimitador_area_sem_dados_l.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

A prova A/B está no README da ferrovia (`modelo_qgis/ferrovia/README.md`): o ramal curto que termina numa via deixa de sair, e o ramal curto de ponta livre continua apontado.
