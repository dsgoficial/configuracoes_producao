# EDGV 3.0 Orto: Models QGIS Transportes

Modelos construídos para a produção EDGV 3.0 Orto 2.5, de acordo com os parâmetros definidos pelo GT Carta Ortoimagem.
Os modelos aqui descritos tem por objetivo atender as subfases de Ferrovia e Via deslocamento do SAP.

## Classes utilizadas

- moldura;
- infra_ferrovia_l;

Organização dos dados:

## 1. Manipulação preliminar de geometrias

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/manipulacao_preliminar_geometria.model3
- camadas: todas as camadas carregadas;
- processos utilizados: Remover geometrias nulas / Desagregar geometrias / Remover vértices duplicados / Remover feições duplicadas / identify features with invalid unicode;
- black list de atributos: ["id","texto_edicao","label_x","label_y","justificativa_txt","tamanho_txt","visivel","carta_simbolizacao","simbolizar_carta_mini","simb_rot","rotular_carta_mini","espacamento","tamanho_txt","estilo_fonte","cor","cor_buffer","tamanho_buffer","observacao","length_otf","geometry_error","observacao","operador_criacao","data_criacao","operador_atualizacao","data_atualizacao"]
- nome camadas flags: flags_unicode_invalido_ponto,flags_unicode_invalido_linha,flags_unicode_invalido_poligono
- admite falsos positivos? Não.
- Texto para tooltip: O operador deve corrigir manualmente os apontamentos desse processo.

## 2. Identifica geometrias inválidas (com correção) e ângulos pequenos

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3
- processos utilizados: Identificar Geometrias inválidas (com correção automática) / Identificar ângulos pequenos (10 graus);
- camadas: todas as camadas carregadas;
- nome camada flags: flags_geometrias_invalidas
- admite falsos positivos? Não.
- para após a execução? Somente se tiver flags.
- Texto para tooltip: O operador deve corrigir manualmente os apontamentos desse processo.

## 3. Unir linhas com mesmo conjunto de atributos

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3
- processos utilizados: Unir linhas com mesmo conjunto de atributos
- camada: todas as camadas do tipo linha carregadas;
- nome camada flags: não aponta flags;
- admite falsos positivos? Não é o caso;
- para após a execução? Não.
- black list de atributos: ["id","texto_edicao","label_x","label_y","justificativa_txt","tamanho_txt","visivel","carta_simbolizacao","simbolizar_carta_mini","simb_rot","rotular_carta_mini","espacamento","tamanho_txt","estilo_fonte","cor","cor_buffer","tamanho_buffer","observacao","length_otf","geometry_error","observacao","operador_criacao","data_criacao","operador_atualizacao","data_atualizacao"]
- Texto para tooltip: O algoritmo une linhas com mesmo conjunto de atributos.

## 4. Identificar linhas de Ferrovia entrelaçadas

- arquivo: /configuracoes_producao/edgv_orto/2_5/ferrovia/identifica_ferrovia_entrelacada.model3
- processos utilizados: Identify Intertwined Lines;
- camada: infra_ferrovia_l;
- nome camada flags: flags_linhas_entrelacadas;
- admite falsos positivos? Não;
- para após a execução? Somente se tiver flags;
- Texto para tooltip: O operador deve corrigir manualmente linhas que se entrelaçam. Normalmente, tais problemas são de digitalização.
  
## 5. Limpeza Suave das Linhas

- arquivo: /configuracoes_producao/edgv_topo/1_3/modelo_qgis/gerais/limpeza_suave_linhas.model3
- processos utilizados: Clean geometries (1e-6) / Remove small lines (1e-5) / Remove Duplicated Features;
- camada: todas as linhas;
- nome camada flags: não há;s
- admite falsos positivos? Não é o caso;
- nome da camada de saída: saida_clean_flags
- para após a execução? Sim
 
## 6. Identifica problemas de construção entre geometrias

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_problemas_construcao_entre_geometrias.model3
- processos utilizados: Identificar Geometrias duplicadas / Identificar overlaps / Identificar Geometrias inválidas (com correção automática)
- obs: fluxo genérico para atender diversas etapas de produção (atende os casos de ponto, linha e polígono)
- camada: todas as camadas;
- nome camada flags: flags_p, flags_l, flags_a

