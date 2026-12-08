# EDGV Topo 2.0: Modelos QGIS Vegetação

------------------------------------

Modelos e workflow do DSGTools para a vegetação na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 em 2026-12-08, no porte dos modelos para a Topo 2.0, e alinhados às regras de construção do motor dsg_topology na segunda rodada do porte, no mesmo dia.

## Classes utilizadas

- delimitador_vegetacao_l e centroide_vegetacao_p, que constroem a vegetação;
- delimitador_massa_dagua_l, centroide_massa_dagua_p, delimitador_area_edificada_l e centroide_area_edificada_p, que constroem as máscaras de massa d'água (`corpos_dagua`) e de área edificada (`area_edificada`);
- cobter_massa_dagua_a, cobter_area_edificada_a e llp_area_sem_dados_a, como máscaras gravadas no banco;
- delimitador_area_sem_dados_l, delimitador_elemento_hidrografico_l, elemnat_trecho_drenagem_l, elemnat_curva_nivel_l, infra_via_deslocamento_l, infra_ferrovia_l, infra_barragem_l, infra_vala_l, infra_mobilidade_urbana_l, infra_elemento_viario_l e llp_delimitacao_fisica_l, como vizinhas no snap, no compartilhamento de vértices e nas linhas das construções;
- aux_moldura_area_continua_a, a moldura das construções; nos demais passos, aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/vegetacao.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/vegetacao/` (8 .model3 e o `snap_hierarquico_veg.json`);
- modelos gerais: `edgv_topo/2_0/modelo_qgis/gerais_edit_area_edificada/`, compartilhados com a área edificada. `manipulacao_preliminar_geometria` tem variante na pasta do tema (camada de flag `flags_unicode_invalido_l`), que é a que o workflow embute.

A coluna Modelo diz de onde vem cada passo: o workflow procura o arquivo primeiro na pasta do tema e depois em `gerais_edit_area_edificada`. Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `vegetacao/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `vegetacao/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_vegetacao.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Identifica problemas de construção entre geometrias | `gerais_edit_area_edificada/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 4 | Unir linhas com mesmo conjunto de atributos | `gerais_edit_area_edificada/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | avisa | não |
| 5 | Identificar linhas entrelaçadas em delimitadores de Vegetação | `vegetacao/identifica_veg_entrelacada.model3` | `flags_linhas_entrelacadas` | para | não |
| 6 | Limpeza Suave das Linhas | `gerais_edit_area_edificada/limpeza_suave_linhas.model3` | `saida_clean_flags` | para | não |
| 7 | Identifica problemas de construção entre geometrias pós limpeza suave | `vegetacao/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_vegetacao.model3` | `flags_geometrias_invalidas` | para | não |
| 8 | Limpeza completa das linhas | `gerais_edit_area_edificada/limpeza_completa_linhas.model3` | `saida_clean_flags` | para | não |
| 9 | Manipulação preliminar de geometrias pós limpeza completa | `vegetacao/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 10 | Identifica geometrias inválidas (com correção) e ângulos pequenos pós limpeza completa | `vegetacao/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_vegetacao.model3` | `flags_geometrias_invalidas` | para | não |
| 11 | Identifica problemas de construção entre geometrias pós limpeza completa | `gerais_edit_area_edificada/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 12 | Snap Hierárquico | `vegetacao/snap_hierarquico_veg.model3` | - | para | não |
| 13 | Manipulação preliminar de geometrias pós snap | `vegetacao/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 14 | Identifica geometrias inválidas (com correção) e ângulos pequenos pós snap | `vegetacao/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_vegetacao.model3` | `flags_geometrias_invalidas` | para | não |
| 15 | Unir linhas com mesmo conjunto de atributos pós snap | `gerais_edit_area_edificada/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 16 | Simplificação de Douglas-Peucker | `gerais_edit_area_edificada/simplificacao_linhas.model3` | `flags_simplificacao` | para | não |
| 17 | Corrige compartilhamento de vértices entre camadas | `gerais_edit_area_edificada/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 18 | Manipulação preliminar de geometrias pós correção de vértices | `vegetacao/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 19 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `vegetacao/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_vegetacao.model3` | `flags_geometrias_invalidas` | para | não |
| 20 | Identifica problemas de compartilhamento de vértices | `gerais_edit_area_edificada/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 21 | Identificar geometrias com densidade incorreta de vértices | `gerais_edit_area_edificada/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 22 | Identificar undershoot com moldura e conexão de linhas | `gerais_edit_area_edificada/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot` | para | não |
| 23 | Identificar Z | `gerais_edit_area_edificada/identifica_z.model3` | `flag_z` | para | não |
| 24 | Identificar overlaps dentro da mesma camada | `gerais_edit_area_edificada/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 25 | Identificar pontas soltas de delimitadores de Vegetação e linhas não segmentadas | `vegetacao/identificar_pontas_soltas_delimitadores_vegetacao.model3` | `flags_elem_rede_nao_segmentados` | para | não |
| 26 | Identificar pontas soltas pequenas | `gerais_edit_area_edificada/identificar_pontas_soltas_pequenas_falso_positivo.model3` | `flags_pontas_soltas_pequenas` | para | não |
| 27 | Identificar linhas não mergeadas com mesmo atributo | `gerais_edit_area_edificada/identificar_linhas_nao_mergeadas_com_mesmo_atributo.model3` | `flag_linhas_nao_mergadas` | para | não |
| 28 | Gerar Corpos D'água | `vegetacao/constroi_corpos_dagua.model3` | `corpos_dagua`, `delimitadores_nao_utilizados`, `flag_invalida_poligono`, `flags_poligonos` | para | não |
| 29 | Gerar Área Edificada | `vegetacao/constroi_area_edificada.model3` | `area_edificada`, `delimitadores_nao_utilizados_limite_area_edificada`, `flag_invalida_poligono_area_edificada`, `flags_poligonos_area_edificada` | para | não |
| 30 | Gerar Vegetação | `vegetacao/constroi_vegetacao.model3` | `delimitadores_nao_utilizados_vegetacao`, `flag_invalida_poligono_vegetacao`, `flags_poligonos_vegetacao`, `vegetacao` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4, que é o que roda na produção. A construção da área edificada deste workflow é o `constroi_area_edificada.model3` da raiz de `modelo_qgis` da 1.4, diferente do `constroi_area_edificada_final` do workflow de área edificada, e entra na pasta `vegetacao`.
2. **Camadas.** `delimitador_area_construida_l` vira `delimitador_area_edificada_l` e `edicao_area_sem_dados_a` vira `llp_area_sem_dados_a`, pelo mapa de classes Topo 1.3 para Topo 1.4 encadeado ao da conversão Topo 1.4 para Topo 2.0, porque esses nomes eram da 1.3 e sobraram nos modelos da 1.4. `infra_delimitacao_fisica_l`, que não existe em nenhuma das três versões, vira `llp_delimitacao_fisica_l`, a única classe de delimitação física da 1.3 e da 2.0. As demais passam 1:1 pelo mapa da conversão Topo 1.4 para Topo 2.0, e `moldura` é a camada do SAP.
3. **`infra_elemento_viario_p` sai do snap hierárquico** (modelo e .json), por não ter par 1:1: a 1.4 e a 2.0 só têm a linha `infra_elemento_viario_l`, e o ponto `aux_elemento_viario_p` da 2.0 é fila de trabalho, não feição produzida (decisão do chefe, 2026-12-08).
4. **Lista negra de atributos** (manipulação preliminar, unir linhas, limpezas, simplificação, construções). Saem as quatro colunas de autoria, que deixaram o modelo, e os campos que não existem na 2.0. Entram as dez colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao`, `escala_minima_derivacao`). Nas construções, a entrada `'id,observacao'` da 1.4 era um nome só, que não casa com campo nenhum, e foi dividida em `id` e `observacao`.
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0`, e o workflow passa a se chamar "Vegetação EDGV Topo 2.0".

