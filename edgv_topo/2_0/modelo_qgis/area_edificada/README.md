# EDGV Topo 2.0: Modelos QGIS Área Edificada

------------------------------------

Modelos e workflow do DSGTools para a área edificada na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 em 2026-12-08, no porte dos modelos para a Topo 2.0, e alinhados às regras de construção do motor dsg_topology na segunda rodada do porte, no mesmo dia.

## Classes utilizadas

- delimitador_area_edificada_l e centroide_area_edificada_p, que constroem a área edificada;
- cobter_massa_dagua_a e llp_area_sem_dados_a, como máscaras da construção;
- delimitador_massa_dagua_l, delimitador_vegetacao_l, delimitador_area_sem_dados_l, delimitador_elemento_hidrografico_l, elemnat_trecho_drenagem_l, elemnat_curva_nivel_l, infra_via_deslocamento_l, infra_ferrovia_l, infra_barragem_l, infra_vala_l, infra_mobilidade_urbana_l, infra_elemento_viario_l e llp_delimitacao_fisica_l, como vizinhas no snap, no compartilhamento de vértices e nas linhas da construção;
- aux_moldura_area_continua_a, a moldura da construção; nos demais passos, aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/area_edificada.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/area_edificada/` (9 .model3 e o `snap_hierarquico_area_edificada.json`), dos quais `seccionar_linhas_com_linhas` e `linha_para_multilinha_delimitador_area_edificada` não entram no workflow;
- modelos gerais: `edgv_topo/2_0/modelo_qgis/gerais_edit_area_edificada/`, compartilhados com a vegetação. Dois deles têm variante na pasta do tema, que é a que o workflow embute: `manipulacao_preliminar_geometria` (camada de flag `flags_unicode_invalido_l`) e `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos` (camada `delimitador_vegetacao_l`). Os originais de `gerais_edit_area_edificada` ainda trazem os dois defeitos (ver Pendências).

A coluna Modelo diz de onde vem cada passo: o workflow procura o arquivo primeiro na pasta do tema e depois em `gerais_edit_area_edificada`. Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `area_edificada/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `area_edificada/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Identifica problemas de construção entre geometrias | `gerais_edit_area_edificada/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 4 | Unir linhas com mesmo conjunto de atributos | `gerais_edit_area_edificada/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | avisa | não |
| 5 | Identificar linhas entrelaçadas em delimitadores de área edificada | `area_edificada/identifica_area_edificada_entrelacada.model3` | `flags_linhas_entrelacadas` | para | não |
| 6 | Limpeza Suave das Linhas | `gerais_edit_area_edificada/limpeza_suave_linhas.model3` | `saida_clean_flags` | para | não |
| 7 | Identifica problemas de construção entre geometrias pós limpeza suave | `area_edificada/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 8 | Limpeza completa das linhas | `gerais_edit_area_edificada/limpeza_completa_linhas.model3` | `saida_clean_flags` | para | não |
| 9 | Manipulação preliminar de geometrias pós limpeza completa | `area_edificada/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 10 | Identifica geometrias inválidas (com correção) e ângulos pequenos pós limpeza completa | `area_edificada/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 11 | Identifica problemas de construção entre geometrias pós limpeza completa | `gerais_edit_area_edificada/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 12 | Snap Hierárquico | `area_edificada/snap_hierarquico_area_edificada.model3` | - | para | não |
| 13 | Manipulação preliminar de geometrias pós snap | `area_edificada/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 14 | Identifica geometrias inválidas (com correção) e ângulos pequenos pós snap | `area_edificada/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 15 | Unir linhas com mesmo conjunto de atributos pós snap | `gerais_edit_area_edificada/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 16 | Simplificação de Douglas-Peucker | `gerais_edit_area_edificada/simplificacao_linhas.model3` | `flags_simplificacao` | para | não |
| 17 | Corrige compartilhamento de vértices entre camadas | `gerais_edit_area_edificada/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 18 | Manipulação preliminar de geometrias pós correção de vértices | `area_edificada/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_p`, `flags_unicode_invalido_l` | para | não |
| 19 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `area_edificada/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 20 | Identifica problemas de compartilhamento de vértices | `gerais_edit_area_edificada/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 21 | Identificar geometrias com densidade incorreta de vértices | `gerais_edit_area_edificada/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 22 | Identificar undershoot com moldura e conexão de linhas | `gerais_edit_area_edificada/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot` | para | não |
| 23 | Identificar Z | `gerais_edit_area_edificada/identifica_z.model3` | `flag_z` | para | não |
| 24 | Identificar overlaps dentro da mesma camada | `gerais_edit_area_edificada/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 25 | Identificar pontas soltas de delimitadores de area edificada e linhas não segmentadas | `area_edificada/identificar_pontas_soltas_delimitadores_area_edificada.model3` | `flags_elem_rede_nao_segmentados` | para | não |
| 26 | Identificar pontas soltas pequenas | `gerais_edit_area_edificada/identificar_pontas_soltas_pequenas_falso_positivo.model3` | `flags_pontas_soltas_pequenas` | para | não |
| 27 | Identificar linhas não mergeadas com mesmo atributo | `gerais_edit_area_edificada/identificar_linhas_nao_mergeadas_com_mesmo_atributo.model3` | `flag_linhas_nao_mergadas` | para | não |
| 28 | Conferência geral de atributos | `area_edificada/conferencia_geral_de_atributos.model3` | `atributos_incomuns`, `flags_erros_atributos` | para | não |
| 29 | Identificar erros na área edificada gerada | `area_edificada/constroi_area_edificada_final.model3` | `area_edificada`, `delimitadores_nao_utilizados_area_edificada`, `flag_invalida_poligono_area_edificada`, `flags_poligonos_area_edificada`, `holes_area_edificada` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4, que é o que roda na produção. A pasta `area_edificada` da 1.4 guardava como `constroi_area_edificada.model3` o passo que o workflow chama `constroi_area_edificada_final`, e ele entra aqui com o nome do passo.
2. **Camadas.** `delimitador_area_construida_l` vira `delimitador_area_edificada_l`, pelo mapa de classes Topo 1.3 para Topo 1.4 encadeado ao da conversão Topo 1.4 para Topo 2.0, porque o nome era da 1.3 e sobrou nos modelos da 1.4. `infra_delimitacao_fisica_l`, que não existe em nenhuma das três versões, vira `llp_delimitacao_fisica_l`, a única classe de delimitação física da 1.3 e da 2.0. As demais passam 1:1 pelo mapa da conversão Topo 1.4 para Topo 2.0, e `moldura` é a camada do SAP.
3. **`infra_elemento_viario_p` sai do snap hierárquico** (modelo e .json), por não ter par 1:1: a 1.4 e a 2.0 só têm a linha `infra_elemento_viario_l`, e o ponto `aux_elemento_viario_p` da 2.0 é fila de trabalho, não feição produzida (decisão do chefe, 2026-12-08).
4. **Lista negra de atributos** (manipulação preliminar, unir linhas, limpezas, simplificação, construção do polígono). Saem as quatro colunas de autoria, que deixaram o modelo, e os campos que não existem na 2.0. Entram as dez colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao`, `escala_minima_derivacao`). Na construção, a entrada `'id,observacao'` da 1.4 era um nome só, que não casa com campo nenhum, e foi dividida em `id` e `observacao`.
5. **Passo de ortografia do `nome` do centroide excluído** (decisão do chefe, 2026-12-08). O centroide de área edificada da 2.0 não tem `nome`, e o passo não tem o que verificar. O workflow passou de 30 para 29 passos.
6. **Construção da área edificada** (`constroi_area_edificada_final`). O `refactorfields` perdeu os mapeamentos de `nome` e `densamente_edificada`, que não existem no centroide da 2.0 (decisão do chefe, 2026-12-08).
7. **Passo 28, conferência geral de atributos** (decisão do chefe, 2026-12-08). Embute nos parâmetros TEXT e RULEDATA o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` (195 regras) e confere todas as classes, não só a área edificada. Arquivo e passo trocaram de nome: `conferencia_geral_de_atributos.model3`, rótulo "Conferência geral de atributos" (era `identifica_erros_atributacao_densamente_edificado`). Quando o arquivo de regras mudar, regere o workflow.
8. **Regras em .json da 1.4 não portadas** (decisão do chefe, 2026-12-08): `erro_de_atributacao_densamente_edificada.json` e `falta_atributo_centroide_area_edif.json`.
9. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0`, e o workflow passa a se chamar "Área Edificada EDGV Topo 2.0".

