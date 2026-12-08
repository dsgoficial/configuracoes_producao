# EDGV Topo 2.0: Modelos QGIS Área sem Dados da Carta Ortoimagem

------------------------------------

Modelos e workflow do DSGTools para área sem dados da carta ortoimagem na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais para Carta Ortoimagem (`lp_cdgv_orto_edgv_30topo20.json`), subfase "Extração de Área sem Dados". Portados da EDGV 3.0 Orto 2.5 em 2026-12-08. A carta ortoimagem sai da Topo 2.0, com o corte do produto aplicado na criação do banco de edição.

## Classes utilizadas

- aux_observacao_a;
- aux_observacao_l;
- aux_observacao_p;
- aux_revisao_a;
- aux_revisao_l;
- aux_revisao_p;
- centroide_area_sem_dados_p;
- centroide_elemento_hidrografico_p;
- centroide_ilha_p;
- centroide_massa_dagua_p;
- delimitador_area_sem_dados_l;
- delimitador_elemento_hidrografico_l;
- delimitador_massa_dagua_l;
- elemnat_curva_nivel_l;
- elemnat_elemento_hidrografico_l;
- elemnat_elemento_hidrografico_p;
- elemnat_ilha_p;
- elemnat_sumidouro_vertedouro_p;
- elemnat_trecho_drenagem_l;
- infra_barragem_a;
- infra_barragem_l;
- infra_ferrovia_l;
- infra_via_deslocamento_l;
- llp_delimitacao_fisica_l;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/orto/area_sem_dados.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/orto/area_sem_dados/` (6);
- modelos gerais da carta ortoimagem usados pelo workflow: `edgv_topo/2_0/modelo_qgis/orto/gerais/` (14), que não se editam pelo tema: o conserto que mudaria um geral vira variante na pasta do tema.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `orto/gerais/manipulacao_preliminar_geometria.model3` | - | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Unir linhas com mesmo conjunto de atributos | `orto/area_sem_dados/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | Identificar linhas entrelaçadas | `orto/area_sem_dados/identifica_linhas_entrelacadas_delimitador_area_sem_dados_l.model3` | `flags_linhas_entrelacadas` | para | não |
| 5 | Limpeza suave das linhas | `orto/gerais/limpeza_suave_linhas.model3` | - | para | sim |
| 6 | Identifica problemas de construção entre geometrias | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 7 | Corrige compartilhamento de vértices entre camadas | `orto/gerais/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 8 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 9 | Snap do Delimitador de Area sem Dados | `orto/area_sem_dados/snap_area_sem_dados.model3` | - | para | não |
| 10 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós snap | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 11 | Limpeza completa das linhas | `orto/gerais/limpeza_completa_linhas.model3` | - | para | sim |
| 12 | Identifica problemas de construção entre geometrias pós limpeza completa | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_p`, `flags_l`, `flags_a` | para | não |
| 13 | Simplificação de Douglas-Peucker | `orto/gerais/simplificacao_linhas.model3` | - | para | sim |
| 14 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós simplificação | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | - | para | não |
| 15 | Identifica problemas de compartilhamento de vértices | `orto/gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 16 | Identificar geometrias com densidade incorreta de vértices | `orto/gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 17 | Identificar undershoot com moldura e conexão de linhas | `orto/gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 18 | Identificar Z | `orto/gerais/identifica_z.model3` | `flag_z` | para | não |
| 19 | Identificar overlaps dentro da mesma camada | `orto/gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 20 | Identificar linhas segmentadas com mesmo conjunto de atributos | `orto/gerais/identificar_linhas_nao_unidas_com_mesmo_atributo.model3` | - | para | não |
| 21 | Identificar pontas soltas pequenas nas linhas | `orto/area_sem_dados/identificar_pontas_soltas_pequenas_delimitador_area_sem_dados_l.model3` | `flags_pontas_soltas_pequenas` | para | não |
| 22 | Identificar erros de ortografia no atributo nome | `orto/gerais/identifica_erro_ortografia_atributo_nome.model3` | - | para | sim |
| 23 | Identificar erros de atributação | `orto/area_sem_dados/identifica_erros_atributacao.model3` | - | para | sim |
| 24 | Construir poligono de Area sem Dados | `orto/area_sem_dados/construcao_de_poligonos_area_sem_dados.model3` | `flag_delimitadores_nao_utilizados`, `flag_llp_area_sem_dados_a`, `flag_poligonos_sem_centroide`, `flag_vertices_invalidos` | para | não |

