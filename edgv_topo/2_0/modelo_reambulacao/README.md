# EDGV Topo 2.0: Modelos QGIS da Reambulação

------------------------------------

Modelos avulsos da reambulação, sem workflow, na produção EDGV Topo 2.0 (modelo 1.0.0). Portados em 2026-12-08 da pasta `edgv_topo/1_4/modelo_reambulacao/`, onde ainda citavam classes da Topo 1.3, com a fonte no próprio .model3. Na segunda rodada os três `constroi_*` foram alinhados às regras do DSG Topology e três defeitos herdados foram consertados.

## Modelos e nomes de arquivo

| Arquivo na 1.4 | Arquivo na 2.0 | O que faz |
|---|---|---|
| `constroi_cobter_area_construida_a_edgv_topo_1_3.model3` | `constroi_cobter_area_edificada_a_edgv_topo_2_0.model3` | Constrói a área edificada por delimitador e centroide |
| `constroi_cobter_massa_dagua_a_topo_1_3.model3` | `constroi_cobter_massa_dagua_a_edgv_topo_2_0.model3` | Constrói a massa d'água por delimitador e centroide |
| `constroi_cobter_vegetacao_a_edgv_topo_1_3.model3` | `constroi_cobter_vegetacao_a_edgv_topo_2_0.model3` | Constrói a vegetação por delimitador e centroide |
| `identificar_geometria_invalida_edgv_topo_1_3.model3` | `identificar_geometria_invalida_edgv_topo_2_0.model3` | Identifica geometria inválida, sem corrigir (saída `Geometrias_Invalidas`) |
| `ponta_solta_drenagem_edgv_topo_1_3.model3` | `ponta_solta_drenagem_edgv_topo_2_0.model3` | Ponta solta na drenagem |
| `identifica_erro_ortografia_atributo_nome.model3` | o mesmo | Ortografia do atributo `nome` |
| `identifica_erros_atributacao.model3` | o mesmo | Regras de atributo |

## Decisões do porte

1. **Camadas da Topo 1.3.** Encadeadas pelo mapa oficial de conversão Topo 1.3 para Topo 1.4 (`conversao_pg-edgv300topo13_pg-edgv-300topo14.json`, no repositório de modelagens) e depois pelo mapa Topo 1.4 para Topo 2.0: `centroide_area_construida_p`, `delimitador_area_construida_l` e `cobter_area_construida_a` passam a `centroide_area_edificada_p`, `delimitador_area_edificada_l` e `cobter_area_edificada_a`, e `edicao_area_sem_dados_a` passa a `llp_area_sem_dados_a`. `llp_delimitacao_fisica_l` não tem par na 1.4, mas a 2.0 tem a tabela de mesmo nome (cercas e muros), e fica.
2. **Lista negra do Build Polygons.** Na 1.4 a lista era UM item com os nomes separados por vírgula, e o DSGTools o lia como um nome de campo só, que não casava com nada. O porte separa os nomes, tira as colunas de autoria e põe as colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`). Na massa d'água a `observacao`, que o autor quis ignorar, passa a ser ignorada de fato.
3. **Regras de atributo** embutidas em `identifica_erros_atributacao` (TEXT e RULEDATA): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` no HEAD (195 regras), no lugar das regras da EDGV 3.0 Pro 1.2.15.
4. **Rótulos.** O `model_group` passa a `CDGV_EDGV_Topo_2_0`, no lugar de `Reambulação`. O SAP 2.3.5 (`dsgoficial/sap`, branch `master`) guarda o modelo em `dgeo.qgis_models` pelo nome, pela descrição e pelo XML, o SAP_Operador (branch `sap3`) roda o XML que recebe, e o SAP_Gerente (branch `sap3`) só abre o arquivo `.model3`. Nenhum dos três lê o grupo, e por isso ele fica `CDGV_EDGV_Topo_2_0`.

## Construção alinhada ao DSG Topology (segunda rodada)

A régua é `nucleo/regras/topo20.regras` do 1cgeo/dsg_topology (branch `main`, commit `d32566f`). As linhas de restrição de cada modelo passam a ser as da regra da classe, na ordem dela. "mascara X Y" implica as linhas de Y em X (`nucleo/src/rules.rs`), e no DSGTools o polígono de restrição só descarta a face cujo ponto interior cai dentro dele, sem cortar a face (`getPolygonsFromCenterPointsAndBoundaries`, no `layerHandler.py`). Por isso a linha da classe que mascara entra também como linha de restrição.

| Modelo | Regra | Linhas de restrição | Polígonos de restrição (máscara) |
|---|---|---|---|
| área edificada | `area_edificada`, linhas 76 a 88 | via, delimitador de massa d'água, drenagem, ferrovia, barragem, vala, mobilidade urbana, delimitação física (77 a 85) e o `delimitador_area_sem_dados_l`, linha da máscara da área sem dados (88) | `cobter_massa_dagua_a_temp`, `cobter_massa_dagua_a` (87) e `llp_area_sem_dados_a` (88) |
| massa d'água | `massa_dagua`, linhas 34 a 39 | barragem (36) | nenhum |
| vegetação | `vegetacao`, linhas 92 a 106 | via, delimitador de massa d'água, drenagem, ferrovia, barragem, vala, mobilidade urbana, delimitação física, delimitador de área edificada (94 a 102) e o `delimitador_area_sem_dados_l` (105) | os da 1.4, que já cobriam massa d'água, área sem dados e área edificada (104 a 106) |