## Decisões da segunda rodada

1. **Construção alinhada ao `topo20.regras`** (repositório `1cgeo/dsg_topology`, branch `main`, commit d32566f, `nucleo/regras/topo20.regras`), linhas 76 a 88. O passo 29 usa como delimitador `delimitador_area_edificada_l` (linha 77) e como linhas a via, o delimitador de massa d'água, a drenagem, a ferrovia, a barragem, a vala, a mobilidade urbana e a delimitação física (linhas 78 a 85); a moldura é `aux_moldura_area_continua_a`, que o cabeçalho define como "moldura" (linha 22). Antes, o passo não usava a delimitação física, e procurava a moldura em `aux_moldura_a` primeiro.
2. **Máscaras** (linhas 87 e 88, e a definição de máscara nas linhas 7 a 9). Os polígonos de restrição passam a ser `cobter_massa_dagua_a` e `llp_area_sem_dados_a`, e a face de área edificada que cai dentro deles é descartada. Este workflow não constrói a massa d'água nem a área sem dados, então a máscara é a camada gravada no banco. O DSGTools descarta a face, mas não usa a borda da máscara como linha, ao contrário do motor ("as linhas de Y passam a delimitar X"): por isso `delimitador_area_sem_dados_l` entrou entre as linhas da construção. O delimitador de massa d'água já estava.
3. **Igualdade de atributos e face sem centroide.** A lista negra deixa comparar só os atributos do centroide que não são de controle, o que cobre `assentamento_precario` (linha 76), e a face sem centroide é suprimida, como no `sem_centroide=suprime` da regra.
4. **Camada de flag do unicode inválido de linha:** `flags_unicode_invalido_l` (era `lags_unicode_invalido_l`), na variante do tema de `manipulacao_preliminar_geometria` e nos `flagLayerNames` dos passos 1, 9, 13 e 18.
5. **Camada inexistente no modelo de geometria:** o `batchrunalgorithm_4` de `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos` citava `delimitador_vegetacao_ll`, e a variante do tema cita `delimitador_vegetacao_l`.