## Decisões da segunda rodada

As três construções seguem o `topo20.regras` (repositório `1cgeo/dsg_topology`, branch `main`, commit d32566f, `nucleo/regras/topo20.regras`), na ordem do motor: massa d'água, área edificada, vegetação. Em todas, a moldura é `aux_moldura_area_continua_a`, que o cabeçalho define como "moldura" (linha 22), e a máscara descarta a face que cai dentro dela (linhas 7 a 9).

1. **Passo 28, corpos d'água** (linhas 34 a 39). Citava o centroide e a moldura pelo id de camada de um projeto antigo (`centroide_massa_dagua_p_eb4f...`, `moldura_b5cf...`) e falhava com "Could not load source layer for INPUT_CENTER_POINTS". Passa a citar `centroide_massa_dagua_p` e `aux_moldura_area_continua_a` pelo nome. As linhas já eram as da regra (delimitador de massa d'água e barragem), e a face sem centroide é suprimida.
2. **Máscara `corpos_dagua`.** É o nome da saída do passo 28, que o DSGTools carrega no projeto com esse nome por estar entre as camadas de flag do passo. Com o passo 28 consertado, os passos 29 e 30 a acham pelo nome.
3. **Passo 29, área edificada** (linhas 76 a 88). Entram como linhas a drenagem, a delimitação física e o delimitador de área sem dados; as demais (via, delimitador de massa d'água, ferrovia, barragem, vala e mobilidade urbana) já estavam. A moldura, citada pelo mesmo id antigo, passa a `aux_moldura_area_continua_a`. As máscaras passam de `corpos_dagua` a `corpos_dagua`, `cobter_massa_dagua_a` e `llp_area_sem_dados_a` (linhas 87 e 88).
4. **Passo 30, vegetação** (linhas 92 a 106). Entram como linhas a barragem, a mobilidade urbana, o delimitador de massa d'água, o delimitador de área edificada e o delimitador de área sem dados, além da via, da drenagem, da delimitação física, da ferrovia e da vala, que já estavam; a moldura passa a ser procurada primeiro em `aux_moldura_area_continua_a`. As máscaras já eram as da regra (massa d'água, área sem dados e área edificada, construídas e gravadas), e a face sem centroide segue apontada, como no `sem_centroide=flag`.
5. **Borda da máscara como linha.** O DSGTools descarta a face dentro da máscara, mas não usa a borda dela como linha, ao contrário do motor ("as linhas de Y passam a delimitar X"). Por isso o delimitador de área sem dados entrou entre as linhas dos passos 29 e 30. Os delimitadores de massa d'água e de área edificada, que a regra já pede como linha, fazem o mesmo papel para as máscaras de massa d'água e de área edificada.
6. **Camada de flag do unicode inválido de linha:** `flags_unicode_invalido_l` (era `lags_unicode_invalido_l`), na variante do tema de `manipulacao_preliminar_geometria` e nos `flagLayerNames` dos passos 1, 9, 13 e 18.
7. **Camada inexistente no modelo de geometria:** o `batchrunalgorithm_4` de `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_vegetacao` citava `delimitador_vegetacao_ll`, e passa a citar `delimitador_vegetacao_l`.