O delimitador próprio (linhas 35, 77 e 93) é o `BOUNDARY_LINE_LAYER`, o centroide é o da regra nos três, e `sem_centroide` bate com o `SUPPRESS_AREA_WITHOUT_CENTROID_FLAG` (suprime na área edificada e na massa d'água, flag na vegetação). A moldura (linhas 39, 86 e 103) é a `aux_moldura_area_continua_a`, como no cabeçalho da regra.

**Prova** no banco Topo 2.0 de teste, com uma feição sintética por caso, estado da primeira rodada contra o da segunda:

- área edificada fechada pela drenagem e pela delimitação física: a primeira rodada construiu a face aberta até a moldura (2,29e-3 grau², quase a unidade inteira), e a segunda, o polígono do tamanho do caso (3,0e-5);
- máscara da área sem dados: um polígono de área sem dados com o seu delimitador dentro da área edificada. A primeira rodada pôs a face inteira em flag de geometria inválida, por ter dois centroides; a segunda construiu a área edificada com o furo (9,6e-5 em vez de 1,0e-4) e descartou a face mascarada;
- vegetação fechada pelo delimitador de massa d'água: a primeira rodada juntou o caso à face vizinha e a apontou em conflito de centroides (2,28e-3); a segunda construiu o polígono do caso (3,6e-5) e a face vizinha válida;
- massa d'água encostada na borda da moldura: só a segunda rodada a construiu (8,0e-6), porque a primeira não achava a moldura.

## Consertos de defeitos herdados (segunda rodada)

1. **`constroi_cobter_massa_dagua_a`** apontava a moldura pelo ID de camada de um projeto antigo (`aux_moldura_area_continua_a_34ed8313_...`) e construía sem moldura. Passa ao nome da camada, `aux_moldura_area_continua_a`. A prova é a da massa d'água acima.
2. **`identifica_erros_atributacao`** quebrava no `exportToMemoryLayer` do DSGTools 5.4 (`KeyError: GeometryType.Null`), porque os atributos incomuns são uma tabela sem geometria. As duas exportações dão lugar às saídas de modelo `atributos_incomuns` e `flags_erros_atributos`, o desenho de `edgv_topo/2_0/modelo_qgis/gerais/identifica_erros_atributacao.model3`, com o nome "Erros de Atributação" que a reambulação mostra. No teste a versão da primeira rodada falhou e a consertada apontou 10 erros de atributo.
3. **`identificar_geometria_invalida`** chamava a saída de `Pontas_Soltas`, e passa a `Geometrias_Invalidas`.

## Lacunas: o que a regra pede e o DSGTools não expressa

- **Filtro de atributo na linha.** A via e a ferrovia delimitam a massa d'água só quando são barragem ou dique (`tipo_elemento_viario` 601 e 602, linhas 37 e 38). O `stringcsvtolayerlist` não filtra, e um filho de extração por atributo quebraria o modelo quando a camada não está no projeto. As duas ficam fora da massa d'água, e a lacuna fica registrada.
- **`obrigatorio` das linhas que não são o delimitador próprio:** o `delimitador_massa_dagua_l` na área edificada (79) e na vegetação (95) e o `delimitador_area_edificada_l` na vegetação (102). O DSGTools só cobra trecho sem uso no `BOUNDARY_LINE_LAYER`.
- **`iguais`.** A regra compara só os atributos listados para decidir se dois centroides na mesma face são o mesmo objeto (`assentamento_precario`; `tipo,sujeito_inundacao`; `nome,tipo,regime`). O DSGTools compara todo atributo fora da lista negra, e a lista negra também tira o campo do polígono de saída, então não serve para imitar a regra.
- **A máscara depende do polígono que mascara estar no projeto.** Sem `cobter_massa_dagua_a`, `cobter_area_edificada_a`, `llp_area_sem_dados_a` ou as camadas `*_temp` dos passos anteriores, a face mascarada volta como face sem centroide na vegetação (no teste, 11 flags com o modelo rodado sozinho, contra 7 depois dos outros dois).

## Pendências

- **Moldura sem reserva.** A área edificada (expressão) e a massa d'água (nome fixo) usam só a `aux_moldura_area_continua_a`; sem ela no projeto, o DSGTools constrói sem moldura e a face que só a moldura fecha some, sem flag. A vegetação já tem a reserva `aux_moldura_a`. Pôr a mesma reserva nas duas pede um filho novo em cada modelo, e fica para decisão.
- **Cópias de gerais.** `identifica_erro_ortografia_atributo_nome.model3` é igual, byte a byte, a `edgv_topo/2_0/modelo_qgis/gerais/identifica_erro_ortografia_atributo_nome.model3`, e `identifica_erros_atributacao.model3` difere do geral só no `model_name`. O agente dos modelos soltos não as apontou, e elas ficam até o chefe decidir se o SAP carrega o geral.
- **O DSG Topology ainda não escreve em banco**, e os modelos seguem como única construção que grava.
