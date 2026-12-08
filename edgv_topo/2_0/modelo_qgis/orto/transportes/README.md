# EDGV Topo 2.0, carta ortoimagem: Modelos QGIS Transportes

------------------------------------

Modelos do DSGTools para os transportes na carta ortoimagem, sobre o banco Topo 2.0 com o corte do produto. Portados da Orto 2.5 (`edgv_orto/2_5/modelo_qgis/transportes/`) em 2026-12-08, no porte dos modelos soltos: nenhum workflow da Orto 2.5 embute estes modelos. `model_group` é `CDGV_EDGV_Topo_2_0_Orto`.

## Camadas

`infra_ferrovia_l` e `infra_via_deslocamento_l`, mais a moldura (`aux_moldura_a`, `moldura` ou `aux_moldura_area_continua_a`, a primeira com feição). A tradução da Orto 2.5 para a Topo 2.0 é o inverso do mapa Topo 1.4 para Orto 2.5 (`conversao_pg-edgv-300topo14_pg-edgv-300orto25.json`) encadeado ao mapa Topo 1.4 para Topo 2.0, e o corte é o do produto (`conversao_pg-edgv-topo20_pg-edgv-topo20-carta-orto.json`, 2026-12-07).

`infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l` estão fora do corte da carta ortoimagem e saíram de todas as listas na rodada 2 (2026-12-08), em 11 modelos. No `identifica_linhas_segmentadas_com_mesmo_conjunto_de_atributos_transportes_carta_orto` saíram também os dois passos cuja entrada era uma dessas camadas, com a fonte deles no merge e as listas de filtro que só eles usavam.

## Modelos

| Modelo | Nome na caixa de ferramentas |
|---|---|
| `identifica_geometrias_invalidas_transportes_carta_orto.model3` | 01-Identifica geometrias inválidas nos elementos do transporte |
| `identifica_multipart_transportes_carta_orto.model3` | 02-Identifica geometrias com mais de uma parte nos elementos do transporte |
| `identifica_feicoes_duplicadas_transportes_carta_orto.model3` | 03-Identifica feições duplicadas entre elementos do transporte |
| `rotinas_validade_geometrica_transportes.model3` | 04-Rotinas validade geométrica de elementos do transporte (chama 01, 02 e 03) |
| `identifica_vertice_nao_compartilhado_nas_interseccoes_transportes_carta_orto.model3` | 05-Identificar vérfice não compartilhado nas intersecções de elementos do transporte |
| `identifica_vertice_nao_compartilhado_nos_segmentos_compartilhados_transportes_carta_orto.model3` | 06-Identificar vérfice não compartilhado nos segmentos compartilhados do transporte |
| `identifica_vertice_proximo_de_aresta_transportes_carta_orto.model3` | 07-Identificar vérfice próximo de aresta no transporte |
| `identifica_geometrias_com_densidade_incorreta_de_vertices_transportes_carta_orto.model3` | 08-Identificar geometrias com densidade incorreta de vértices nos elementos do transporte |
| `identifica_angulos_pequenos_transportes_carta_orto.model3` | 09-Identificar ângulos pequenos entre elementos do transporte |
| `identifica_angulos_pequenos_entre_camadas_transportes_carta_orto.model3` | 10-Identificar ângulos pequenos entre camadas de transportes |
| `identifica_z_transportes_carta_orto.model3` | 11-Identificar Z em elementos do transporte |
| `rotinas_validade_de_vertices_transportes.model3` | 12-Rotinas validade de vértices de elementos do transporte (chama 05 a 11) |
| `identifica_overlaps_linhas_transportes_carta_orto.model3` | 13-Identificar overlaps dentro da mesma camada nos elementos do transporte |
| `identifica_linhas_segmentadas_com_mesmo_conjunto_de_atributos_transportes_carta_orto.model3` | 15-Identificar linhas segmentadas com mesmo conjunto de atributos nos elementos do transporte |
| `identificar_elementos_pequenos_na_rede_transportes.model3` | 17-Identificar elementos pequenos na rede de transporte |
| `identifica_linhas_pequenas_transporte.model3` | Identifica Linhas Pequenas de Transporte |
| `limpeza_suave_linhas_transporte.model3` | Limpeza Suave de Linhas Vias (usa o GRASS) |

Os compostos (04 e 12) chamam os outros por `model:<nome>`: os modelos chamados precisam estar na pasta de modelos do Processing.

## Cópia removida

`identifica_linhas_pequenas.model3` saiu na rodada 2: era igual byte a byte a `identifica_linhas_pequenas_transporte.model3`, que fica (as duas também são iguais entre si na Orto 2.5).

## Consertos da rodada 2 (2026-12-08)

Prova A/B no banco de teste Topo 2.0, mesmas feições para antes (estado da rodada 1) e depois, projeto só com as camadas do corte e a moldura, em EPSG:4674.

- **11-Identificar Z lia a hidrografia.** A lista de entrada era `delimitador_massa_dagua_l`, drenagem, curva de nível, massa d'água, barragem e elemento hidrográfico, embora o nome prometa transporte. Agora é `infra_ferrovia_l,infra_via_deslocamento_l`. Antes: 0 apontamentos. Depois: 1, no Z da via sintética.
- **04-Rotinas validade geométrica quebrava no merge.** O batch run do DSGTools devolve camada de Ponto quando não acha nada e camada de Linha quando acha; com uma feição duplicada e nenhuma multiparte, o merge recebia Ponto e Linha e falhava ("All layers must have same geometry type"). Agora cada entrada do merge de linhas passa antes por `native:geometrybyexpression` com saída Linha. Antes: falha. Depois: 1 apontamento de linha, no par de vias duplicadas.
- **Listas fora do corte.** Nos outros 11 modelos alterados, antes e depois deram os mesmos apontamentos, nos mesmos lugares.
- **17-Identificar elementos pequenos na rede de transporte lia uma camada que não existe.** A entrada do `dsgtools:identifysmallfirstorderdangles` era o id de camada de um projeto antigo (`infra_ferrovia_l_<uuid>`, herdado da Orto 2.5), que não resolve em projeto nenhum, e passou ao nome `infra_ferrovia_l`. Achado na conferência final do conjunto e sem prova dinâmica própria: é a mesma classe de conserto que os passos 25 da hidrografia e 29 da drenagem provaram no banco.

## Rodada 5 (2026-12-08): raio das pontas soltas pequenas

- **Decisão do chefe.** As duas chamadas diretas do `identifysmallfirstorderdangles` no `17-Identificar elementos pequenos na rede de transporte` (ferrovia e via) passaram de `SEARCH_RADIUS` `0.01` para `0.0001` grau (de cerca de 1,1 km para cerca de 11 m), como os modelos em lote. Nenhum workflow embute este modelo.
- **O raio não muda o resultado deste modelo.** Ele não tem linha de filtro, e sem filtro o `identifyDangles` do DSGTools aponta toda ponta que aparece uma vez e só toca a própria linha, qualquer que seja o raio (`identifyDanglesAlgorithm.py`, `getDanglesOnInputLayerFeatures`, DSGTools `dev`). A troca é pela uniformidade da decisão.
- **Prova A/B** no banco de teste Topo 2.0, projeto em EPSG:4674, mesmo dado nos dois braços: antes 3 apontamentos, depois 3, nos mesmos lugares (a via de 3 m presa no nó de duas vias, a via de 3 m isolada com outra via a cerca de 300 m, e a ferrovia de 3 m presa no nó de duas ferrovias).
