# EDGV Topo 2.0: Modelos QGIS Ferrovia

------------------------------------

Modelos e workflow do DSGTools para a ferrovia na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 em 2026-12-07, como piloto do porte dos modelos para a Topo 2.0.

## Classes utilizadas

- infra_ferrovia_l;
- infra_via_deslocamento_l, só como filtro de linha da rede ferroviária (passo 20), quando está carregada;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/ferrovia.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/ferrovia/` (4);
- modelos gerais usados pelo workflow: `edgv_topo/2_0/modelo_qgis/gerais/` (15).

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 2 | Identifica geometrias inválidas e ângulos pequenos | `gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Identificar erros de atributação | `gerais/identifica_erros_atributacao.model3` | `atributos_incomuns`, `flags_erros_atributos` | segue | sim |
| 4 | Identificar erros de ortografia no atributo nome | `gerais/identifica_erro_ortografia_atributo_nome.model3` | `saida_verifica_ortografia_nome` | segue | não |
| 5 | Identificar linhas entrelaçadas | `ferrovia/identifica_ferrovia_entrelacadas.model3` | `flags_linhas_entrelacadas` | para | não |
| 6 | Limpeza Suave das linhas | `gerais/limpeza_suave_linhas.model3` | `saida_clean_flags` | para | não |
| 7 | Identifica problemas de construção entre geometrias | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 8 | Unir Linhas | `gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 9 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 10 | Snap Hierárquico | `ferrovia/snap_hierarquico_ferrovia.model3` | - | para | não |
| 11 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós snap | `gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 12 | Limpeza completa das linhas | `gerais/limpeza_completa_linhas.model3` | `saida_clean_flags` | para | não |
| 13 | Identifica problemas de construção entre geometrias pós limpeza completa | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 14 | Simplificação de Douglas-Peucker | `gerais/simplificacao_linhas.model3` | `flags_simplificacao` | para | não |
| 15 | Corrige compartilhamento de vértices entre camadas | `gerais/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 16 | Identificar geometrias com densidade incorreta de vértices | `gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 17 | Identificar undershoot com moldura e conexão de linhas | `gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 18 | Identificar Z | `gerais/identifica_z.model3` | `flag_z` | para | não |
| 19 | Identificar overlaps dentro da mesma camada | `gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 20 | Identificar erros na rede ferroviaria | `ferrovia/identificar_erros_rede_ferrovia.model3` | `flags_rede_ferroviaria` | para | não |
| 21 | Identificar pontas soltas pequenas nas linhas | `ferrovia/identificar_pontas_soltas_pequenas_ferrovia.model3` | `flags_pontas_soltas_pequenas` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4, que é o que roda na produção. Quatro modelos gerais da pasta da 1.4 estavam defasados do embutido (`identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos`, `identifica_erros_atributacao`, `limpeza_suave_linhas`, `unir_linhas_com_mesmo_conjunto_de_atributos`), e o mais divergente é o das regras de atributo.
2. **Camadas.** `infra_ferrovia_l`, `aux_moldura_a` e `aux_moldura_area_continua_a` passam 1:1, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0. `moldura` é a camada do SAP e não muda. O filtro `infra_*` das pontas soltas casa com as tabelas `infra_` da 2.0.
3. **Lista negra de atributos** (manipulação preliminar, unir linhas, limpeza completa, simplificação e rede ferroviária). Saem `operador_criacao`, `data_criacao`, `operador_atualizacao` e `data_atualizacao`, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem nem na 1.4 nem na 2.0, além das duplicatas. Entram as colunas da extensão que não são chave da feição: `geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`, pela regra do changelog da Topo 2.0 (seção 1.5) de levar à lista de campos a ignorar o que não entra na chave da feição. Sem o `geocodigo`, que é único por feição, unir linhas não une nada e a busca de feição duplicada não acha nenhuma: num banco Topo 2.0 de teste, o modelo da 1.4 deixou as 6 ferrovias como estavam e o portado uniu as duas que tinham o mesmo conjunto de atributos (6 para 5).
4. **Regras de atributo** embutidas em `identifica_erros_atributacao` (parâmetros TEXT e RULEDATA): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json`, igual ao do commit 69335e3 (195 regras). Quando o arquivo mudar, regere o workflow. Na 1.4 o workflow embutia as regras da EDGV 3.0 Pro 1.2.15 no TEXT e um conjunto diferente no RULEDATA.
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0`, para os modelos da 2.0 não se misturarem aos da 1.4 na caixa de ferramentas. O `model_name` dos quatro modelos do tema foi corrigido, porque na 1.4 eles traziam o nome de via de deslocamento e de drenagem. O workflow passa a se chamar "Ferrovia EDGV Topo 2.0".

## Consertos da rodada 2 (2026-12-08)