## 7. Corrige compartilhamento de vértices entre camadas

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/corrige_compartilhamento_de_vertices.model3
- processos utilizados: Ajustar conectividade das linhas (1m de raio) / Adicionar vértices não compartilhados nas intersecções / Adicionar vértices não compartilhados em segmentos compartilhados / Unir linhas / Desagregar geometrias
- obs: fluxo genérico para atender diversas etapas de produção (atende os casos de ponto, linha e polígono)
- camada: todas as camadas;
- nome camada flags: não é o caso

## 8. Manipulação preliminar de geometrias pós correção de vértices

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/manipulacao_preliminar_geometria.model3
- camadas: todas as camadas carregadas;
- processos utilizados: Remover geometrias nulas / Desagregar geometrias / Remover vértices duplicados / Remover feições duplicadas / identify features with invalid unicode;
- black list de atributos: ["id","texto_edicao","label_x","label_y","justificativa_txt","tamanho_txt","visivel","carta_simbolizacao","simbolizar_carta_mini","simb_rot","rotular_carta_mini","espacamento","tamanho_txt","estilo_fonte","cor","cor_buffer","tamanho_buffer","observacao","length_otf","geometry_error","observacao","operador_criacao","data_criacao","operador_atualizacao","data_atualizacao"]
- nome camadas flags: flags_unicode_invalido_ponto,flags_unicode_invalido_linha,flags_unicode_invalido_poligono
- admite falsos positivos? Não.
- Texto para tooltip: O operador deve corrigir manualmente os apontamentos desse processo.


## 9. Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3
- processos utilizados: Identificar Geometrias inválidas (com correção automática) / Identificar ângulos pequenos (10 graus) / Identificar ângulos pequenos entre camadas;
- camadas: todas as camadas carregadas;
- nome camada flags: flags_geometrias_invalidas
- admite falsos positivos? Não.
- para após a execução? Somente se tiver flags.
- Texto para tooltip: O operador deve corrigir manualmente os apontamentos desse processo.

## 10. Snap Hierárquico

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/ferrovia/snap_hierarquico_ferrovia.model3
- processos utilizados: Snap Hierárquico
- configuração do snap hierárquico: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/snap_hierarquico_via_deslocamento.json

## 11. Identificar geometrias inválidas e ângulos pequenos entre camadas pós snap

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3
- processos utilizados: Identificar Geometrias inválidas (com correção automática) / Identificar ângulos pequenos (10 graus) / Identificar ângulos pequenos entre camadas;
- camadas: todas as camadas carregadas;
- nome camada flags: flags_geometrias_invalidas
- admite falsos positivos? Não.
- para após a execução? Somente se tiver flags.
- Texto para tooltip: O operador deve corrigir manualmente os apontamentos desse processo.

## 12. Limpeza completa das linhas

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/limpeza_completa_linhas.model3
- processos utilizados: Limpeza topológica (1e-5) / Remover elementos pequenos (1m) / Ajustar conectividade das linhas (1m de raio) / Remover feições duplicadas;
- camada: todas as linhas;
- nome camada flags: não há;
- admite falsos positivos? Não é o caso;
- nome da camada de saída: saida_clean
- para após a execução? Sim
- Texto para tooltip: 
- black list de atributos: ["id","texto_edicao","label_x","label_y","justificativa_txt","tamanho_txt","visivel","carta_simbolizacao","simbolizar_carta_mini","simb_rot","rotular_carta_mini","espacamento","tamanho_txt","estilo_fonte","cor","cor_buffer","tamanho_buffer","observacao","length_otf","geometry_error","observacao","operador_criacao","data_criacao","operador_atualizacao","data_atualizacao"]
- para após a execução? Sim


## 13. Identifica problemas de construção entre geometrias pós limpeza completa

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_problemas_construcao_entre_geometrias.model3
- processos utilizados: Identificar Geometrias duplicadas / Identificar overlaps / Identificar Geometrias inválidas (com correção automática)
- obs: fluxo genérico para atender diversas etapas de produção (atende os casos de ponto, linha e polígono)
- camada: todas as camadas;
- nome camada flags: flags_p, flags_l, flags_a