## Resultado no banco de teste

Num banco Topo 2.0 vazio com feições sintéticas de cada caso, os mesmos dados recarregados a cada rodada, o arquivo da primeira rodada (A) contra o atual (B):

- **Passo 28.** A falhou pelo id antigo. B construiu os 2 corpos d'água (16e-6 e 4e-6 grau²), e a saída entrou no projeto como `corpos_dagua`.
- **Passo 29.** A construiu um polígono de área edificada dentro da massa d'água e apontou 2 conflitos de atributo, um num anel cortado por delimitação física e outro num anel cortado por drenagem. B descartou o polígono dentro da massa d'água, separou os dois anéis sem conflito e abriu o buraco da área sem dados.
- **Passo 30.** A construiu 2 vegetações e apontou conflito onde a mobilidade urbana e a barragem separam tipos diferentes. B construiu 5, separou os tipos pela mobilidade urbana e pela barragem, e descartou, sem flag, a face do lago interno construído no passo 28.
- **Passo 1 (unicode).** A pôs a flag de uma vala com caractere inválido em `lags_unicode_invalido_l`, e B em `flags_unicode_invalido_l`, que é o nome que o workflow espera.
- **Modelo de geometria.** B apontou a autointerseção de uma linha de `delimitador_vegetacao_l`, que A, ao procurar em `delimitador_vegetacao_ll`, não via.

