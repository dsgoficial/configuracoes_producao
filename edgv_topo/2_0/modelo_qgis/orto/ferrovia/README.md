# EDGV Topo 2.0: Modelos QGIS Ferrovia da Carta Ortoimagem

------------------------------------

Modelos e workflow do DSGTools para ferrovia da carta ortoimagem na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais para Carta Ortoimagem (`lp_cdgv_orto_edgv_30topo20.json`), subfase "Extração de Ferrovia". Portados da EDGV 3.0 Orto 2.5 em 2026-12-08. A carta ortoimagem sai da Topo 2.0, com o corte do produto aplicado na criação do banco de edição.

## Classes utilizadas

- aux_observacao_a;
- aux_observacao_l;
- aux_observacao_p;
- aux_revisao_a;
- aux_revisao_l;
- aux_revisao_p;
- infra_ferrovia_l;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/orto/ferrovia.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/orto/ferrovia/` (10);
- modelos gerais da carta ortoimagem usados pelo workflow: `edgv_topo/2_0/modelo_qgis/orto/gerais/` (11), que não se editam pelo tema: o conserto que mudaria um geral vira variante na pasta do tema.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | 1. Manipulação preliminar de geometrias | `orto/gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 2 | 2. Identifica geometrias inválidas (com correção) e ângulos pequenos | `orto/ferrovia/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | 3. Unir linhas com mesmo conjunto de atributos | `orto/gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | 4. Identificar linhas entrelaçadas de Via Deslocamento | `orto/ferrovia/identifica_ferrovia_entrelacada.model3` | `flags_linhas_entrelacadas` | para | não |
| 5 | 5. Limpeza Suave das Linhas | `orto/gerais/limpeza_suave_linhas.model3` | `saida_clean_flags` | para | sim |
| 6 | 6. Identifica problemas de construção entre geometrias | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 7 | 7. Corrige compartilhamento de vértices entre camadas | `orto/ferrovia/corrige_compartilhamento_de_vertices_via_deslocamento.model3` | - | avisa | não |
| 8 | 8. Manipulação preliminar de geometrias pós compartilhamento | `orto/gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 9 | 9. Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `orto/ferrovia/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 10 | 10. Snap Hierárquico | `orto/ferrovia/snap_hierarquico_ferrovia_carta_orto.model3` | - | avisa | não |
| 11 | 11. 8. Manipulação preliminar de geometrias pós snap | `orto/gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 12 | 11. Identificar geometrias inválidas e ângulos pequenos entre camadas pós snap | `orto/ferrovia/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 13 | 12. Limpeza completa das linhas | `orto/gerais/limpeza_completa_linhas.model3` | `saida_clean_flags` | para | não |
| 14 | 13. Identifica problemas de construção entre geometrias pós limpeza completa | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 15 | 14. Simplificação de Douglas-Peucker | `orto/gerais/simplificacao_linhas.model3` | `flags_simplificacao` | avisa | não |
| 16 | 15. Identifica problemas de compartilhamento de vértices | `orto/gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 17 | 16.  Identificar geometrias com densidade incorreta de vértices | `orto/gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 18 | 17. Identificar undershoot com moldura e conexão de linhas | `orto/ferrovia/identifica_undershoot_moldura_conexao_linhas_ferrovia.model3` | `flags_undershoot_l` | para | não |
| 19 | 18. Identificar Z | `orto/gerais/identifica_z.model3` | `flag_z` | para | não |
| 20 | 19. Identificar overlaps dentro da mesma camada | `orto/gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 21 | 20. Identificar linhas segmentadas com mesmo conjunto de atributos | `orto/gerais/identificar_linhas_nao_unidas_com_mesmo_atributo.model3` | `flag_linhas_nao_mergeadas` | para | não |
| 22 | 21. Identificar pontas soltas e linhas não segmentadas transportes | `orto/ferrovia/identificar_linhas_nao_segmentadas_nas_interseccoes_transportes.model3` | `flags_elem_rede_nao_segmentados` | para | não |
| 23 | 22. Identificar pontas soltas pequenas nas linhas | `orto/ferrovia/identificar_pontas_soltas_pequenas_ferrovia.model3` | - | para | não |
| 24 | 23. Identificar erros na construção das redes de rodoviárias | `orto/ferrovia/identificar_erros_rede_transporte.model3` | `flags_redes_transporte` | para | não |
| 25 | 24. Linha para multilinha | `orto/ferrovia/linha_para_multi_ferrovia.model3` | - | avisa | sim |
| 26 | 26. Identificar erros de atributação | `orto/ferrovia/identifica_erros_atributacao.model3` | `atributos_incomuns`, `flags_erros_atributos` | avisa | não |

## Decisões do porte da Orto 2.5

1. **Fonte de cada passo.** O XML embutido no workflow da Orto 2.5 (`edgv_orto/2_5/workflow/ferrovia_cdgv_orto.workflow`), que é o que roda na produção. Em 8 passos o .model3 da pasta da Orto 2.5 diferia do embutido, e 4 passos não tinham .model3 na pasta.
2. **Camadas.** Não há mapa oficial Orto 2.5 para Topo 2.0 em modelagens. A tradução encadeia dois mapas oficiais: `conversao_modelagens/arquivos_mapeamento/conversao_pg-edgv-300topo14_pg-edgv-300orto25.json`, lido ao contrário, e `edgv_300_topo/2_0/conversao/conversao_pg-edgv300topo14_pg-edgv-topo20.json`; depois confere o corte do produto em `edgv_300_topo/2_0/conversao/conversao_pg-edgv-topo20_pg-edgv-topo20-carta-orto.json`. Toda camada da Orto 2.5 que o workflow cita passa com o mesmo nome. Nenhuma camada fora do corte depois da rodada 2: o passo 17 citava `infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l`, que saíram.
3. **Lista negra de atributos.** Saem `operador_criacao`, `data_criacao`, `operador_atualizacao` e `data_atualizacao`, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem na Topo 2.0, além das duplicatas. Entram as colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`) e, onde a lista já ignorava a edição (`texto_edicao`), os atributos de edição da 2.0 (`ancora_horizontal`, `ancora_vertical`, `config_comprimento_simb`, `exibir_lado_simbologia`, `exibir_linha_rotulo`, `exibir_ponta_simbologia`, `exibir_rotulo_aproximado`, `largura_simbologia`, `ordem_simbologia`, `posicao_rotulo`, `rank_zoom`, `simb_ponto` e `suprimir_simbologia`).
4. **Regras de atributo** embutidas em TEXT e RULEDATA: o texto de `edgv_topo/2_0/regra_atributacao/orto/ferrovia.json` no commit do porte (21 regras). Quando o arquivo mudar, regere o workflow. Na Orto 2.5 o workflow embutia 179 regras que não são as do tema: 172 delas estão no `regras_300_topo.json` da Topo 1.3 (legado).
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0_Orto`, para os modelos da carta ortoimagem não se misturarem aos da carta topográfica na caixa de ferramentas. O workflow passa a se chamar "{DISPLAY}".
6. **Gerais e variantes.** O modelo que mora em `gerais/` na Orto 2.5 vai para `orto/gerais/` na variante portada comum a dois ou mais temas; a variante que só este tema usa fica na pasta do tema. A sincronia procura primeiro a pasta do tema e depois `orto/gerais/`: um nome que o tema usa como geral não existe na pasta do tema, e a variante desse nome leva o sufixo do tema.

## Rodada 2 (2026-12-08): consertos e alinhamento ao motor de topologia

- **Passo 10, snap hierárquico da ferrovia.** A camada de referência passa de `infra_via_deslocamento_l` a `infra_ferrovia_l` (arquivo novo `snap_hierarquico_ferrovia_carta_orto.model3`, como o snap da carta topográfica em `modelo_qgis/ferrovia/`). Prova: a ponta de uma ferrovia a 5e-7 grau da outra; antes, o passo roda sem camada e nada muda; depois, o passo chega à ferrovia e para no defeito `featid` do snap hierárquico fora da interface (ver Limites), então o snap em si fica para a conferência na interface.
- **Passo 23, pontas soltas pequenas da ferrovia.** O passo lia TODA camada de linha do projeto (não só a via, como a rodada 1 registrou), com a via como linha de filtro; passou a ler só `infra_ferrovia_l` (arquivo novo `identificar_pontas_soltas_pequenas_ferrovia.model3`), e a via segue como filtro, porque ferrovia que termina na via não é ponta solta. Prova com uma ponta solta pequena na ferrovia e outra na via, as duas no projeto: antes, 2 flags; depois, 1.
- **Id de camada de projeto no lugar do nome** (passo 24, `identificar_erros_rede_transporte`: entrada das linhas não unidas da via). O valor era o id que a camada tinha no projeto de quem montou o modelo (`nome_<uuid>`), que não existe em outro projeto; virou o nome da camada.
- **Densidade de vértices: o geral foi limpo (decisão do chefe, 2026-12-08).** O geral `orto/gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` citava `infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l`, fora do corte; as duas saíram da lista, que ficou `infra_ferrovia_l,infra_via_deslocamento_l`, e o passo deste tema usa o geral. A variante que o tema tinha na própria pasta, igual ao geral limpo folha a folha, foi apagada (o mesmo em área sem dados, ferrovia, hidrografia e via de deslocamento).

## Pendências

- **O snap da ferrovia só se confere na interface.** O runner fora da interface para no defeito `featid` (ver Limites).

## Limites do teste fora da interface (não são defeito do porte)

- **GRASS.** Limpeza suave, limpeza completa e simplificação usam o GRASS, que o runner fora da interface não tem configurado; não rodaram no teste, como não roda nenhum modelo que chama o GRASS nesse ambiente.
- **Unicode inválido.** A manipulação preliminar de geometrias pede o canvas do QGIS no passo de unicode e falha fora da interface, como na Topo 1.4; antes de falhar, o runner grava o que os passos anteriores do modelo já editaram (remoção de feição duplicada). A variante de hidrografia não tem o passo de unicode e rodou.
- **Snap hierárquico.** Falha fora da interface com "A field with the same name (featid) already exists", defeito que já existia na 1.4 (no teste da rodada 1 falhou em via de deslocamento e em hidrografia; na ferrovia rodava porque a referência era a via, ausente do projeto, e com a ferrovia como referência falha igual).
- **CRS do projeto.** Na rodada 2 os seis workflows e os modelos do SAP rodaram de novo com o projeto em EPSG:4674, o CRS do projeto que o SAP monta. Nenhuma falha mudou de classe: as de GRASS, unicode, snap hierárquico, direcionamento da drenagem e geometria inválida do dado de teste seguem iguais, e nenhum passo falhou por camada que não carrega ou por reprojeção.
- A conferência desses passos fica para o operador, no QGIS com a interface.

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 23, `orto/ferrovia/identificar_pontas_soltas_pequenas_ferrovia.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

