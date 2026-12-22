# EDGV Topo 2.0: Modelos QGIS Via de Deslocamento

------------------------------------

Modelos e workflow do DSGTools para a via de deslocamento na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 em 2026-12-08, pelo método do piloto da ferrovia.

## Classes utilizadas

- infra_via_deslocamento_l, infra_ferrovia_l, infra_mobilidade_urbana_l e infra_travessia_hidroviaria_l, citadas pelo nome nos modelos do tema;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição;
- nos passos que usam todas as camadas carregadas, as demais camadas que o SAP carrega no lote.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/via_deslocamento.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/via_deslocamento/` (8);
- variantes de geral, na mesma pasta (4): `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos`, `identifica_erros_atributacao`, `limpeza_suave_linhas` e `unir_linhas_com_mesmo_conjunto_de_atributos`, porque o passo embutido difere do geral comum; o workflow procura primeiro aqui e depois em `gerais/`;
- modelos gerais usados pelo workflow: `edgv_topo/2_0/modelo_qgis/gerais/` (11);
- `regras_espaciais_transportes.rules`: as regras espaciais que o passo 26 embute, exportadas;
- `snap_hierarquico_via_deslocamento.json`: a hierarquia de snap no formato antigo (sem a travessia ponto).

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | 1. Manipulação preliminar de geometrias | `gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 2 | 2. Identifica geometrias inválidas e ângulos pequenos | `via_deslocamento/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | 3. Unir linhas com mesmo conjunto de atributos | `via_deslocamento/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | avisa | não |
| 4 | 4. Identificar linhas entrelaçadas | `via_deslocamento/identifica_rodovias_entrelacadas.model3` | `flags_linhas_entrelacadas` | para | não |
| 5 | 5. Limpeza Suave das Linhas | `via_deslocamento/limpeza_suave_linhas.model3` | `saida_clean_flags` | para | não |
| 6 | 6. Identifica problemas de construção entre geometrias | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 7 | 7. Corrige compartilhamento de vértices entre camadas | `gerais/corrige_compartilhamento_de_vertices.model3` | - | avisa | não |
| 8 | 8. Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `via_deslocamento/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 9 | 9. Snap Hierárquico | `via_deslocamento/snap_hierarquico_via_deslocamento.model3` | - | avisa | não |
| 10 | 10. Identificar geometrias inválidas e ângulos pequenos entre camadas pós snap | `via_deslocamento/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 11 | 11. Limpeza completa das linhas | `gerais/limpeza_completa_linhas.model3` | `saida_clean_flags` | avisa | não |
| 12 | 12. Identifica problemas de construção entre geometrias pós limpeza completa | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 13 | 13. Simplificação de Douglas-Peucker | `gerais/simplificacao_linhas.model3` | `flags_simplificacao` | para | não |
| 14 | 14. Identifica problemas de compartilhamento de vértices | `gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 15 | 15. Identificar geometrias com densidade incorreta de vértices | `gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 16 | 16. Identificar undershoot com moldura e conexão de linhas | `gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 17 | 17. Identificar Z | `gerais/identifica_z.model3` | `flag_z` | para | não |
| 18 | 18. Identificar overlaps dentro da mesma camada | `gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 19 | 19. Identificar pontas soltas e linhas não segmentadas transportes | `via_deslocamento/identificar_linhas_nao_segmentadas_nas_interseccoes_transportes.model3` | `flags_elem_rede_nao_segmentados` | para | não |
| 20 | 20. Identificar pontas soltas pequenas nas linhas | `via_deslocamento/identificar_pontas_soltas_pequenas_transportes.model3` | `flags_pontas_soltas_pequenas` | para | não |
| 21 | 21. Identificar erros na construção das redes de rodoviárias e ferroviárias | `via_deslocamento/identificar_erros_rede_transporte.model3` | `flags_redes_transporte` | para | não |
| 22 | 22. Linha para multilinha | `via_deslocamento/linha_para_multilinha_rodovia.model3` | `multilinha` | avisa | não |
| 23 | 23. Identificar erros de ortografia no atributo nome elemento viario | `via_deslocamento/identifica_erro_ortografia_atributo_nome_elemento_viario.model3` | `saida_verifica_ortografia_nome_elemento_viario` | para | não |
| 24 | 24. Identificar erros de ortografia no atributo nome | `gerais/identifica_erro_ortografia_atributo_nome.model3` | `saida_verifica_ortografia_nome` | para | não |
| 25 | 25. Identificar erros de atributação | `via_deslocamento/identifica_erros_atributacao.model3` | `atributos_incomuns`, `flags_erros_atributos` | para | não |
| 26 | 26. Identificar erros de relacionamentos espaciais | `via_deslocamento/identifica_erros_relacionamentos_espaciais_transportes.model3` | `flags_linha`, `flags_ponto` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4, que é o que roda na produção. O geral `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos` da pasta da 1.4 estava defasado do embutido (passos 2, 8 e 10); os demais modelos da pasta eram iguais ao embutido.
2. **Camadas.** As quatro camadas de transporte e as duas molduras passam 1:1, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0 (`conversao_pg-edgv300topo14_pg-edgv-topo20.json`). `moldura` é a camada do SAP e não muda. `infra_travessia_hidroviaria_p` não tem par: a Topo 2.0 só tem a travessia linha (changelog da Topo 2.0, seção 3). Ela saiu da hierarquia do snap (passo 9), sem trocar pelo nome da linha, e o passo ficou; o Chefe da DGEO aceitou assim em 2026-12-08. O DSGTools já pula a camada que não está no projeto (`hierarchicalSnapLayerOnLayerAndUpdateAlgorithm.buildSnapStructure`).
3. **Lista negra de atributos** (passos 1, 3, 11, 13 e as duas da rede de transporte, passo 21). Saem as quatro colunas de autoria, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem na 2.0, além das duplicatas e da entrada malformada `observacao"` da rede. Entram as dez colunas da extensão que não são chave da feição e, onde a lista já ignorava a edição, os atributos de edição da 2.0, como no piloto da ferrovia.
4. **Regras de atributo** embutidas em `identifica_erros_atributacao` (passo 25): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` no HEAD (blob `eaf3c7a`). Na 1.4 o workflow embutia regras com nome de camada e de campo errados (`elemnat_elemnat_trecho_drenagem_l`, `material_de_construcao_elemento_viario`, `posicao_elemento_viario`), que o conferidor reprova na 2.0. Quando o arquivo mudar, regere o workflow.
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0` e o workflow passa a se chamar "Via Deslocamento EDGV Topo 2.0".

