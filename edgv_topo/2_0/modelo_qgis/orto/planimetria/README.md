# EDGV Topo 2.0: Modelos QGIS Planimetria da Carta Ortoimagem

------------------------------------

Modelos e workflow do DSGTools para planimetria da carta ortoimagem na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais para Carta Ortoimagem (`lp_cdgv_orto_edgv_30topo20.json`), subfase "Extração de Planimetria". Portados da EDGV 3.0 Orto 2.5 em 2026-12-08. A carta ortoimagem sai da Topo 2.0, com o corte do produto aplicado na criação do banco de edição.

## Classes utilizadas

- aux_observacao_a;
- aux_observacao_l;
- aux_observacao_p;
- aux_revisao_a;
- aux_revisao_l;
- aux_revisao_p;
- constr_extracao_mineral_a;
- constr_extracao_mineral_p;
- infra_elemento_energia_a;
- infra_elemento_energia_l;
- infra_elemento_energia_p;
- infra_elemento_infraestrutura_a;
- infra_elemento_infraestrutura_l;
- infra_elemento_infraestrutura_p;
- infra_pista_pouso_a;
- infra_pista_pouso_l;
- infra_pista_pouso_p;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/orto/planimetria.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/orto/planimetria/` (6);
- modelos gerais da carta ortoimagem usados pelo workflow: `edgv_topo/2_0/modelo_qgis/orto/gerais/` (13), que não se editam pelo tema: o conserto que mudaria um geral vira variante na pasta do tema.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação Preliminar de Geometrias | `orto/planimetria/manipulacao_preliminar_geometria_planimetria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | sim |
| 2 | Identifica e corrige geometrias invalidas | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Identifica problemas de construção de geometrias | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 4 | Unir linhas com mesmo conjunto de atributos | `orto/gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | sim |
| 5 | Identificar linhas entrelaçadas de planimetria | `orto/planimetria/identifica_linhas_entrelacadas_de_planimetria.model3` | `flags_linhas_entrelacadas` | para | não |
| 6 | Limpeza Suave das linhas | `orto/gerais/limpeza_suave_linhas.model3` | `saida_clean_flags` | para | sim |
| 7 | Identifica problema de construção de geometrias | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 8 | Corrige o compartilhamento de vértice | `orto/gerais/corrige_compartilhamento_de_vertices.model3` | - | para | sim |
| 9 | Manipulação preliminar de geometrias | `orto/gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 10 | identifica e corrige geometrias invalidas pós compartilhamento de vertices | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 11 | limpeza completa das linhas | `orto/gerais/limpeza_completa_linhas.model3` | `saida_clean_flags` | para | sim |
| 12 | manipulação preliminar pos limpeza completa | `orto/gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 13 | identifica e corrige geometrias invalidas pós limpeza completa | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 14 | unir linhas com mesmo conjunto de atributos | `orto/gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 15 | Simplificacao Douglas Peucker | `orto/gerais/simplificacao_linhas.model3` | `flags_simplificacao` | para | sim |
| 16 | manipulacao pos simplificacao | `orto/gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 17 | identifica e corrige geometrias invalidas pós simplificacao | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 18 | Identifica problemas de compartilhamento de vertices | `orto/gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 19 | Identifica geometrias com a densidade incorreta de vértices | `orto/planimetria/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 20 | Identifica ângulos de construção incorretos em Pista de pouso | `orto/planimetria/Angulos_de_construcao_incorretos.model3` | `angulo_construcao_incorreto` | para | não |
| 21 | Identificar Pontas soltas com molduras e conexão de linhas | `orto/gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 22 | Identificar Z | `orto/gerais/identifica_z.model3` | `flag_z` | para | não |
| 23 | Identificar Overlaps planimetria | `orto/planimetria/identifica_overlaps_planimetria_carta_orto.model3` | `flags_overlaps_l`, `flags_overlaps_a` | para | não |
| 24 | Verificacao de linhas segmentadas com mesmo atributo | `orto/gerais/identificar_linhas_nao_unidas_com_mesmo_atributo.model3` | `flag_linhas_nao_mergeadas` | para | não |
| 25 | Identifica erros de ortografia no atributo nome | `orto/gerais/identifica_erro_ortografia_atributo_nome.model3` | `saida_verifica_ortografia_nome` | para | não |
| 26 | Identifica erros de atributação planimetria | `orto/planimetria/identifica_erros_atributacao.model3` | `atributos_incomuns`, `flags_erros_atributos` | para | não |

## Decisões do porte da Orto 2.5