## Lacunas: o que o DSGTools não expressa

- **Linha obrigatória além do delimitador.** Só o `BOUNDARY_LINE_LAYER` é conferido como delimitador não utilizado. `delimitador_massa_dagua_l` e `delimitador_area_edificada_l`, obrigatórios nas linhas 95 e 102, entram como linhas comuns, e na área edificada o mesmo vale para `delimitador_massa_dagua_l` (linha 79).
- **Filtro de linha.** A massa d'água usa a via e a ferrovia só sobre barragem ou dique (`tipo_elemento_viario in 601,602`, linhas 19, 20, 37 e 38), e o parâmetro de linhas do DSGTools não aceita filtro: as duas ficam fora do passo 28.
- **Área sem dados construída.** O workflow não constrói a área sem dados (linhas 63 a 68): a máscara é a camada gravada `llp_area_sem_dados_a`.
- **Moldura sem alternativa no passo 29.** Ele aponta `aux_moldura_area_continua_a` sem a ordem de procura do passo 30. Se a camada não estiver no projeto, o passo roda sem moldura.

## Pendências

- **Passos de construção e o motor dsg_topology.** As três construções do DSGTools ficam, enquanto o motor não grava no banco nem está no SAP Operador, e agora seguem as mesmas linhas e máscaras do `topo20.regras`, salvo as lacunas acima.
- **Original de `gerais_edit_area_edificada` com defeito.** `manipulacao_preliminar_geometria` ainda gera `lags_unicode_invalido_l`. Este workflow usa a variante do tema, e a correção do original fica para quem cuida da pasta compartilhada.

## Passos com GRASS: reclassificados na segunda rodada

Limpezas e simplificação (passos 6, 8 e 16) usam GRASS. Na primeira rodada falharam com "GRASS GIS folder is not configured", e a falha era do executor de teste, não do modelo: o Python do QGIS sem interface (`python-qgis.bat`) não carrega o ambiente do GRASS, que o `qgis.bat` da instalação carrega (`apps/grass/grass84/etc/env.bat`, que define `GISBASE`). Com esse ambiente, rodaram no banco de teste: as limpezas partiram as linhas nas interseções, a simplificação as juntou de novo, e a limpeza suave também alterou a geometria da `cobter_massa_dagua_a`, que entra na lista de camadas do passo. O CRS do projeto (EPSG:4674, o do projeto que o SAP monta) não mudou nenhum passo deste workflow: os que falham sem ele falham igual com ele, pelo mesmo motivo.

## Defeitos que o porte não corrige

- **Snap hierárquico** (passo 12) falha fora da interface com "A field with the same name (featid) already exists", com o projeto com e sem CRS, e o modelo da 1.4 falha igual. A conferência fica para o operador, no QGIS com a interface.

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 26, `gerais_edit_area_edificada/identificar_pontas_soltas_pequenas_falso_positivo.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

A prova A/B está no README da ferrovia (`modelo_qgis/ferrovia/README.md`): o ramal curto que termina numa via deixa de sair, e o ramal curto de ponta livre continua apontado.