## Consertos da rodada 2 (2026-12-08)

1. **Os passos 6, 12, 19 e 20 passam a parar o workflow quando apontam.** Na 1.4 eles tinham `flagLayerNames` vazio, e o DSGTools só dá o passo como "com flags" quando uma camada da lista tem feição (`workflowItem.py`, `on_finished_func`); sem isso, `workflow.py` (`postProcessWorkflowItem`) seguia para o passo seguinte. Agora o 6 e o 12 declaram `flags_a`, `flags_l` e `flags_p`, as três saídas do `identifica_problemas_construcao_entre_geometrias` (as mesmas que o workflow de intersecção já declara para esse modelo), o 19 declara `flags_elem_rede_nao_segmentados` e o 20 `flags_pontas_soltas_pequenas`.
2. **O passo 2 identifica e não corrige, e o rótulo passa a dizer isso**: "2. Identifica geometrias inválidas e ângulos pequenos". O modelo continua com `TYPE` (corrigir a geometria de entrada) falso, pelo que o resto do workflow espera e pelo que o algoritmo faz. O passo para o workflow quando aponta, para o operador consertar antes de unir linhas (3) e limpar (5); a correção automática de geometria já está nos passos 6 e 12, que rodam o `identifyandfixinvalidgeometries` com `TYPE` verdadeiro, e os passos 8 e 10, com o mesmo modelo do passo 2 e rótulo sem correção, voltam a conferir depois do compartilhamento de vértices e do snap. Ligar a correção no passo 2 piora a detecção, medido no banco de teste: com a camada fora de edição, o algoritmo descarta as flags e não grava conserto nenhum; com a camada em edição, conserta o vértice duplicado e deixa passar a autointerseção sem flag nem conserto (DSGTools 5.4.0, `layerHandler.identifyInvalidGeometries`: com `fixInput`, a flag do `checkGeomIsValid` é zerada e só volta se o `make_valid` mudar a geometria).

## Prova