## Resultado no banco de teste

Num banco Topo 2.0 vazio com feições sintéticas de cada caso, os mesmos dados recarregados a cada rodada, o arquivo da primeira rodada (A) contra o atual (B):

- **Passo 29.** A construiu um polígono de área edificada dentro da massa d'água, deixou o anel cortado por delimitação física com conflito de atributos, e não abriu o buraco da área sem dados. B descartou o polígono dentro da massa d'água, separou as duas áreas pela delimitação física (sem conflito) e abriu os buracos da massa d'água e da área sem dados. Um anel cortado por drenagem, que A já separava, separou nos dois.
- **Passo 1 (unicode).** A pôs a flag de uma vala com caractere inválido em `lags_unicode_invalido_l`, e B em `flags_unicode_invalido_l`, que é o nome que o workflow espera.
- **Modelo de geometria, modo de correção.** Uma linha degenerada de `delimitador_vegetacao_l` (dois pontos iguais) ficou no banco com A e foi apagada com B (8 para 7 feições).
- **Passo 28.** Com o nome novo, rodou e apontou 1 erro de atributo em `infra_via_deslocamento_l`.

## Lacunas: o que o DSGTools não expressa

- **Linha obrigatória além do delimitador.** Só o `BOUNDARY_LINE_LAYER` é conferido como delimitador não utilizado, e `delimitador_massa_dagua_l`, obrigatório na linha 79, entra como linha comum, sem essa cobrança.
- **Máscara construída na hora.** O motor usa a massa d'água e a área sem dados que ele mesmo constrói antes; aqui a máscara é a camada gravada, que pode estar desatualizada em relação aos delimitadores.
- **Moldura sem alternativa.** A construção aponta `aux_moldura_area_continua_a` sem a ordem de procura dos outros passos. Se a camada não estiver no projeto, o passo roda sem moldura.
- **Buraco da máscara na flag.** `holes_area_edificada` aponta os buracos abertos pela máscara, que não são erro.

## Pendências

- **Passos de construção e o motor dsg_topology.** A construção por delimitador e centroide do DSGTools fica, enquanto o motor não grava no banco nem está no SAP Operador, e agora segue as mesmas linhas e máscaras do `topo20.regras`, salvo as lacunas acima.
- **Originais de `gerais_edit_area_edificada` com defeito.** `manipulacao_preliminar_geometria` ainda gera `lags_unicode_invalido_l`, e `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos` ainda cita `delimitador_vegetacao_ll`. Este workflow usa as variantes do tema; os workflows de ferrovia, interseção e via de deslocamento embutem `lags_unicode_invalido_l`. A correção do original fica para quem cuida da pasta compartilhada.

## Passos com GRASS: reclassificados na segunda rodada

Limpezas e simplificação (passos 6, 8 e 16) usam GRASS. Na primeira rodada falharam com "GRASS GIS folder is not configured", e a falha era do executor de teste, não do modelo: o Python do QGIS sem interface (`python-qgis.bat`) não carrega o ambiente do GRASS, que o `qgis.bat` da instalação carrega (`apps/grass/grass84/etc/env.bat`, que define `GISBASE`). Com esse ambiente, rodaram no banco de teste: as limpezas partiram as linhas nas interseções, a simplificação as juntou de novo, e a limpeza suave também alterou a geometria da `cobter_massa_dagua_a`, que entra na lista de camadas do passo. O CRS do projeto (EPSG:4674, o do projeto que o SAP monta) não mudou nenhum passo deste workflow: os que falham sem ele falham igual com ele, pelo mesmo motivo.

## Defeitos que o porte não corrige

- **`seccionar_linhas_com_linhas`** está na pasta do tema mas não entra no workflow. Na primeira rodada falhava com "At least one reference line layer is required"; o arquivo é de outra frente do porte, que o alterou na segunda rodada, e não foi conferido aqui.
- **Snap hierárquico** (passo 12) falha fora da interface com "A field with the same name (featid) already exists", com o projeto com e sem CRS, e o modelo da 1.4 falha igual. A conferência fica para o operador, no QGIS com a interface.

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 26, `gerais_edit_area_edificada/identificar_pontas_soltas_pequenas_falso_positivo.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

A prova A/B está no README da ferrovia (`modelo_qgis/ferrovia/README.md`): o ramal curto que termina numa via deixa de sair, e o ramal curto de ponta livre continua apontado.