## 14. Simplificação de Douglas-Peucker

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/simplificacao_linhas.model3
- processos utilizados: Topological Douglas/Unir linhas;
- camada: todas as linhas;
- nome camada flags: não há;
- admite falsos positivos? Não é o caso;
- nome da camada de saída: flags_suavizacao
- para após a execução? Sim
- Texto para tooltip: 
- black list de atributos: ["id","texto_edicao","label_x","label_y","justificativa_txt","tamanho_txt","visivel","carta_simbolizacao","simbolizar_carta_mini","simb_rot","rotular_carta_mini","espacamento","tamanho_txt","estilo_fonte","cor","cor_buffer","tamanho_buffer","observacao","length_otf","geometry_error","observacao","operador_criacao","data_criacao","operador_atualizacao","data_atualizacao"]

## 15. Identifica problemas de compartilhamento de vértices

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_problemas_compartilhamento_vertices.model3
- processos utilizados: Identificar Geometrias inválidas (com correção automática) / Identificar vértices próximos de arestas / Identificar vérfice não compartilhado nas intersecções / Identificar vértice não compartilhado em segmentos compartilhados;
- nome camada flags: flag_geometrias_invalidas,flag_vertices_proximo_arestas,flag_vertices_nao_compartilhados_interseccoes,flag_vertice_nao_compartilhado_em_seg_compartilhado, flag_linha_nao_seccionada_na_interseccao
- Texto para tooltip: Todas as feições devem compartilhar vértices, logo, onde for apontado erro, deve-se adicionar o vértice nas linhas que possuem intersecção ponto ou linha.
- admite falsos positivos? Não é o caso;

## 16: Identificar geometrias com densidade incorreta de vértices

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3
- camadas: todas as camadas carregadas;
- tol: 0.00001 grau
- nome camada flags: flag_densidade_incorreta_vertices

## 17. Identificar undershoot com moldura e conexão de linhas

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_undershoot_moldura_conexao_linhas.model3
- camadas linha: infra_ferrovia_l
- camadas poligono: nenhuma
- camada de moldura: aux_moldura_area_continua_a | aux_moldura_a | moldura
- nome camada flags: flags_undershoot_l
- pode admitir falso positivo? sim

## 18. Identificar Z

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_z.model3
- camadas: todas carregadas
- nome camada flags: flag_z

## 19. Identificar overlaps dentro da mesma camada

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_overlaps_linhas.model3
- camadas: todas
- nome camada flags: flags_overlaps_l

## 20. Identificar linhas segmentadas com mesmo conjunto de atributos

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/ferrovia/identifica_linhas_segmentadas_com_mesmo_conjunto_de_atributos_transportes.model3
- camadas: infra_ferrovia_l,infra_mobilidade_urbana_l,infra_travessia_hidroviaria_l,infra_via_deslocamento_l
- camada de moldura: aux_moldura_area_continua_a | aux_moldura_a | moldura
- black list de atributos: ["id","texto_edicao","label_x","label_y","justificativa_txt","tamanho_txt","visivel","carta_simbolizacao","simbolizar_carta_mini","simb_rot","rotular_carta_mini","espacamento","tamanho_txt","estilo_fonte","cor","cor_buffer","tamanho_buffer","observacao","length_otf", "geometry_error", "observacao", "operador_criacao", "data_criacao", "operador_atualizacao", "data_atualizacao"]
- nome camada flags: flags_linhas_nao_unidas

## 21. Identificar pontas soltas e linhas não segmentadas transportes

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/ferrovia/identificar_linhas_nao_segmentadas_nas_interseccoes_transportes.model3
- camadas: infra_ferrovia_l
- nome camada flags: flags_elem_rede_nao_segmentados

## 22. Identificar pontas soltas pequenas nas linhas
- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/transportes/identificar_pontas_soltas_pequenas_via.model3 (o mesmo modelo do workflow de via de deslocamento; item 23 da lista do workflow)
- camadas: as camadas de linha do projeto, menos rascunho, revisão, validação, aux, moldura e flags; filtro: infra_via_deslocamento_l
- tamanho: 5 m (0.00005 grau)
- raio de busca: 11 m (0.0001 grau)
- nome camada flags: flags_pontas_soltas_pequenas
- correção (2026-12-08): esta seção apontava o `identificar_elementos_pequenos_na_rede.model3`, que o workflow da ferrovia não embute.

