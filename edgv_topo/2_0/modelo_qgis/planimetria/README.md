# EDGV Topo 2.0: Modelos QGIS Planimetria

------------------------------------

Modelos e workflow do DSGTools para a planimetria na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 (`edgv_topo/1_4/workflow/planimetria.workflow`) em 2026-12-08, pelo método do piloto da ferrovia, com os consertos da rodada 2 do mesmo dia (decisões 9 e 10).

## Classes utilizadas

Os passos gerais rodam sobre todas as camadas carregadas, pela expressão sobre `@layers` que exclui rascunho, revisão, validação, auxiliares, moldura e flags. Os passos do tema citam por nome:

- centroide_massa_dagua_p e delimitador_massa_dagua_l;
- constr_deposito_a e _p, constr_edificacao_a e _p, constr_extracao_mineral_a e _p, constr_ocupacao_solo_a, _l e _p;
- elemnat_elemento_fisiografico_a, _l e _p, elemnat_trecho_drenagem_l;
- infra_alteracao_fisiografica_antropica_l, infra_barragem_l, infra_elemento_energia_a, _l e _p, infra_elemento_infraestrutura_a, _l e _p, infra_ferrovia_l, infra_pista_pouso_a, _l e _p, infra_via_deslocamento_l;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/planimetria.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/planimetria/` (5 próprios e 3 variantes de modelo geral, explicadas na decisão 7);
- modelos gerais usados pelo workflow: `edgv_topo/2_0/modelo_qgis/gerais/` (13).

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

O `regras_espaciais_planimetria.rules` da pasta da 1.4 não foi portado: o workflow não o lê, porque embute as regras espaciais no passo 29, e o arquivo traz o filtro `"tipo" =1401 or 1801 or 1802`, que é sempre verdadeiro.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | avisa | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `planimetria/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Identifica problemas de construção entre geometrias | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 4 | Unir linhas com mesmo conjunto de atributos | `gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 5 | Identificar linhas entrelaçadas | `planimetria/identifica_linhas_entrelacadas.model3` | `flags_linhas_entrelacadas` | para | não |
| 6 | Limpeza Suave das Linhas | `gerais/limpeza_suave_linhas.model3` | `saida_clean_flags` | avisa | sim |
| 7 | Identifica problemas de construção entre geometrias | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 8 | Corrige compartilhamento de vértices entre camadas | `gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 9 | Manipulação preliminar de geometrias | `gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 10 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `planimetria/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 11 | Limpeza completa das linhas | `gerais/limpeza_completa_linhas.model3` | `saida_clean_flags` | avisa | sim |
| 12 | Manipulação preliminar de geometrias pós limpeza completa | `gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 13 | Identifica problemas de construção entre geometrias pós limpeza completa | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 14 | Unir linhas com mesmo conjunto de atributos | `gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 15 | Simplificação de Douglas-Peucker | `gerais/simplificacao_linhas.model3` | `flags_simplificacao` | para | não |
| 16 | Manipulação preliminar de geometrias pós simplificacao | `gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 17 | Identifica geometrias inválidas (com correção) e ângulos pequenos pós simplificacao | `gerais/identifica_e_corrige_geometria_invalida.model3` | `geometria_invalida` | para | não |
| 18 | Identifica problemas de compartilhamento de vértices | `gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 19 | Identificar geometrias com densidade incorreta de vértices | `planimetria/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 20 | Identificar ângulos de construção incorretos | `planimetria/Angulos_de_construcao_incorretos.model3` | `angulo_construcao_incorreto` | para | não |
| 21 | Identificar undershoot com moldura e conexão de linhas | `planimetria/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 22 | Identificar Z | `gerais/identifica_z.model3` | `flag_z` | para | não |
| 23 | Identificar overlaps dentro da mesma camada | `gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 24 | Identificar overlaps dentro da mesma camada de planimetria polígono | `planimetria/identifica_overlaps_planimetria_poligono.model3` | `flags_overlaps` | para | não |
| 25 | Identificar pontas soltas e linhas não segmentadas | `planimetria/identificar_linhas_nao_segmentadas_nas_interseccoes_planimetria.model3` | `flags_elem_rede_nao_segmentados` | para | não |
| 26 | Identificar pontas soltas pequenas nas linhas | `gerais/identificar_pontas_soltas_pequenas.model3` | `flags_pontas_soltas_pequenas` | para | não |
| 27 | Identificar erros de ortografia no atributo nome | `gerais/identifica_erro_ortografia_atributo_nome.model3` | `saida_verifica_ortografia_nome` | para | não |
| 28 | Identificar erros de atributação | `gerais/identifica_erros_atributacao.model3` | `atributos_incomuns`, `flags_erros_atributos` | para | não |
| 29 | Identifica erro de relacionamento espacial | `planimetria/identifica_erros_relacionamentos_espaciais_planimetria.model3` | `flags_linha`, `flags_pontos`, `flags_poligonos` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4, que é o que roda na produção. Nove passos tinham o .model3 da pasta da 1.4 diferente do embutido, e o `identificar_pontas_soltas_pequenas` nem tinha arquivo na pasta: vale o embutido.
2. **Camadas.** Toda camada citada passa 1:1, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0 (`conversao_pg-edgv300topo14_pg-edgv-topo20.json`, no repositório `modelagens`); nenhum nome mudou. `moldura` é a camada do SAP e não muda.
3. **Códigos de domínio.** Os códigos dos filtros do passo 29 têm o mesmo nome na 1.4 e na 2.0, conferidos tabela a tabela contra os dois master files, e a conversão não remapeia código nenhum (o `mapeamento_atributos` é vazio). Depois da rodada 2, todo código citado num filtro é admitido pela primitiva que o filtro lê: 26 nos filtros por expressão e por atributo e 19 nas regras espaciais.
4. **Lista negra de atributos** (manipulação preliminar, unir linhas, limpeza completa, simplificação e construção dos polígonos de massa d'água). Saem as quatro colunas de autoria e os campos que não existem na 2.0; entram as dez colunas da extensão que não são chave da feição e, onde a lista já ignorava `texto_edicao`, os treze atributos de edição da 2.0. No banco de teste, com duas vias contíguas de mesmo conjunto de atributos, o modelo da 1.4 não uniu nada e o portado uniu as duas (4 para 3 vias).
5. **Lista negra malformada no passo 29.** O `buildpolygonsfromcenterpointsandboundaries` da 1.4 recebia a lista como UM item, `"id,observacao,operador_criacao,data_criacao,operador_atualizacao,data_atualizacao"`, que o QGIS lê como um nome de campo só e que não casa com campo nenhum. O porte dividiu o item em campos e aplicou a regra da decisão 4. Prova isolada no banco de teste, com dois centroides de massa d'água iguais menos a observação e o geocódigo: a lista da 1.4 aponta "Polygon with more than one center point with conflicting attributes" e não constrói o polígono; a portada constrói o polígono e não aponta conflito.
6. **Regras de atributo** embutidas em `identifica_erros_atributacao` (TEXT e RULEDATA): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` no HEAD (195 regras). Quando o arquivo mudar, regere o workflow.
7. **Variantes de modelo geral.** Três modelos gerais estão embutidos neste workflow com conteúdo diferente da pasta `gerais/` da 2.0: `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas` e `identifica_geometrias_com_densidade_incorreta_de_vertices` (só linhas, onde a pasta usa linhas e polígonos) e `identifica_undershoot_moldura_conexao_linhas` (o nome do parâmetro de moldura vem entre aspas, `'GEOGRAPHIC_BOUNDARY'`, e a saída tem a definição antiga). A divergência já existia entre os workflows da 1.4. O chefe decidiu em 2026-12-08 preservar o comportamento: a versão deste workflow fica na pasta do tema, com o mesmo nome.
8. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0`, e o workflow passa a se chamar "Planimetria EDGV Topo 2.0".
9. **Defeitos de lógica do passo 29, herdados da 1.4 e consertados na rodada 2.**
   - Elemento de energia em ponto dentro de massa d'água (`native:extractbyexpression_6`): o filtro `"tipo" NOT LIKE '408' OR "tipo" NOT LIKE '407'` era sempre verdadeiro e marcava também a hidrelétrica e a maré-motriz. Passou a `"tipo" NOT LIKE '408' AND "tipo" NOT LIKE '407'`, como nos filtros irmãos de área e de linha e como diz a descrição da caixa ("que nao pode estar dentro de massa d agua"). No motor de expressão do QGIS, o filtro antigo seleciona os 15 códigos que o ponto admite e o novo seleciona 13, sem 407 e 408.
   - Regra "Elemento energia area sem um elemento energia ponto dentro.": o filtro `"tipo" = 1401 OR "tipo" = 1801 OR "tipo" = 1802` passou a `"tipo" = 1801 OR "tipo" = 1802`. O 1401 é Torre de energia, que a área não admite na 1.4 nem na 2.0, e o banco de teste recusa a inserção (`infra_elemento_energia_a_tipo_check`).
   - Infraestrutura em área fora da massa d'água (`native:extractbyexpression_3`): saiu o 901 (Comporta), que a área não admite (o banco recusa, `infra_elemento_infraestrutura_a_tipo_check`). Ficam os códigos citados que a área admite: 701, 801, 1400, 1401 (Plataforma de petróleo), 1402 e 1495.
10. **Construção dos polígonos de massa d'água alinhada ao motor de topologia.** A régua é a classe `massa_dagua` de `nucleo/regras/topo20.regras` do repositório `1cgeo/dsg_topology` (branch `main`, commit d32566f), linhas 34 a 39. O `buildpolygonsfromcenterpointsandboundaries` do passo 29 passou a ter:
    - centroide `centroide_massa_dagua_p` e delimitador obrigatório `delimitador_massa_dagua_l` (linhas 34 e 35), como já tinha, com a checagem de delimitador sem uso ligada;
    - como linhas de restrição, a `infra_barragem_l` (linha 36) e a `infra_via_deslocamento_l` e a `infra_ferrovia_l` filtradas por `"tipo_elemento_viario" IN (601, 602)`, sobre barragem ou dique (linhas 37 e 38), por dois filtros novos, `native:extractbyexpression_7` e `_8`. Antes, a lista de restrição era vazia, e a represa fechada por barragem não virava polígono;
    - `sem_centroide=suprime` (linha 34): a face sem centroide deixa de ser apontada (`SUPPRESS_AREA_WITHOUT_CENTROID_FLAG` passou a verdadeiro).
    A massa d'água é a primeira classe da régua e não tem máscara nem dependência de ordem. A drenagem segue fora dos delimitadores (comentário da linha 32).

## Resultado da prova no banco Topo 2.0 de teste

Os 29 passos rodaram em ordem no QGIS 4, com o DSGTools, contra feições sintéticas válidas e com defeito, e depois o workflow da 1.4 rodou sobre a mesma carga. Os dois apontaram o mesmo número de flags em todo passo que rodou: problemas de construção (1 polígono, a edificação sobreposta), compartilhamento de vértices (1 em cada uma das três verificações), ângulos de construção incorretos (4, na edificação torta), overlaps de polígono (1), pontas soltas pequenas (1, a via de 2 m presa em outra) e erros de atributação (1 atributo incomum e 3 erros). A diferença está na edição: só o portado uniu as vias contíguas.

Rodada 2, passo 29, A/B no banco de teste entre o modelo da rodada 1 e o consertado, com uma lagoa fechada pelo delimitador, três represas em U fechadas por barragem, por via sobre barragem (601) e por ferrovia sobre dique (602), uma via comum (97) cruzando uma represa, e pontos e áreas de energia e de infraestrutura dentro e fora da água:

- antes: 13 flags de ponto e 5 de polígono. As represas não fechavam, a face aberta juntava-se ao resto da moldura e pegava os centroides, e toda feição em terra saía como "dentro de massa d'água" (a torre em terra, o ponto e as duas subestações), enquanto o quebramar em terra deixava de sair como "deveria estar dentro". A hidrelétrica dentro da lagoa também saía, pelo filtro sempre verdadeiro;
- só com o filtro de energia consertado: 12 e 5, porque sai só a hidrelétrica;
- depois: 10 e 4. Saem como dentro da água só a torre da lagoa e as das três represas, inclusive a da metade da represa que a via comum corta, porque a via comum não delimita. O quebramar em terra sai como "deveria estar dentro", e a regra de energia em área aponta a subestação sem ponto e não a que tem ponto.

O passo 29 roda inteiro no runner de teste quando o projeto tem o CRS do banco (EPSG:4674), como o projeto que o SAP monta. A falha da rodada 1 ("Could not load source layer for INPUT: output_... not found") vinha do projeto de teste sem CRS, que fazia o DSGTools reprojetar a camada filtrada da regra espacial.

## Pendências

- **Lacunas do alinhamento ao motor** (decisão 10), onde o algoritmo do DSGTools não expressa a régua:
  - `iguais=nome,tipo,regime`: o DSGTools compara todo campo fora da lista negra. Hoje dá no mesmo, porque os campos do centroide fora da lista são exatamente `nome`, `tipo` e `regime`; se a classe ganhar campo, o DSGTools passa a compará-lo e o motor não.
  - `moldura`: para o motor é o anel de `aux_moldura_area_continua_a`; o passo segue usando a primeira camada com feição entre `aux_moldura_a`, `moldura` e `aux_moldura_area_continua_a`, porque roda por unidade de trabalho, e a moldura da área contínua deixaria a face vazar até a borda da área, onde o delimitador da unidade termina.
  - `obrigatorio`: o algoritmo aponta o delimitador sem uso, mas o passo não publica essa saída, nem antes nem depois do conserto; o `DelimitadorSemSeparacao` do motor não chega ao operador por este passo.
- **Manipulação preliminar** (identificação de unicode inválido) não roda fora da interface do QGIS 4, porque pede o canvas, e o modelo da 1.4 falha igual. **Limpeza suave, limpeza completa e simplificação** usam o GRASS, que o runner de teste não tem configurado.
- **Linhas não segmentadas nas interseções** (passo 25) não mede a via que cruza a ferrovia sem vértice comum. Ele roda o `identifydangles` camada por camada em seis camadas (`constr_ocupacao_solo_l`, `elemnat_elemento_fisiografico_l`, `infra_alteracao_fisiografica_antropica_l`, `infra_elemento_energia_l`, `infra_elemento_infraestrutura_l`, `infra_pista_pouso_l`), sem camada de filtro, e aponta a ponta de linha que termina no meio de outra linha da MESMA camada (T sem vértice) ou a menos de 0,0001 grau dela. No banco de teste apontou 1 flag, a linha de energia que termina no meio de outra; não apontou o T segmentado, o cruzamento em X sem vértice na mesma camada, a ponta solta isolada, a via que cruza a ferrovia nem a via que termina no meio da ferrovia (via e ferrovia nem estão na lista).

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 26, `gerais/identificar_pontas_soltas_pequenas.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

A prova A/B está no README da ferrovia (`modelo_qgis/ferrovia/README.md`): o ramal curto que termina numa via deixa de sair, e o ramal curto de ponta livre continua apontado.