## Decisões do porte da Orto 2.5

1. **Fonte de cada passo.** O XML embutido no workflow da Orto 2.5 (`edgv_orto/2_5/workflow/area_sem_dados_cdgv_orto_25.workflow`), que é o que roda na produção. Em 21 passos o .model3 da pasta da Orto 2.5 diferia do embutido.
2. **Camadas.** Não há mapa oficial Orto 2.5 para Topo 2.0 em modelagens. A tradução encadeia dois mapas oficiais: `conversao_modelagens/arquivos_mapeamento/conversao_pg-edgv-300topo14_pg-edgv-300orto25.json`, lido ao contrário, e `edgv_300_topo/2_0/conversao/conversao_pg-edgv300topo14_pg-edgv-topo20.json`; depois confere o corte do produto em `edgv_300_topo/2_0/conversao/conversao_pg-edgv-topo20_pg-edgv-topo20-carta-orto.json`. Toda camada da Orto 2.5 que o workflow cita passa com o mesmo nome. Nenhuma camada fora do corte depois da rodada 2: o passo 16 citava `infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l`, que saíram.
3. **Lista negra de atributos.** Saem `operador_criacao`, `data_criacao`, `operador_atualizacao` e `data_atualizacao`, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem na Topo 2.0, além das duplicatas. Entram as colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`) e, onde a lista já ignorava a edição (`texto_edicao`), os atributos de edição da 2.0 (`ancora_horizontal`, `ancora_vertical`, `config_comprimento_simb`, `exibir_lado_simbologia`, `exibir_linha_rotulo`, `exibir_ponta_simbologia`, `exibir_rotulo_aproximado`, `largura_simbologia`, `ordem_simbologia`, `posicao_rotulo`, `rank_zoom`, `simb_ponto` e `suprimir_simbologia`).
4. **Regras de atributo** embutidas em TEXT e RULEDATA: o texto de `edgv_topo/2_0/regra_atributacao/orto/area_sem_dados.json` no commit do porte (59 regras). Quando o arquivo mudar, regere o workflow. Na Orto 2.5 o workflow embutia 179 regras que não são as do tema: 172 delas estão no `regras_300_topo.json` da Topo 1.3 (legado).
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0_Orto`, para os modelos da carta ortoimagem não se misturarem aos da carta topográfica na caixa de ferramentas. O workflow passa a se chamar "{DISPLAY}".
6. **Gerais e variantes.** O modelo que mora em `gerais/` na Orto 2.5 vai para `orto/gerais/` na variante portada comum a dois ou mais temas; a variante que só este tema usa fica na pasta do tema. A sincronia procura primeiro a pasta do tema e depois `orto/gerais/`: um nome que o tema usa como geral não existe na pasta do tema, e a variante desse nome leva o sufixo do tema.

## Rodada 2 (2026-12-08): consertos e alinhamento ao motor de topologia