A prova A/B está no README da ferrovia (`modelo_qgis/ferrovia/README.md`): o ramal curto que termina numa via deixa de sair, e o ramal curto de ponta livre continua apontado.

## Ramal que acaba numa via, na subfase de ferrovia (decisão do chefe, 2026-12-08)

Na subfase "Extração de Ferrovia", o ramal de ferrovia que vai acabar numa via sai apontado como ponta solta, e isso é esperado. A ferrovia se extrai antes das vias: na linha de produção (`edgv_topo/2_0/linha_producao/lp_cdgv_orto_edgv_30topo20.json`) a "Extração de Ferrovia" é pré-requisito da "Extração de Vias de Deslocamento", e a subfase da ferrovia não carrega `infra_via_deslocamento_l`, a camada de filtro do passo 23. Na subfase da ferrovia a via ainda não existe, e nada fecha o ramal. Ele se fecha na conferência das vias, a subfase que carrega `infra_ferrovia_l` e `infra_via_deslocamento_l` juntas: o workflow `orto/via_deslocamento.workflow` roda as pontas soltas sobre as duas (`orto/via_deslocamento/identificar_linhas_nao_segmentadas_nas_interseccoes_transportes.model3`). A linha de produção da carta ortoimagem não tem subfase de interseção. Decisão do chefe de 2026-12-08: a linha de produção fica como está.
