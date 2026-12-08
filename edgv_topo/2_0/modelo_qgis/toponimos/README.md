# EDGV Topo 2.0: Modelos QGIS Topônimos

------------------------------------

Modelos e workflow do DSGTools para os topônimos na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 (`edgv_topo/1_4/workflow/toponimos_cdgv_topo_14.workflow`) em 2026-12-08, pelo método do piloto da ferrovia, com a unificação de duas variantes na rodada 2 do mesmo dia (decisão 6).

## Classes utilizadas

- elemnat_toponimo_fisiografico_natural_p;
- elemnat_toponimo_fisiografico_natural_l;
- llp_localidade_p;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

Os passos gerais rodam sobre todas as camadas carregadas, pela expressão sobre `@layers` que exclui rascunho, revisão, validação, auxiliares, moldura e flags.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/toponimos.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/toponimos/` (2 próprios e 2 variantes de modelo geral, explicadas na decisão 6);
- modelos gerais usados pelo workflow: `edgv_topo/2_0/modelo_qgis/gerais/` (13).

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `gerais/manipulacao_preliminar_geometria.model3` | - | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `toponimos/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | sim |
| 3 | Unir linhas com o mesmo conjunto de atributos | `toponimos/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | Identificar linhas entrelaçadas | `toponimos/identifica_toponimos_fisiograficos_naturais_l_entrelacados.model3` | `flags_linhas_entrelacadas` | para | não |
| 5 | Limpeza suave das linhas | `gerais/limpeza_suave_linhas.model3` | - | para | sim |
| 6 | Identifica problemas de construção entre geometrias | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 7 | Corrige compartilhamento de vértices entre camadas | `gerais/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 8 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `toponimos/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | - | para | não |
| 9 | Limpeza completa das linhas | `gerais/limpeza_completa_linhas.model3` | `saida_clean_flags` | para | sim |
| 10 | Identifica problemas de construção entre geometrias pós limpeza completa | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 11 | Simplificação de Douglas-Peucker | `gerais/simplificacao_linhas.model3` | `flags_simplificacao` | para | sim |
| 12 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós Douglas-Peucker | `toponimos/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | sim |
| 13 | Identificar geometrias com densidade incorreta de vértices | `gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 14 | Identificar undershoot com moldura e conexão de linhas | `gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 15 | Identificar Z | `gerais/identifica_z.model3` | `flag_z` | para | não |
| 16 | Identificar overlaps dentro da mesma camada | `gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 17 | Identificar toponimos linha com mesmo conjunto de atributos | `gerais/identificar_linhas_nao_unidas_com_mesmo_atributo.model3` | `flag_linhas_nao_mergeadas` | para | não |
| 18 | Identificar erros de ortografia no atributo nome | `gerais/identifica_erro_ortografia_atributo_nome.model3` | - | para | sim |
| 19 | Identificar erros de atributação | `gerais/identifica_erros_atributacao.model3` | - | para | sim |
| 20 | Identificar erros de relacionamentos espaciais | `toponimos/identifica_erros_relacionamentos_espaciais_toponimos.model3` | `flags_p`, `flags_l` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4, que é o que roda na produção. Dos 20 passos, 16 tinham o .model3 da pasta da 1.4 diferente do embutido, e o `identificar_linhas_nao_unidas_com_mesmo_atributo` nem tinha arquivo na pasta: vale o embutido.
2. **Camadas.** As três classes do tema e as molduras passam 1:1, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0 (`conversao_pg-edgv300topo14_pg-edgv-topo20.json`, no repositório `modelagens`); nenhum nome mudou. `moldura` é a camada do SAP e não muda.
3. **Lista negra de atributos** (manipulação preliminar, unir linhas, limpeza completa, simplificação e linhas não unidas). Saem as quatro colunas de autoria, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem na 2.0, além das duplicatas. Entram as dez colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao`, `escala_minima_derivacao`) e, como as cinco listas já ignoravam `texto_edicao`, os treze atributos de edição da 2.0. No banco de teste, com dois topônimos linha contíguos e de mesmo conjunto de atributos, o modelo da 1.4 não uniu nada e não apontou nada; o portado apontou a linha não unida e uniu as duas (4 para 3 linhas, relido do banco).
4. **Regras de atributo** embutidas em `identifica_erros_atributacao` (TEXT e RULEDATA): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` no HEAD (195 regras). Quando o arquivo mudar, regere o workflow.
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0`, e o workflow passa a se chamar "Topônimos EDGV Topo 2.0".
6. **Variantes de modelo geral.** Dois modelos gerais estão embutidos neste workflow com comportamento diferente da pasta `gerais/` da 2.0: `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas` (só linhas, onde a pasta usa linhas e polígonos) e `unir_linhas_com_mesmo_conjunto_de_atributos` (traz `ALLOW_CLOSED_LINES_ON_OUTPUT` falso). A divergência já existia entre os workflows da 1.4, e o chefe decidiu em 2026-12-08 preservar o comportamento: a versão deste workflow fica na pasta do tema, com o mesmo nome. Outros dois, `identifica_problemas_construcao_entre_geometrias` (passos 6 e 10) e `identifica_erros_atributacao` (passo 19), só diferiam da pasta `gerais/` no layout: a posição de uma caixa no desenho, e o parâmetro `FILE` vazio (`""`) onde a pasta o tem nulo, que o algoritmo lê do mesmo jeito. Na rodada 2 os três passos passaram a embutir o arquivo de `gerais/`, e as duas variantes saíram da pasta do tema. No banco de teste, com uma geometria de topônimo duplicada e dois erros de atributo, a variante e o geral apontaram o mesmo: 1 duplicada e 2 erros de atributação.

## Resultado da prova no banco Topo 2.0 de teste

Os 20 passos rodaram em ordem no QGIS 4, com o DSGTools, contra feições sintéticas válidas e com defeito, e a edição foi gravada e relida do banco. Apontaram o que deviam: linhas entrelaçadas (1), linha não unida (1, rodado antes da união), erros de atributação (2) e relacionamentos espaciais (2 pontos e 5 linhas, das regras "não sobrepõe", "não deve tocar", "não deve conter" e "não deve estar fora"). Unir linhas uniu as duas linhas contíguas, e o compartilhamento de vértices acrescentou os vértices das interseções.

## Pendências

- **Manipulação preliminar** (identificação de unicode inválido) não roda fora da interface do QGIS 4, porque pede o canvas, e o modelo da 1.4 falha igual. **Limpeza suave, limpeza completa e simplificação** usam o GRASS, que o runner de teste não tem configurado. A conferência desses passos fica para o operador, no QGIS com a interface.