- **Passos 6 e 12, problemas de construção entre geometrias.** Apontam a variante geral, que define o tipo de saída (OUTPUT_TYPE) em cada rodada em lote; a variante do tema não definia, e a junção das flags parava com "All layers must have same geometry type". Prova no dado sintético completo do tema: antes, o passo falha; depois, roda e aponta 1 área, 9 linhas e 7 pontos.
- **Passo 24, construção do polígono de área sem dados, alinhada a `nucleo/regras/topo20.regras` (repositório `dsg_topology`, branch `main`, commit `d32566f`), linhas 63 a 71.** Entra `llp_delimitacao_fisica_l` (linha 70) entre as linhas de restrição, que já tinham `infra_via_deslocamento_l`, `infra_ferrovia_l`, `elemnat_trecho_drenagem_l`, `delimitador_massa_dagua_l` e `infra_barragem_l` (linhas 65 a 69). O delimitador é `delimitador_area_sem_dados_l` (linha 64), o centroide `centroide_area_sem_dados_p` e a área sem centroide é suprimida (linha 63), como já estava. Prova: três lados de delimitador e o quarto de cerca, com centroide dentro; antes, o polígono construído é a moldura inteira (0,03 grau quadrado) e 1 delimitador fica não utilizado; depois, o polígono é o quadrado (0,000016 grau quadrado) e nenhum delimitador sobra. No dado sintético completo do tema, sem cerca, o passo dá o mesmo resultado antes e depois.
- **Densidade de vértices: o geral foi limpo (decisão do chefe, 2026-12-08).** O geral `orto/gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` citava `infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l`, fora do corte; as duas saíram da lista, que ficou `infra_ferrovia_l,infra_via_deslocamento_l`, e o passo deste tema usa o geral. A variante que o tema tinha na própria pasta, igual ao geral limpo folha a folha, foi apagada (o mesmo em área sem dados, ferrovia, hidrografia e via de deslocamento).
- **O que a regra pede e o algoritmo do DSGTools não expressa** (`buildpolygonsfromcenterpointsandboundariesalgorithm`), registrado sem inventar: a linha de restrição com filtro de atributo (via e ferrovia sobre barragem ou dique, `tipo_elemento_viario in 601,602`, topo20.regras linhas 37, 38, 45, 46, 54 e 55), que fica fora da restrição; o segundo delimitador obrigatório (`delimitador_massa_dagua_l` na área sem dados e no elemento hidrográfico, linhas 52 e 68), que entra como restrição e por isso não é cobrado quando não separa duas faces; os atributos que devem ser iguais entre centroides da mesma face (`iguais=`), porque o algoritmo compara todos os atributos fora da lista negra; e a moldura, que o algoritmo recebe como limite geográfico (`aux_moldura_a` e afins) e não como o anel de `aux_moldura_area_continua_a` da linha 22, que fica fora do corte da carta ortoimagem.

## Pendências

- **`llp_delimitacao_fisica_l` não é carregada na subfase.** A regra do motor a põe entre as linhas da área sem dados, e o modelo agora a cita, mas a subfase "Extração de Área sem Dados" da linha `lp_cdgv_orto_edgv_30topo20.json` não carrega a camada; sem ela no projeto, a lista a pula. Proposta: incluir a camada na subfase (a linha de produção não é desta obra).

## Limites do teste fora da interface (não são defeito do porte)

- **GRASS.** Limpeza suave, limpeza completa e simplificação usam o GRASS, que o runner fora da interface não tem configurado; não rodaram no teste, como não roda nenhum modelo que chama o GRASS nesse ambiente.
- **Unicode inválido.** A manipulação preliminar de geometrias pede o canvas do QGIS no passo de unicode e falha fora da interface, como na Topo 1.4; antes de falhar, o runner grava o que os passos anteriores do modelo já editaram (remoção de feição duplicada). A variante de hidrografia não tem o passo de unicode e rodou.
- **Snap hierárquico.** Falha fora da interface com "A field with the same name (featid) already exists", defeito que já existia na 1.4 (no teste da rodada 1 falhou em via de deslocamento e em hidrografia; na ferrovia rodava porque a referência era a via, ausente do projeto, e com a ferrovia como referência falha igual).
- **CRS do projeto.** Na rodada 2 os seis workflows e os modelos do SAP rodaram de novo com o projeto em EPSG:4674, o CRS do projeto que o SAP monta. Nenhuma falha mudou de classe: as de GRASS, unicode, snap hierárquico, direcionamento da drenagem e geometria inválida do dado de teste seguem iguais, e nenhum passo falhou por camada que não carrega ou por reprojeção.
- A conferência desses passos fica para o operador, no QGIS com a interface.

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 21, `orto/area_sem_dados/identificar_pontas_soltas_pequenas_delimitador_area_sem_dados_l.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

A prova A/B está no README da ferrovia (`modelo_qgis/ferrovia/README.md`): o ramal curto que termina numa via deixa de sair, e o ramal curto de ponta livre continua apontado.