1. **Fonte de cada passo.** O XML embutido no workflow da Orto 2.5 (`edgv_orto/2_5/workflow/Planimetria_carta_orto.workflow`), que é o que roda na produção. Em 12 passos o .model3 da pasta da Orto 2.5 diferia do embutido, e 1 passos não tinham .model3 na pasta.
2. **Camadas.** Não há mapa oficial Orto 2.5 para Topo 2.0 em modelagens. A tradução encadeia dois mapas oficiais: `conversao_modelagens/arquivos_mapeamento/conversao_pg-edgv-300topo14_pg-edgv-300orto25.json`, lido ao contrário, e `edgv_300_topo/2_0/conversao/conversao_pg-edgv300topo14_pg-edgv-topo20.json`; depois confere o corte do produto em `edgv_300_topo/2_0/conversao/conversao_pg-edgv-topo20_pg-edgv-topo20-carta-orto.json`. Toda camada da Orto 2.5 que o workflow cita passa com o mesmo nome. Nenhuma camada fora do corte depois da rodada 2: o passo 23 citava `infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l`, que saíram, e o passo 20 lia `constr_edificacao_a`, trocada pela pista de pouso (ver Rodada 2).
3. **Lista negra de atributos.** Saem `operador_criacao`, `data_criacao`, `operador_atualizacao` e `data_atualizacao`, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem na Topo 2.0, além das duplicatas. Entram as colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`) e, onde a lista já ignorava a edição (`texto_edicao`), os atributos de edição da 2.0 (`ancora_horizontal`, `ancora_vertical`, `config_comprimento_simb`, `exibir_lado_simbologia`, `exibir_linha_rotulo`, `exibir_ponta_simbologia`, `exibir_rotulo_aproximado`, `largura_simbologia`, `ordem_simbologia`, `posicao_rotulo`, `rank_zoom`, `simb_ponto` e `suprimir_simbologia`).
4. **Regras de atributo** embutidas em TEXT e RULEDATA: o texto de `edgv_topo/2_0/regra_atributacao/orto/planimetria.json` no commit do porte (11 regras). Quando o arquivo mudar, regere o workflow. Na Orto 2.5 o workflow embutia as 13 regras do `planimetria.json` da Orto 2.5.
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0_Orto`, para os modelos da carta ortoimagem não se misturarem aos da carta topográfica na caixa de ferramentas. O workflow passa a se chamar "{DISPLAY}".
6. **Gerais e variantes.** O modelo que mora em `gerais/` na Orto 2.5 vai para `orto/gerais/` na variante portada comum a dois ou mais temas; a variante que só este tema usa fica na pasta do tema. A sincronia procura primeiro a pasta do tema e depois `orto/gerais/`: um nome que o tema usa como geral não existe na pasta do tema, e a variante desse nome leva o sufixo do tema.
7. **Caminho de arquivo de regras da máquina de origem** (passo 26, `identifica_erros_atributacao`). Na Orto 2.5 o parâmetro RULEFILE apontava para um `planimetria.json` no perfil do QGIS de quem montou o modelo. O DSGTools lê esse arquivo ANTES das regras embutidas, então em qualquer outra máquina o passo falha com "No such file or directory", e onde o arquivo existe as regras lidas seriam as da Orto 2.5. O porte esvaziou o RULEFILE, e o passo usa as regras embutidas de `regra_atributacao/orto/planimetria.json`.

## Rodada 2 (2026-12-08): consertos e alinhamento ao motor de topologia

- **Passo 20, ângulos de construção incorretos na pista de pouso.** O passo lia `constr_edificacao_a`, que fica fora do corte e não existia na Orto 2.5; passou a ler `infra_pista_pouso_a`, como já fazia o .model3 da pasta `planimetria/` da Orto 2.5. Prova: um retângulo e um paralelogramo de 60 graus em `infra_pista_pouso_a`; antes, 0 flag; depois, 4 (os cantos do paralelogramo). A linha e o ponto da pista ficam de fora: o algoritmo (`dsgtools:identifywrongbuildinganglesalgorithm`) só aceita polígono, e ponto não tem ângulo.
- **Passo 1: variante com sufixo do tema.** A manipulação preliminar do passo 1 é própria da planimetria, e os passos 9, 12 e 16 usam a geral de mesmo nome. Como a sincronia acha primeiro a pasta do tema, a variante virou `manipulacao_preliminar_geometria_planimetria.model3`.

## Pendências

- Nenhuma própria do tema.

## Limites do teste fora da interface (não são defeito do porte)

- **GRASS.** Limpeza suave, limpeza completa e simplificação usam o GRASS, que o runner fora da interface não tem configurado; não rodaram no teste, como não roda nenhum modelo que chama o GRASS nesse ambiente.
- **Unicode inválido.** A manipulação preliminar de geometrias pede o canvas do QGIS no passo de unicode e falha fora da interface, como na Topo 1.4; antes de falhar, o runner grava o que os passos anteriores do modelo já editaram (remoção de feição duplicada). A variante de hidrografia não tem o passo de unicode e rodou.
- **Snap hierárquico.** Falha fora da interface com "A field with the same name (featid) already exists", defeito que já existia na 1.4 (no teste da rodada 1 falhou em via de deslocamento e em hidrografia; na ferrovia rodava porque a referência era a via, ausente do projeto, e com a ferrovia como referência falha igual).
- **CRS do projeto.** Na rodada 2 os seis workflows e os modelos do SAP rodaram de novo com o projeto em EPSG:4674, o CRS do projeto que o SAP monta. Nenhuma falha mudou de classe: as de GRASS, unicode, snap hierárquico, direcionamento da drenagem e geometria inválida do dado de teste seguem iguais, e nenhum passo falhou por camada que não carrega ou por reprojeção.
- A conferência desses passos fica para o operador, no QGIS com a interface.
