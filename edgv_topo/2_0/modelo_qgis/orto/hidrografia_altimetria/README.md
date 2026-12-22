# EDGV Topo 2.0: Modelos QGIS Hidrografia e Altimetria da Carta Ortoimagem

------------------------------------

Modelos e workflow do DSGTools para hidrografia e altimetria da carta ortoimagem na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais para Carta Ortoimagem (`lp_cdgv_orto_edgv_30topo20.json`), subfase "Extração da Hidrografia e Altimetria". Portados da EDGV 3.0 Orto 2.5 em 2026-12-08. A carta ortoimagem sai da Topo 2.0, com o corte do produto aplicado na criação do banco de edição.

## Classes utilizadas

- aux_observacao_a;
- aux_observacao_l;
- aux_observacao_p;
- aux_revisao_a;
- aux_revisao_l;
- aux_revisao_p;
- centroide_elemento_hidrografico_p;
- centroide_ilha_p;
- centroide_massa_dagua_p;
- cobter_massa_dagua_a;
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
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/orto/hidrografia_altimetria.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/orto/hidrografia_altimetria/` (26);
- modelos gerais da carta ortoimagem usados pelo workflow: `edgv_topo/2_0/modelo_qgis/orto/gerais/` (10), que não se editam pelo tema: o conserto que mudaria um geral vira variante na pasta do tema.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `orto/hidrografia_altimetria/manipulacao_preliminar_geometria.model3` | - | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `orto/hidrografia_altimetria/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Unir linhas com mesmo conjunto de atributos | `orto/hidrografia_altimetria/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | Identificar trechos de drenagens entrelaçados | `orto/hidrografia_altimetria/identifica_drenagens_entrelacadas.model3` | `flags_linhas_entrelacadas` | para | não |
| 5 | Limpeza Suave das Linhas | `orto/gerais/limpeza_suave_linhas.model3` | - | para | sim |
| 6 | Identifica problemas de construção entre geometrias pós limpeza suave | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 7 | Corrige compartilhamento de vértices entre camadas | `orto/gerais/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 8 | Manipulação preliminar de geometrias | `orto/hidrografia_altimetria/manipulacao_preliminar_geometria.model3` | - | para | não |
| 9 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `orto/hidrografia_altimetria/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 10 | Snap Hierárquico | `orto/hidrografia_altimetria/snap_hierarquico_hidrografia.model3` | - | para | sim |
| 11 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós snap | `orto/hidrografia_altimetria/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 12 | Limpeza completa das linhas | `orto/gerais/limpeza_completa_linhas.model3` | - | para | sim |
| 13 | Identifica problemas de construção entre geometrias pós limpeza completa | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 14 | Simplificação de Douglas-Peucker | `orto/hidrografia_altimetria/simplificacao_linhas.model3` | - | para | sim |
| 15 | Identifica problemas de compartilhamento de vértices | `orto/gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 16 | Identificar geometrias com densidade incorreta de vértices | `orto/gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 17 | Identificar undershoot com moldura e conexão de linhas | `orto/gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 18 | Identificar Z | `orto/gerais/identifica_z.model3` | `flag_z` | para | não |
| 19 | Identificar overlaps dentro da mesma camada | `orto/gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 20 | Identificar linhas segmentadas com mesmo conjunto de atributos | `orto/hidrografia_altimetria/identifica_linhas_segmentadas_com_mesmo_conjunto_de_atributos_hidrografia.model3` | `flags_drenagens_nao_segmentadas` | para | não |
| 21 | União de delimitadores / barragem / elemento_hidrografico_l / curva_nivel | `orto/hidrografia_altimetria/unir_delimitadores_barragens_elemento_hidrografico_curva_nivel.model3` | - | para | não |
| 22 | Identificar pontas soltas em delimitadores de massa d'água | `orto/hidrografia_altimetria/identifica_pontas_soltas_delimitador_massa_dagua.model3` | `pontas_soltas_limite_massa_dagua` | para | não |
| 23 | Fechar polígonos de massa d'água | `orto/hidrografia_altimetria/fechar_poligonos_massa_dagua.model3` | `flag_poligono`, `flags_geometria_invalida` | para | sim |
| 24 | Identificar pontas soltas em delimitadores de elementos hidrográficos | `orto/hidrografia_altimetria/identifica_pontas_soltas_elem_hidrografico_alt_hid.model3` | `pontas_soltas_elem_hid` | para | não |
| 25 | Fechar polígonos de elementos hidrográficos e construir ilhas | `orto/hidrografia_altimetria/fechar_poligonos_elem_hidrograficos_e_ilhas.model3` | `flags_poligonos`, `flag_invalida_poligono` | para | sim |
| 26 | Corrigir atributação dentro_de_poligono nas drenagens | `orto/hidrografia_altimetria/corrigir_atributacao_dentro_de_poligono.model3` | - | para | sim |
| 27 | Unir drenagens | `orto/hidrografia_altimetria/unir_drenagens.model3` | - | para | sim |
| 28 | Identificar elementos pequenos na rede de drenagem | `orto/hidrografia_altimetria/identificar_elementos_pequenos_na_rede.model3` | - | para | não |
| 29 | Identificar erros na construção da rede de drenagem | `orto/hidrografia_altimetria/identificar_erros_rede_drenagem.model3` | `flags_rede_drenagem` | para | não |
| 30 | Identificar linhas segmentadas com mesmo conjunto de atributos | `orto/hidrografia_altimetria/identifica_linhas_segmentadas_com_mesmo_conjunto_de_atributos_hidrografia_v2.model3` | - | para | não |
| 31 | Linha para multilinha | `orto/hidrografia_altimetria/linha_para_multilinha_drenagem.model3` | - | para | sim |
| 32 | Direcionamento da rede de drenagem | `orto/hidrografia_altimetria/direcionar_rede_drenagem.model3` | `flags_direcionamento_a`, `flags_direcionamento_l`, `flags_direcionamento_p` | para | sim |
| 33 | Identificar erros na atributação de drenagens | `orto/hidrografia_altimetria/identificar_erros_de_atributacao_das_drenagens.model3` | `flags_atributacao_drenagem` | para | não |
| 34 | Identificar de erros na atributação de curvas de nível | `orto/hidrografia_altimetria/identificar_erros_de_atributacao_das_curvas_de_nivel.model3` | `flags_atributacao_curva_de_nivel` | para | sim |
| 35 | Identificar erros de validação do terreno | `orto/hidrografia_altimetria/identificar_erros_validacao_terreno.model3` | `flags_validacao_terreno_a`, `flags_validacao_terreno_l`, `flags_validacao_terreno_p` | para | não |
| 36 | Identificar intersecções inválidas entre curvas de nível e drenagens | `orto/hidrografia_altimetria/identificar_interseccoes_invalidas_cn_drenagens.model3` | `flags_interseccoes_invalidas_cn_hidrografia` | para | não |
| 37 | Identificar intersecções inválidas entre curvas de nível e massas d'água | `orto/hidrografia_altimetria/identificar_interseccoes_invalidas_cn_massas_dagua.model3` | `flags_interseccoes_invalidas_cn_massas` | para | não |
| 38 | Identifica inconsistências entre curvas de nível e drenagens | `orto/hidrografia_altimetria/identificar_inconsistencias_cn_hidrografia.model3` | `flags_inconsistencia_cn_hidrografia` | para | não |
| 39 | Identificar erros de ortografia no atributo nome | `orto/gerais/identifica_erro_ortografia_atributo_nome.model3` | - | para | sim |
| 40 | Identificar erros de atributação na hidrografia e altimetria | `orto/hidrografia_altimetria/identifica_erros_atributacao_hidrografia_altimetria.model3` | `flags_erros_atributos` | para | sim |