1. **O passo 2 identifica e não corrige, e o rótulo passa a dizer isso**: "Identifica geometrias inválidas e ângulos pequenos". O modelo continua com `TYPE` (corrigir a geometria de entrada) falso, pelo mesmo motivo do workflow de via de deslocamento: o passo para o workflow para o operador consertar, a correção automática já está no passo 7, e ligar a correção piora a detecção, porque o DSGTools 5.4.0 esconde a geometria que não consegue consertar (`core/GeometricTools/layerHandler.py`, `identifyInvalidGeometries`). No banco de teste, o passo aponta a autointerseção antes e depois.
2. **O passo 13 roda o que o rótulo diz**: `identifica_problemas_construcao_entre_geometrias`, o mesmo modelo do passo 7, com as camadas de flag `flags_a`, `flags_l` e `flags_p`. Na 1.4 ele rodava `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos`, que o passo 11 já roda; os workflows irmãos da Topo (via de deslocamento, passo 12; intersecção, 9; área edificada, 11; vegetação, 11; topônimos, 10; planimetria, 13) rodam problemas de construção depois da limpeza completa, que é onde a limpeza pode deixar geometria duplicada ou sobreposta. No banco de teste, o passo antigo não via a ferrovia duplicada e o novo aponta a duplicata e a sobreposição. O que se perde: o passo novo verifica geometria inválida com correção, e por isso deixa passar a autointerseção (o mesmo defeito do plugin); ela continua apontada pelos passos 2 e 11, antes da limpeza completa.
3. **O passo 20 passa a apontar linha não unida.** O `identifyunmergedlineswithsameattributeset` recebia a própria `infra_ferrovia_l` como camada de filtro de linha; como todo nó toca a camada de filtro, nada era apontado. O filtro passa a ser `infra_via_deslocamento_l`, como no modelo da rede de transporte da via, que filtra a ferrovia pela via: a ferrovia pode estar partida onde cruza a via. Se a via não está carregada, o filtro fica vazio (o `stringcsvtolayerlistalgorithm` pula a camada ausente) e toda junção de mesmo conjunto de atributos é apontada. A camada de flag deixa de se chamar `flags_rede_drenagem` e passa a `flags_rede_ferroviaria`.
4. **Nenhum passo com saída ficou sem `flagLayerNames`.** Os três sem camada de flag (8, unir linhas; 10, snap; 15, compartilhamento de vértices) não têm saída.

## Prova da rodada 2

- Estática: o conferidor aprova o workflow e a pasta do tema (3.168 referências, 0 reprovadas), e cada passo embutido é igual, byte a byte, ao .model3 achado primeiro na pasta do tema e depois em `gerais/` do repositório (sincronia 0). Ele reprova o workflow da 1.4 contra a 2.0 (90 reprovações, 19 distintas), o modelo da rede alterado de propósito (sincronia) e o nome de camada inexistente.
- A/B no banco de teste, com o modelo de antes e o de agora:
  - passo 2: 1 flag antes e depois, a autointerseção da ferrovia F8 (-51,244, -30,04);
  - passo 13: antes, só a autointerseção; agora, a geometria duplicada e a sobreposição de F1 com F3 (-51,21, -30,02);
  - passo 20, com a via carregada: 0 flag antes; agora 1, a junção de F4 com F5 (-51,244, -30,003), e não a de F6 com F7, que cai sobre a via V19. Sem a via carregada, aponta as duas junções.
- Parada, com o código do DSGTools: o passo 20 antigo dava "finished" e o workflow seguia; o 13 e o 20 de agora dão "finished with flags" e o workflow para.

## Pendências

- **Atributos de edição novos da 2.0** (`largura_simbologia`, `exibir_lado_simbologia`, `config_comprimento_simb`, `posicao_rotulo`, `exibir_linha_rotulo` e outros) não entraram na lista negra. A ferrovia não os tem, mas os modelos gerais são compartilhados, e a decisão volta no porte de via de deslocamento e de drenagem.
- **Snap hierárquico e identificação de unicode inválido** não rodaram fora da interface do QGIS 4 no teste (o snap falha com "A field with the same name (featid) already exists", também com o projeto em EPSG:4674, e o unicode pede o canvas), e o modelo da 1.4 falha igual. A conferência deles fica para o operador, no QGIS com a interface.
- **O passo 20 não filtra a rede pela via na checagem de construção.** O `identifynetworkconstructionissues` roda sem camada de filtro de linha, e no modelo da via ele filtra a ferrovia pela via. Não mexi, porque o caso não foi medido.

## Raio de busca das pontas soltas pequenas (2026-12-08)

Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o passo 21, `ferrovia/identificar_pontas_soltas_pequenas_ferrovia.model3`, e o passo embutido no workflow acompanha, igual byte a byte ao arquivo.

Prova A/B no banco de teste Topo 2.0, com o projeto em EPSG:4674 (`infra_ferrovia_l`, `infra_via_deslocamento_l` e `aux_moldura_a`), o modelo de antes e o de depois sobre o mesmo dado: uma ferrovia principal de 0,06 grau; o ramal F1, de 0,003 grau (abaixo do `MIN_LENGTH` de 0,005), que sai dela e acaba solto; o ramal F2, do mesmo tamanho, que acaba sobre a via R1; e a via R2, paralela à R1 a cerca de 440 m. Antes: 2 apontamentos, F1 e F2. O F2 saía porque a R2, que não toca a ponta dele, cai dentro do raio de 1,1 km. Depois: 1 apontamento, o F1.

## Ramal que acaba numa via, na subfase de ferrovia (decisão do chefe, 2026-12-08)

Na subfase "Extração de Ferrovia", o ramal de ferrovia que vai acabar numa via sai apontado como ponta solta, e isso é esperado. A ferrovia se extrai antes das vias: na linha de produção (`edgv_topo/2_0/linha_producao/lp_cdgv_edgv_30topo20.json`) a "Extração de Ferrovia" é pré-requisito da "Extração de Vias de Deslocamento", e a subfase da ferrovia não carrega `infra_via_deslocamento_l`, a camada de filtro do passo 20 e, pelo curinga `infra_*`, do passo 21. Na subfase da ferrovia a via ainda não existe, e nada fecha o ramal. Ele se fecha na conferência das vias e da interseção, as subfases "Extração de Vias de Deslocamento" e "Extração de Interseção de Hidrografia e Transporte", que carregam `infra_ferrovia_l` e `infra_via_deslocamento_l` juntas; o workflow de via de deslocamento roda as pontas soltas sobre as duas (`via_deslocamento/identificar_linhas_nao_segmentadas_nas_interseccoes_transportes.model3`). Decisão do chefe de 2026-12-08: a linha de produção fica como está.