- Estática: o conferidor aprova o workflow e a pasta do tema (6.177 referências, 0 reprovadas), e cada passo embutido é igual, byte a byte, ao .model3 achado primeiro na pasta do tema e depois em `gerais/` do repositório (sincronia 0). Ele reprova o workflow da 1.4 contra a 2.0 (126 reprovações, 27 distintas) e a variante do tema alterada de propósito.
- Parada (rodada 2), com o código do DSGTools (`load_from_json`, `getTaskRunningFunction`, `on_finished_func` e `postProcessWorkflowItem`): no mesmo banco, os passos 6 e 12 (2 geometrias duplicadas), 19 (2 linhas não segmentadas) e 20 (1 ponta solta pequena) davam "finished" e o workflow seguia; agora dão "finished with flags" e o workflow para. Sem as feições do caso, o 6 e o 20 dão "finished" e o workflow segue.
- Passo 2 (rodada 2): com `TYPE` falso, o passo aponta o vértice duplicado e a autointerseção; com `TYPE` verdadeiro, não aponta nenhum dos dois.
- Dinâmica da rodada 1, num banco Topo 2.0 de teste com 11 vias, 2 ferrovias, 1 mobilidade urbana, 1 travessia e 6 drenagens sintéticas: unir linhas uniu as duas vias de mesmo conjunto de atributos (11 para 10), o que o modelo da 1.4 não faz no mesmo banco; apontaram as linhas entrelaçadas (1), a ponta solta pequena (1), as linhas não segmentadas (2), os erros da rede de transporte (8) e os atributos a preencher (2, exatamente as duas vias com 9999).

## Pendências

- **Snap hierárquico e identificação de unicode inválido** não rodaram fora da interface do QGIS 4 no teste: o snap falha com "A field with the same name (featid) already exists", também com o projeto em EPSG:4674, e o unicode pede o canvas. O modelo da 1.4 falha igual nos dois. Os passos com GRASS (5, 11 e 13) não gravam no runner. A conferência deles fica para o operador, no QGIS com a interface.
- **Relacionamentos espaciais (passo 26)** falhavam no teste da rodada 1 com "Could not load source layer", porque o projeto de teste não tinha CRS. Com o projeto em EPSG:4674, que é o CRS do projeto que o SAP monta, o passo roda e aponta as duas pontas da travessia sem via nas margens, e nenhuma linha. Deixou de ser limite de ambiente.

## Defeitos que ficam, porque o conserto é no plugin

- **`identifyandfixinvalidgeometries` com `TYPE` verdadeiro esconde a geometria que não consegue consertar** (DSGTools 5.4.0, `core/GeometricTools/layerHandler.py`, `identifyInvalidGeometries`, função `evaluate`: com `fixInput` o `flagDict` é zerado, e `fixGeometryFromInput` devolve lista vazia quando o `make_valid` não muda a geometria). Fora de edição, o `changeGeometry` falha calado e nada é gravado. Atinge os passos 6 e 12 deste workflow; a autointerseção continua apontada pelos passos 2, 8 e 10, que só identificam.
- **Com geometria inválida e a configuração padrão do Processing ("parar quando a geometria é inválida"), o passo 2 falha** no algoritmo de ângulos pequenos, em vez de apontar. Visto no teste pelo runner do workflow, com a autointerseção do caso. O passo falho também para o workflow, mas o operador vê erro, não flag.

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 20, `via_deslocamento/identificar_pontas_soltas_pequenas_transportes.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

A prova A/B está no README da ferrovia (`modelo_qgis/ferrovia/README.md`): o ramal curto que termina numa via deixa de sair, e o ramal curto de ponta livre continua apontado.

## Via toda em cima da ferrovia ou da mobilidade urbana (decisão do chefe, 2026-12-22)

- **A via igual à ferrovia passava calada no passo 26**, e a igual à mobilidade urbana também. As regras usam "não sobrepõe" (predicado 12), e pela definição da OGC duas linhas iguais, ou uma contida na outra, não se sobrepõem. Entram duas regras com "não está dentro" (predicado 10), "Via de deslocamento toda em cima de infra_ferrovia_l" e "... de infra_mobilidade_urbana_l", que pegam a via igual e a via mais curta que corre toda em cima. Estão no `.rules`, no `.model3` e no passo embutido, na 1.4 e na 2.0.
- **O motor do DSGTools não muda.** Se "sobrepõe" passasse a incluir "igual", as regras dos topônimos que comparam uma camada com ela mesma apontariam todas as feições, cada uma igual a si própria.
- **Fica de fora** a mobilidade urbana mais curta que corre toda em cima de uma via mais longa, que nenhum passo aponta. A ferrovia nesse caso já sai no passo 21.
- **Prova**: `.dev/prova_transportes.py`, no QGIS 4, no arquivo e no passo embutido. Numa folha real de 3.504 vias e 36 ferrovias, nenhum apontamento antes e nenhum depois.