## 23. Identificar erros na construção das redes de ferroviárias

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/ferrovia/identificar_erros_rede_transporte.model3
- camadas: infra_ferrovia_l
- camadas filtro linha: infra_ferrovia_l
- black list de atributos: ["id","texto_edicao","label_x","label_y","justificativa_txt","tamanho_txt","visivel","carta_simbolizacao","simbolizar_carta_mini","simb_rot","rotular_carta_mini","espacamento","tamanho_txt","estilo_fonte","cor","cor_buffer","tamanho_buffer","observacao","length_otf", "geometry_error", "observacao", "operador_criacao", "data_criacao", "operador_atualizacao", "data_atualizacao"]
- nome camada flags: flags_redes_transporte

## 24. Linha para multilinha

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/ferrovia/linha_para_multilinha_rodovia.model3;
- camadas: infra_ferrovia_l
- nome saida: multilinha
- para após a execução? Sim

## 25. Identificar erros de atributação

- arquivo: /configuracoes_producao/edgv_orto/2_5/modelo_qgis/gerais/identifica_erros_atributacao.model3
- camadas: todas;
- para após a execução? Sim
- nome camada de flags: flags_erros_atributos
- nome camada de saída: atributos_incomuns








## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` nos modelos de pontas soltas pequenas e de elementos pequenos na rede passou de `0.01` para `0.0001` grau no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), como a Topo 2.0 fez nos commits 75ab12b e f7233a4. Com o raio de 1,1 km, uma ponta presa na rede saía como solta só por haver uma linha de filtro a até 1,1 km dela.

Aqui muda o passo 22, que embute `transportes/identificar_pontas_soltas_pequenas_via.model3`, e o passo do workflow segue igual byte a byte ao arquivo. A prova A/B está no README de transportes (`modelo_qgis/transportes/README.md`).

## Camada de flag do passo de pontas soltas pequenas (2026-12-08)

O passo 22 (item 23 da lista do workflow) não declarava camada de flag (`flagLayerNames` vazio), e passou a declarar `flags_pontas_soltas_pequenas`, a saída do modelo, como o mesmo passo do workflow de via de deslocamento. Vazio não era intencional: o DSGTools só dá o status "finished with flags" quando uma camada de saída com nome em `flagLayerNames` tem feição (`workflowItem.py`, `getOnFinishedFunction`, linhas 459 a 467, DSGTools `dev` fd544bb3), e o workflow só pausa nesse status (`workflow.py`, `postProcessWorkflowItem`, linhas 247 a 254). O `onFlagsRaised` não entra nessa decisão. Com a lista vazia, o passo terminava como "finished" mesmo com apontamento, o workflow seguia, e a camada de flag nem era carregada.

Prova no banco de teste Orto 2.5 descartável, projeto em EPSG:4674 com as camadas de linha da subfase "Extração de Ferrovia" (só `infra_ferrovia_l`) e `aux_moldura_a`, rodando o item como o DSGTools roda (`DSGToolsWorkflowItem`): com 1 apontamento, o passo de antes terminou "finished" e o workflow não pausou; o de depois terminou "finished with flags" e o workflow pausou.

## Ramal que acaba numa via, na subfase de ferrovia (decisão do chefe, 2026-12-08)

Na subfase "Extração de Ferrovia", o ramal de ferrovia que vai acabar numa via sai apontado como ponta solta (o ramal da prova acima é esse caso), e isso é esperado. A ferrovia se extrai antes das vias: na linha de produção (`linha_producao/lp_cdgv_edgv_30orto25.json`) a "Extração de Ferrovia" é pré-requisito da "Extração de Vias de Deslocamento", e só esta carrega `infra_via_deslocamento_l`, a camada de filtro do passo 22. Na subfase da ferrovia a via ainda não existe, e nada fecha o ramal. Ele se fecha na conferência das vias, a subfase que carrega `infra_ferrovia_l` e `infra_via_deslocamento_l` juntas: o workflow `via_deslocamento_cdgv_orto.workflow` roda as pontas soltas sobre as duas (`transportes/identificar_linhas_nao_segmentadas_nas_interseccoes_transportes.model3`). A linha de produção da Orto 2.5 não tem subfase de interseção. Decisão do chefe de 2026-12-08: a linha de produção fica como está.