## Decisões do porte da Orto 2.5

1. **Fonte de cada passo.** O XML embutido no workflow da Orto 2.5 (`edgv_orto/2_5/workflow/hidrografia_altimetria_cdgv_orto_25.workflow`), que é o que roda na produção. Em 5 passos o .model3 da pasta da Orto 2.5 diferia do embutido.
2. **Camadas.** Não há mapa oficial Orto 2.5 para Topo 2.0 em modelagens. A tradução encadeia dois mapas oficiais: `conversao_modelagens/arquivos_mapeamento/conversao_pg-edgv-300topo14_pg-edgv-300orto25.json`, lido ao contrário, e `edgv_300_topo/2_0/conversao/conversao_pg-edgv300topo14_pg-edgv-topo20.json`; depois confere o corte do produto em `edgv_300_topo/2_0/conversao/conversao_pg-edgv-topo20_pg-edgv-topo20-carta-orto.json`. Toda camada da Orto 2.5 que o workflow cita passa com o mesmo nome. Nenhuma camada fora do corte depois da rodada 2: os passos 2, 9 e 11 citavam `delimitador_area_edificada_l`, `delimitador_vegetacao_l`, `infra_mobilidade_urbana_l` e `infra_vala_l`, e o passo 16 `infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l`, que saíram; o passo 37 procurava `cobter_massa_dagua_a`, `massa_dagua_a` e `massa_dagua`, e ficou só a primeira, porque as duas outras não são tabela de modelagem nenhuma. O corte mantém `cobter_massa_dagua_a` (massa d'água com nome e que não seja do tipo 12).
3. **Lista negra de atributos.** Saem `operador_criacao`, `data_criacao`, `operador_atualizacao` e `data_atualizacao`, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem na Topo 2.0, além das duplicatas. Entram as colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`) e, onde a lista já ignorava a edição (`texto_edicao`), os atributos de edição da 2.0 (`ancora_horizontal`, `ancora_vertical`, `config_comprimento_simb`, `exibir_lado_simbologia`, `exibir_linha_rotulo`, `exibir_ponta_simbologia`, `exibir_rotulo_aproximado`, `largura_simbologia`, `ordem_simbologia`, `posicao_rotulo`, `rank_zoom`, `simb_ponto` e `suprimir_simbologia`).
4. **Regras de atributo** embutidas em TEXT e RULEDATA: o texto de `edgv_topo/2_0/regra_atributacao/orto/hidrografia_altimetria.json` no commit do porte (14 regras). Quando o arquivo mudar, regere o workflow. Na Orto 2.5 o workflow embutia 179 regras da Topo 1.3 no TEXT e as 14 do `hidrografia_altimetria.json` da Orto 2.5 no RULEDATA.
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0_Orto`, para os modelos da carta ortoimagem não se misturarem aos da carta topográfica na caixa de ferramentas. O workflow passa a se chamar "{DISPLAY}".
6. **Gerais e variantes.** O modelo que mora em `gerais/` na Orto 2.5 vai para `orto/gerais/` na variante portada comum a dois ou mais temas; a variante que só este tema usa fica na pasta do tema. A sincronia procura primeiro a pasta do tema e depois `orto/gerais/`: um nome que o tema usa como geral não existe na pasta do tema, e a variante desse nome leva o sufixo do tema.
7. **Lista negra em entrada única** (passo 29, `identificar_erros_rede_drenagem`). Na Orto 2.5 a lista negra era UMA entrada com os 25 nomes separados por vírgula, que o DSGTools lê como um nome de campo só, que não casa com nenhum; na prática o passo comparava todos os atributos. O porte a desmembrou em entradas próprias, como nas demais listas, e aplicou a regra da lista negra.
8. **Dois passos com o mesmo nome de modelo e XML diferente.** Os passos 20 e 30 usam `identifica_linhas_segmentadas_com_mesmo_conjunto_de_atributos_hidrografia`, mas a camada de flag difere (`flags_drenagens_nao_segmentadas` e `flags_linhas_nao_unidas`). O do passo 30 virou `..._hidrografia_v2.model3`, e o `originalName` do passo acompanha.
9. **Camada que a subfase não carrega.** Os passos 23, 26, 32, 33 e 37 citam `cobter_massa_dagua_a`, que a subfase de hidrografia não carrega na linha da Topo 2.0 nem carregava na da Orto 2.5; o porte não mudou isso.

## Rodada 2 (2026-12-08): consertos e alinhamento ao motor de topologia

- **Passo 37, campo da curva de nível dentro de massa d'água.** A expressão usava `"dentro_de_massa_dagua" = 1`, campo que não existe nem na Orto 2.5 nem na Topo 2.0 (o campo é `dentro_massa_dagua`); com ela o passo nunca reconhecia curva marcada dentro de massa d'água. Prova com uma massa d'água válida, uma curva marcada dentro e longe de qualquer massa (o erro que o passo diz medir) e uma curva não marcada que atravessa a massa: antes, 1 flag (só a que atravessa); depois, 2. E com uma curva marcada que atravessa a massa: antes, 1 flag falsa; depois, 0.
- **Id de camada de projeto no lugar do nome** (passo 25, `fechar_poligonos_elem_hidrograficos_e_ilhas`: delimitador do elemento hidrográfico e da ilha; passo 29, `identificar_erros_rede_drenagem`: entrada das drenagens não unidas). O valor era o id que a camada tinha no projeto de quem montou o modelo (`nome_<uuid>`), que não existe em outro projeto; virou o nome da camada. Prova com duas drenagens contíguas de mesmos atributos: antes, 0 flag; depois, 1. No passo 25, com um quadrado de delimitador do elemento hidrográfico e o centroide dentro: antes, o id não resolvia, o algoritmo ficava sem delimitador e construía a moldura inteira como um elemento hidrográfico (1 polígono de 0,03 grau quadrado) sem cobrar delimitador não utilizado; depois, constrói o quadrado (1 polígono de 0,000016 grau quadrado). No dado sintético completo do tema, o passo 25 passa de 0 elemento e 0 delimitador não utilizado para 1 elemento e 28 delimitadores não utilizados, que são as linhas de teste que não fecham face.
- **Construção de polígonos (passos 23 e 25) conferida contra `nucleo/regras/topo20.regras`.** Massa d'água (linhas 34 a 39): delimitador `delimitador_massa_dagua_l`, restrição `infra_barragem_l`, centroide `centroide_massa_dagua_p`, sem centroide suprime, já estava assim. Ilha (linhas 42 a 47): delimitador `delimitador_massa_dagua_l`, restrição `infra_barragem_l`, centroide `centroide_ilha_p`, sem centroide suprime. Elemento hidrográfico (linhas 50 a 56): delimitador `delimitador_elemento_hidrografico_l`, restrição `infra_barragem_l` e `delimitador_massa_dagua_l`, centroide `centroide_elemento_hidrografico_p`, sem centroide suprime. Os dois construtores do passo 25 dividem a lista de restrição (`infra_barragem_l,delimitador_massa_dagua_l`), e na ilha o segundo nome repete o delimitador, sem efeito. Já estava assim.
- **Densidade de vértices: o geral foi limpo (decisão do chefe, 2026-12-08).** O geral `orto/gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` citava `infra_mobilidade_urbana_l` e `infra_travessia_hidroviaria_l`, fora do corte; as duas saíram da lista, que ficou `infra_ferrovia_l,infra_via_deslocamento_l`, e o passo deste tema usa o geral. A variante que o tema tinha na própria pasta, igual ao geral limpo folha a folha, foi apagada (o mesmo em área sem dados, ferrovia, hidrografia e via de deslocamento).
- **O que a regra pede e o algoritmo do DSGTools não expressa** (`buildpolygonsfromcenterpointsandboundariesalgorithm`), registrado sem inventar: a linha de restrição com filtro de atributo (via e ferrovia sobre barragem ou dique, `tipo_elemento_viario in 601,602`, topo20.regras linhas 37, 38, 45, 46, 54 e 55), que fica fora da restrição; o segundo delimitador obrigatório (`delimitador_massa_dagua_l` na área sem dados e no elemento hidrográfico, linhas 52 e 68), que entra como restrição e por isso não é cobrado quando não separa duas faces; os atributos que devem ser iguais entre centroides da mesma face (`iguais=`), porque o algoritmo compara todos os atributos fora da lista negra; e a moldura, que o algoritmo recebe como limite geográfico (`aux_moldura_a` e afins) e não como o anel de `aux_moldura_area_continua_a` da linha 22, que fica fora do corte da carta ortoimagem.

## Pendências

- **Passo 32, direcionamento da rede de drenagem: defeito do DSGTools, não do modelo.** Com dado válido (uma rede em Y com a foz na moldura, com e sem trecho de direção fixada, e com um trecho isolado), o passo para com "ZeroDivisionError" em `DsgTools/core/GeometricTools/graphHandler.py`, função `buildAuxFlowGraph`, linha 724 (`stepSize = 100 / remainingEdges`, no commit `c3537339` do DSGTools instalado): a divisão só falha com `remainingEdges` igual a zero, isto é, quando a primeira passada (nós de entrada e de saída fixados) já direcionou todas as arestas. O código não tem ali a guarda `if remainingEdges == 0: return DiG`, que tem no passo 3 da mesma função. Rede dendrítica simples cai nesse caso. O conserto é no plugin (as duas linhas acima), fora desta obra.
- **Passo 37 com massa d'água inválida.** Com a massa d'água em laço (inválida) cruzada por uma curva, o passo para com "GEOS geoprocessing error: intersection failed" (no dado completo da rodada 1, "Could not create the combined clip geometry"); com a massa válida, roda. A causa é a geometria inválida em `cobter_massa_dagua_a`, que o algoritmo recorta sem validar. Os passos 2, 9 e 11 apontam a geometria inválida antes; o operador corrige antes de seguir.

## Limites do teste fora da interface (não são defeito do porte)

- **GRASS.** Limpeza suave, limpeza completa e simplificação usam o GRASS, que o runner fora da interface não tem configurado; não rodaram no teste, como não roda nenhum modelo que chama o GRASS nesse ambiente.
- **Unicode inválido.** A manipulação preliminar de geometrias pede o canvas do QGIS no passo de unicode e falha fora da interface, como na Topo 1.4; antes de falhar, o runner grava o que os passos anteriores do modelo já editaram (remoção de feição duplicada). A variante de hidrografia não tem o passo de unicode e rodou.
- **Snap hierárquico.** Falha fora da interface com "A field with the same name (featid) already exists", defeito que já existia na 1.4 (no teste da rodada 1 falhou em via de deslocamento e em hidrografia; na ferrovia rodava porque a referência era a via, ausente do projeto, e com a ferrovia como referência falha igual).
- **CRS do projeto.** Na rodada 2 os seis workflows e os modelos do SAP rodaram de novo com o projeto em EPSG:4674, o CRS do projeto que o SAP monta. Nenhuma falha mudou de classe: as de GRASS, unicode, snap hierárquico, direcionamento da drenagem e geometria inválida do dado de teste seguem iguais, e nenhum passo falhou por camada que não carrega ou por reprojeção.
- A conferência desses passos fica para o operador, no QGIS com a interface.

## Rodada 4 (2026-12-08): lista de campos ignorados da massa d'água

- **Passo 23, `fechar_poligonos_massa_dagua`.** A lista de campos ignorados (`ATTRIBUTE_BLACK_LIST`) era uma EXPRESSÃO (fonte 3), `'id;observacao;operador_criacao;data_criacao;operador_atualizacao;data_atualizacao'`: as quatro colunas de autoria da Topo 1.4, que não existem na Topo 2.0, e sem o `geocodigo`, que é único por feição. Virou lista fixa, a mesma do `fechar_poligonos_massa_dagua` da raiz da carta topográfica: `id`, `observacao`, `geocodigo` e as nove colunas da extensão Topo 2.0 que não são chave da feição (`fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao`, `escala_minima_derivacao`). O `centroide_massa_dagua_p` não tem atributo de edição, então nenhum entra; ficam comparados `nome`, `tipo` e `regime`, a chave `iguais=` da regra.
- **Prova A/B** no banco de teste Topo 2.0, projeto em EPSG:4674 com `centroide_massa_dagua_p`, `delimitador_massa_dagua_l`, `infra_barragem_l` e `aux_moldura_a`: uma lagoa (anel de delimitador) com dois centroides de mesmo nome, tipo e regime, e uma represa fechada por delimitador em U e pela barragem, com um centroide. Antes: 1 polígono (a represa) e 1 flag "Polygon with more than one center point with conflicting attributes" sobre a lagoa, porque os dois centroides diferem no `geocodigo`. Depois: 2 polígonos (a lagoa e a represa) e nenhuma flag.
- **A régua não via o defeito.** O conferidor da skill lia a lista fixa, mas não o literal de string de uma expressão. O inventário passou a ler o literal em parâmetro de lista de campos, dividido por `;` e `,`, conferido contra as tabelas da entrada do mesmo algoritmo, e o conferidor passou a reprovar lista de campos ignorados sem `geocodigo`. Contra este arquivo antes do conserto, ele reprova as quatro colunas de autoria e a falta do `geocodigo`; depois, aprova.
- **Pontas soltas fora da decisão do raio.** O passo 28, `identificar_elementos_pequenos_na_rede`, chama o `identifysmallfirstorderdangles` direto com `SEARCH_RADIUS` `0.0001` e não mudou. O `identificar_pontas_soltas_pequenas_hidrografia.model3` da pasta passou a `0.0001` na rodada 5.

## Rodada 5 (2026-12-08): raio das pontas soltas pequenas na chamada direta

- **Decisão do chefe.** A chamada direta (fora de lote) do `identifysmallfirstorderdangles` no `identificar_pontas_soltas_pequenas_hidrografia.model3` passou de `SEARCH_RADIUS` `0.01` para `0.0001` grau (de cerca de 1,1 km para cerca de 11 m), como os modelos em lote da rodada 4. Nenhum passo do workflow embute este modelo.
- **Prova A/B** no banco de teste Topo 2.0, projeto em EPSG:4674, numa cópia de prova do modelo (ver a pendência abaixo), com os dois raios sobre o mesmo dado. Antes 3 apontamentos, depois 2:
  - um trecho de 3 m preso no nó de duas drenagens, com a outra ponta livre: apontado nos dois braços;
  - um trecho de 3 m preso no nó e fechado por uma barragem: apontado nos dois braços (ver a pendência abaixo);
  - um trecho de 3 m isolado, com as duas pontas no mesmo delimitador de massa d'água, e uma barragem e uma drenagem a cerca de 300 m: antes apontado, porque a barragem a 300 m entrava no raio de 1,1 km e a ponta deixava de contar como fechada pelo delimitador; depois não.
- **A pendência da condição.** O modelo como está não aponta nada com raio nenhum: a condição "Tem drenagens" testa `@elemnat_trecho_drenagem_l_OUTPUT`, mas não depende do filho que produz essa variável, e no teste fora da interface o QGIS 4 avaliou a condição antes dele e pulou o passo de pontas soltas (zero apontamentos e nenhuma camada de saída, nos dois raios). A cópia de prova só acrescenta essa dependência. O mesmo teste `_OUTPUT is not NULL` aparece em outros três modelos deste tema, no workflow e no preparo da vegetação, e não foi medido.
- **A pendência do algoritmo.** Com o `MIN_LENGTH` de `5e-05` grau (cerca de 5,5 m) e o raio de 11 m, o trecho curto preso na rede sempre tem outra drenagem no raio da ponta, e o `identifyDangles` do DSGTools conta a ponta como solta mesmo quando ela toca a barragem ou o delimitador de filtro (`identifyDanglesAlgorithm.py`, `getDanglesOnInputLayerFeatures`, DSGTools `dev`). É defeito do plugin, e o raio de `0.01` também não o evitava. Consertado no DSGTools `dev` 21f84f3a (`identifySmallFirstOrderDangle.py`: a ponta que toca uma camada de filtro, ou a fronteira de um polígono de filtro, deixa de contar como livre), provado em camadas de memória: o trecho de 3 m preso na rede e fechado pela barragem saía apontado e deixou de sair. Ressalva: na rodada 6, com o mesmo dado e `infra_barragem_l` no projeto, o plugin antigo já não apontou esse trecho; sem `infra_barragem_l` no projeto saem os 2 desta rodada, então a contagem desta rodada pode ter medido a camada ausente, e não o algoritmo.

## Rodada 6 (2026-12-08): a condição "Tem drenagens" passa a depender do produtor

- **Conserto.** No `identificar_pontas_soltas_pequenas_hidrografia.model3`, o filho `native:condition_1` ganhou nas `dependencies` o filho `dsgtools:stringcsvtofirstlayerwithelementsalgorithm_1` (descrição `elemnat_trecho_drenagem_l`), que produz a variável `@elemnat_trecho_drenagem_l_OUTPUT` testada na condição. Nenhum passo de workflow embute este modelo, então só o `.model3` mudou.
- **Por que o QGIS errava a ordem.** O executor de modelos (`QgsProcessingModelAlgorithm::processAlgorithm`) só roda um filho depois do que `dependsOnChildAlgorithms` devolve, e essa função conta as `dependencies`, a fonte "saída de filho" e as variáveis de uma fonte "expressão". A condição do `native:condition` mora na configuração do filho (`alg_config`), que ela não lê. Sem a dependência, a condição e o produtor ficavam livres na mesma passada, e a ordem entre eles saía da iteração de um `QSet`, que muda de processo para processo. A variável saía NULL quando a condição rodava primeiro, e o ramo das pontas soltas era pulado sem erro (QGIS `final-4_0_0`, `src/core/processing/models/qgsprocessingmodelalgorithm.cpp`, linhas 374 a 398 e 2199 a 2268).
- **A interface roda o mesmo executor.** O workflow do DSGTools chama `processing.run` sobre o modelo, e o diálogo do modelo chega ao mesmo `processAlgorithm`, então o defeito também acontecia na interface, numa parte das sessões.
- **Prova A/B** no banco de teste Topo 2.0, projeto em EPSG:4674 com `elemnat_trecho_drenagem_l`, `delimitador_massa_dagua_l`, `infra_barragem_l` e `aux_moldura_a`, em 10 processos do QGIS 4 com os dois arquivos em cada um:
  - antes: em 3 dos 10 a condição rodou antes do produtor, o passo de pontas soltas foi pulado e saiu zero apontamento; nos outros 7 saiu 1 apontamento;
  - depois: nos 10 o produtor rodou antes da condição, e o QGIS passou a listar o produtor entre as exigências da condição. Saiu 1 apontamento nos 10, o trecho de 3 m preso no nó de duas drenagens com a outra ponta livre. O trecho fechado pela barragem e o trecho com as duas pontas no delimitador de massa d'água não foram apontados.
- **Os outros modelos com o mesmo teste.** Um levantamento por parser de todos os `.model3` e de todos os passos embutidos do perfil (o tema, os gerais, o preparo da vegetação, o `modelo_sap` e o `modelo_reambulacao`) achou 19 leituras de variável de saída de filho. Este modelo era o único em que o produtor não era dependência direta nem transitiva do filho que lê a variável. O mesmo defeito estava na Orto 2.5 e foi consertado do mesmo jeito em 2026-12-08 (`edgv_orto/2_5/modelo_qgis/hidrografia_altimetria/README.md`, processo 28).
- **Régua.** O conferidor da skill ganhou o eixo `dependencia`, que reprova a expressão de filho que lê `@<filho>_<saída>` sem depender do produtor. Contra este arquivo antes do conserto, ele reprova; depois, aprova.

## Rodada 7 (2026-12-22): água sem fluxo no direcionamento

O `WATER_BODY_WITHOUT_FLOW_FILTER_EXPRESSION` do passo 32 passou de `"tipo" in (6,7)` para `"tipo" in (6,7,11,12)`, no `direcionar_rede_drenagem.model3` e no passo embutido no workflow. A represa/açude sem fluxo (11) e o canal não operacional (12) ficavam fora de todos os filtros do passo, e nunca eram conferidos.

O filtro só pesa na conferência que o passo faz antes e depois de direcionar: passa a sair em `flags_direcionamento_a` a água desses tipos em que um rio entra e outro sai, e a ponta de rio que chega a ela deixa de sair como interseção inválida. O cálculo do sentido não usa este filtro: numa folha real de 5.317 trechos, os mesmos 2.161 viraram com o filtro antigo e com o novo.

Prova no QGIS 4 com o modelo inteiro, rio que entra e rio que sai de direção fixada: antes, apontadas as águas dos tipos 6 e 7; depois, as dos tipos 6, 7, 11 e 12.
