# EDGV Topo 2.0: Modelos QGIS Limites

------------------------------------

Modelos do DSGTools para os limites na produção EDGV Topo 2.0 (modelo 1.0.0). Portados da Topo 1.4 em 2026-12-08, no porte dos modelos soltos: nenhum workflow da Topo 1.4 embute estes modelos, e não há workflow de limites na Topo 2.0. A fonte de cada um é o .model3 da pasta `edgv_topo/1_4/modelo_qgis/limites/`. Na rodada 2 do porte (2026-12-08) os defeitos de lógica herdados foram consertados e a construção da área especial foi alinhada às regras do motor `dsg_topology`.

Os sete modelos da 1.4 são cópia dos limites da Orto 2.5 (`edgv_orto/2_5/modelo_qgis/limites/`): cinco são iguais byte a byte ao arquivo e ao passo embutido no `workflow_limites_orto.workflow`, o `snap_limites` é igual ao passo 9 embutido nesse workflow, e o `construcao_area_especial` é uma versão mais velha que a da Orto 2.5. Os sete ficam na Topo 2.0, por decisão do chefe.

## Classes utilizadas

- delimitador_limite_especial_l, centroide_limite_especial_p e as duas linhas de limite legal, llp_limite_legal_l (a linha da carta) e delimitador_limite_legal_l (a linha de construção do motor);
- na construção da área especial: delimitador_limite_legal_l, delimitador_massa_dagua_l, elemnat_trecho_drenagem_l, infra_ferrovia_l, infra_via_deslocamento_l e llp_delimitacao_fisica_l;
- no snap: delimitador_elemento_hidrografico_l, elemnat_elemento_hidrografico_l, delimitador_massa_dagua_l, elemnat_trecho_drenagem_l, infra_barragem_l, infra_ferrovia_l, infra_via_deslocamento_l e llp_delimitacao_fisica_l, nessa ordem; no lote do limite especial, depois delas, llp_limite_legal_l e delimitador_limite_legal_l, por último;
- a moldura: o modelo usa a primeira camada com feição da lista. Na construção da área especial a lista é `aux_moldura_area_continua_a,moldura,aux_moldura_a`, na ordem da regra; nos outros modelos continua `aux_moldura_a,moldura,aux_moldura_area_continua_a`.

Todas passam 1:1 pelo mapa de classes da conversão Topo 1.4 para Topo 2.0 (`conversao_pg-edgv300topo14_pg-edgv-topo20.json`, do repositório de modelagens), com o mesmo nome.

## Modelos

| Modelo | Nome na caixa de ferramentas | Camadas de saída |
|---|---|---|
| `construcao_area_especial.model3` | construcao_area_especial.model3 | `area_especial`, `delimitadores_nao_utilizados_area_especial`, `flag_invalida_poligono_area_especial`, `flags_poligonos_area_especial`, `holes_area_edificada` |
| `identifica_erros_atributacao_limites.model3` | identifica_erros_atributacao_limites | `flags_erros_atributos`, `atributos_incomuns` |
| `identifica_limites_entrelacados.model3` | Identifica limites entrelaçados | `flags_linhas_entrelacadas_limite_especial`, `flags_linhas_entrelacadas_limite_legal` |
| `identifica_linhas_segmentadas_com_mesmo_conjunto_de_atributos_limites_carta_orto.model3` | 15-Identificar linhas segmentadas com mesmo conjunto de atributos nos elementos dos limites | `flags_linhas_nao_unidas` |
| `identificar_linhas_nao_segmentadas_nas_interseccoes_limites.model3` | 16-Identificar linhas não segmentadas nas intersecções de elementos dos limites | `flags_elem_rede_nao_segmentados` |
| `identificar_pontas_soltas_pequenas_limites.model3` | Identifica pontas soltas pequenas limites | `flags_pontas_soltas_pequenas` |
| `snap_limites.model3` | Snap Limites | (edita as camadas) |

## Decisões

1. **Lista negra de atributos** (linhas segmentadas e construção de área especial). Saem as quatro colunas de autoria e `carta_simbolizacao`, `simbolizar_carta_mini` e `rotular_carta_mini`, que não existem na 2.0, além da duplicata de `tamanho_txt`. Entram as dez colunas da extensão que não são chave da feição (`geocodigo`, `fontes` e as de metadado de produção) e, onde a lista já ignorava a edição, os atributos de edição da 2.0. Sem o `geocodigo`, que é único por feição, a busca de linhas segmentadas não acha nenhuma.
2. **Regras de atributo** embutidas em `identifica_erros_atributacao_limites` (parâmetros TEXT e RULEDATA): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` no HEAD, como nos demais modelos da carta topográfica (decisão do chefe, 2026-12-08). O modelo da 1.4 embutia as regras de limites da Orto 2.5 (61 regras).
3. **Rótulo.** `model_group` passa a `CDGV_EDGV_Topo_2_0` (na 1.4 era vazio, `CDGV_EDGV_Topo` ou "EDGV 3.0 Orto - Transportes"). O `model_name` não mudou.

## Construção da área especial pela regra do motor

O `construcao_area_especial` segue a regra dos limites especiais de `nucleo/regras/topo20.regras` do repositório `dsg_topology` (branch `main`, commit d32566f), linhas 163 a 193:

| Regra | No modelo |
|---|---|
| centroide `centroide_limite_especial_p`, `sem_centroide=suprime` (163 a 179) | `INPUT_CENTER_POINTS` pelo nome da camada; `SUPPRESS_AREA_WITHOUT_CENTROID_FLAG` verdadeiro |
| `iguais=nome,tipo` (163 a 179) | a lista negra cobre os demais campos do centroide; entrou `geometria_aproximada`, que a lista portada da 1.4 deixava comparar |
| `linha ... delimitador_limite_especial_l obrigatorio` (181) | `BOUNDARY_LINE_LAYER`, com `CHECK_UNUSED_BOUNDARY_LINES` verdadeiro |
| drenagem, delimitador de massa d'água, via, ferrovia e delimitação física com `limite_especial in 1` (182 a 186) ou `limite_legal in 1,2,3,4` (188 a 192) | um `native:extractbyexpression` por camada, com `"limite_especial" = 1 OR "limite_legal" IN (1, 2, 3, 4)`, em `CONSTRAINT_LINE_LAYERS` |
| `delimitador_limite_legal_l` sem filtro (187) | `CONSTRAINT_LINE_LAYERS`, pela lista de camadas |
| `moldura` = anel de `aux_moldura_area_continua_a` (22 e 193) | `GEOGRAPHIC_BOUNDARY`, com `aux_moldura_area_continua_a` primeiro na lista |
| a regra não tem máscara nem polígono de restrição | saíram `delimitador_area_sem_dados_l`, `infra_barragem_l` e o polígono `infra_barragem_a`, que a 1.4 usava |

Lacunas que o DSGTools não expressa:

- **Uma classe por regime.** O motor constrói cada regime (tipo 2, 3, 4, 5 e 24 a 36) como classe própria, filtrando o centroide por `tipo`. O `buildpolygons` do DSGTools constrói todos de uma vez, com uma camada de centroide: onde dois regimes se sobrepõem (terra indígena dentro de unidade de conservação), as linhas de um cortam a área do outro e cada pedaço pede centroide. Separar por regime exigiria 17 passos com o centroide filtrado, e o delimitador não tem `tipo` para separar as linhas.
- **As cinco camadas filtradas precisam estar no projeto.** O filtro de atributo é um `extractbyexpression` com a camada pelo nome, e ele falha se a camada não está carregada; a lista sem filtro (`delimitador_limite_legal_l`) pula a camada ausente.
- O passo `identifysmallholes` (saída `holes_area_edificada`, nome herdado do modelo de área edificada) chama `iface.mapCanvas()` e só roda com a interface do QGIS aberta.

## Consertos da rodada 2 (2026-12-08)

Prova A/B no banco de teste Topo 2.0 com feições sintéticas de cada caso, mesmo banco para antes (estado da rodada 1) e depois, projeto em EPSG:4674 como o SAP monta.

- **Linhas segmentadas nunca apontavam.** Cada `identifyunmergedlineswithsameattributeset` recebia a própria camada de entrada como filtro de linha, então todo nó tocava o filtro. Agora o filtro de cada um é a OUTRA camada de limite, como no modelo de transportes. Antes: 0 apontamentos. Depois: 2, no nó do par de delimitadores de limite especial sem nada em volta e no nó do par de limites legais; o par de delimitadores cujo nó cai sobre um limite legal não foi apontado.
- **Construção de área especial não rodava.** As entradas traziam o ID da camada do projeto onde o modelo foi feito (`centroide_limite_especial_p_f43c3358_...`), e não o nome. Agora usam o nome, e o modelo segue a regra acima. Antes: falha "Could not load source layer". Depois (com o passo de buracos desligado só na cópia de prova, porque exige a interface): 3 áreas, a do anel fechado de delimitador com a área inteira (uma drenagem com `limite_especial` 2 que a atravessa não a cortou), a fechada por drenagem com `limite_especial` 1 e a fechada por `delimitador_limite_legal_l`.
- **Snap Limites não rodava.** O `PARAMETER_DICT` estava em sintaxe do Python (aspas simples, `False`), e o DSGTools falhava ao ler o JSON. Agora é JSON. A tolerância era `1`, em graus no EPSG:4674 (cerca de 111 km); passou a `1e-05` (cerca de 1 m), a mesma do `snap_area_sem_dados`. Antes: falha no `json.loads`. Depois, relido no banco: as pontas do delimitador e do limite legal a 0,5 m da drenagem foram para cima dela, e a ponta a 48 m não se moveu.

## Conserto da rodada 3 (2026-12-08): as duas linhas de limite legal

Decisão do chefe: os modelos conferem `llp_limite_legal_l` (a linha da carta) e `delimitador_limite_legal_l` (a linha de construção do motor, `topo20.regras` linha 187), cada uma como entrada própria. O filtro de cada uma segue a regra de que o limite legal fecha a ponta do especial, e nenhuma camada entra no próprio filtro onde isso esconderia ponta solta real.

| Modelo | Mudança |
|---|---|
| linhas segmentadas | passo novo para `delimitador_limite_legal_l`, com o especial de filtro (como o `llp_limite_legal_l`), e saída no mesmo merge; o filtro do especial passa a ser as duas linhas legais |
| linhas não segmentadas nas intersecções | passo novo de ponta solta para `delimitador_limite_legal_l`, sem filtro (como o `llp_limite_legal_l`); o especial ganha as duas linhas legais como filtro de linha, que antes era vazio |
| entrelaçados | passo novo para `delimitador_limite_legal_l` comparado com ele mesmo; a saída `flags_linhas_entrelacadas_limite_legal` junta as duas linhas legais |
| pontas soltas pequenas | `delimitador_limite_legal_l` entra no filtro de linhas comum; como entrada ele já rodava, porque o lote pega toda camada de linha do projeto |
| snap | terceiro lote, com `delimitador_limite_legal_l` de entrada e as mesmas referências e tolerância |

Prova A/B no banco de teste Topo 2.0, projeto em EPSG:4674, com feições sintéticas nas duas camadas:

- **Linhas segmentadas.** Antes 3, depois 3. Sai o nó de dois especiais que cai sobre um delimitador legal, que o filtro só com o `llp_limite_legal_l` não via, e entra o nó do par segmentado de delimitadores legais. Os dois apontamentos da rodada 2 seguem.
- **Linhas não segmentadas.** Antes 3, depois 5. Sai a ponta do especial que acaba no meio do delimitador legal. Entram a ponta do delimitador legal que para a 5 m de outro, que antes nenhum passo conferia, e a ponta de um especial de 3 m que sai do delimitador legal e fica solta, que o filtro novo passou a enxergar.
- **Entrelaçados.** Na saída do limite legal, antes 1, depois 2: o par entrelaçado de delimitadores legais entra.
- **Pontas soltas pequenas.** Antes e depois iguais, 8 no conjunto denso e 4 num conjunto esparso com os casos a mais de 1,1 km um do outro. A mudança não alterou nenhum apontamento do teste (com o raio de busca de então, `0.01`; ver a rodada 4). Também foi medido um lote por camada de limite, sem a própria camada no filtro, e ele foi descartado por dois motivos. A autofiltragem não escondeu fragmento isolado neste algoritmo: os fragmentos de 3 m das três camadas saíram apontados nos três braços. E o merge falhou quando um lote não teve apontamento, porque o lote vazio devolve camada de ponto e os outros devolvem camada de linha.
- **Snap.** Relido no banco: antes, a ponta do delimitador legal a 0,5 m da drenagem não se moveu, e depois foi para cima dela, junto com a do especial e a do limite legal da carta. Nenhum outro delimitador legal se moveu.

## Conserto da rodada 4 (2026-12-08)

- **Snap do limite especial no limite legal.** O `topo20.regras` (`dsg_topology`, branch `main`, commit d32566f, linha 187) fecha o limite especial no `delimitador_limite_legal_l`, e a decisão da rodada 3 trata as duas linhas de limite legal do mesmo jeito. O lote do `delimitador_limite_especial_l` no `snap_limites` ganhou `llp_limite_legal_l` e `delimitador_limite_legal_l` no FIM da lista de referência. O lote (`batchrunalgorithmwithgeographicboundsconstraint`) roda o `snaplayeronlayer` uma vez por camada de referência, na ordem da lista, e só a entrada se move: a ponta que cai na tolerância de duas referências fica na última, que é o limite legal. O lote do especial passou a depender dos dois lotes do limite legal, para rodar depois que o legal já foi para cima da hidrografia e dos transportes. Os lotes do legal não ganharam o especial na referência: o legal nunca vai para o especial.
- **Prova A/B do snap**, relida no banco depois de gravar, com o dado reposto entre os braços (tolerância `1e-05` grau, cerca de 1 m):
  - a ponta do especial a 0,5 m do delimitador legal: antes não se moveu; depois foi para cima dele (y de -30,1000045 para -30,1);
  - a ponta do especial a 48 m do delimitador legal: não se moveu nos dois braços;
  - a ponta do especial a 0,5 m do `llp_limite_legal_l`: antes não se moveu; depois foi para cima dele;
  - a ponta de um delimitador legal a 0,5 m de um especial: não se moveu nos dois braços; depois, o especial ganhou um vértice nela;
  - o delimitador legal que para a 0,5 m de uma drenagem e o especial que para junto da ponta dele: antes, o legal foi para a drenagem e o especial ficou a 0,5 m da ponta nova do legal; depois, os dois acabam no mesmo ponto sobre a drenagem.
  - Uma variante sem a dependência deu o mesmo resultado nesta rodada: o QGIS rodou o lote do legal primeiro mesmo sem ela. A dependência fica para que a ordem não dependa do QGIS.
- **Raio de busca das pontas soltas pequenas.** Decisão do chefe (2026-12-08): o `SEARCH_RADIUS` do `identifysmallfirstorderdangles` rodado em lote (`batchrunalgorithmwithgeographicboundsconstraint`) passou de `0.01` para `0.0001`, em graus no EPSG:4674 (de cerca de 1,1 km para cerca de 11 m), em todos os modelos de pontas soltas pequenas da Topo 2.0. Com o raio de 1,1 km, qualquer linha que não toca a ponta e está a até 1,1 km dela fazia da ponta uma ponta solta, e a linha de filtro quase nunca a fechava. Aqui muda o `identificar_pontas_soltas_pequenas_limites`, que nenhum workflow embute. A prova está no README da ferrovia (`modelo_qgis/ferrovia/README.md`).

## Conserto da rodada 5 (2026-12-08): a delimitação física no snap

- **A regra.** O `topo20.regras` (`dsg_topology`, branch `main`, commit d32566f) conta `llp_delimitacao_fisica_l` como linha de fechamento do limite legal, com `limite_legal in 1` no país (linha 133), `in 1,2` na UF (143) e `in 1,2,3` no município (153), e do limite especial, com `limite_especial in 1` (186) ou `limite_legal in 1,2,3,4` (192). Nenhum lote do `snap_limites` a usava como referência.
- **A ordem.** O lote roda o `snaplayeronlayer` uma vez por camada de referência, na ordem da lista, e só a entrada se move: a ponta que cai na tolerância de duas referências fica na última. A delimitação física em geral já foi ajustada à hidrografia e aos transportes, então o limite vai para cima dela, e ela não se move. Nos dois lotes do limite legal ela entra no FIM da lista, depois da via; no lote do especial, depois da via e antes das duas linhas legais, que continuam por último, porque o especial vai para o legal, e o legal já foi para cima da física no lote anterior. A última vence só se a ponta, onde a referência anterior a deixou, ainda estiver na tolerância dela.
- **O filtro de atributo fica de fora.** O lote passa a camada inteira como `REFERENCE_LAYER`, sem filtro: a física entra como a drenagem, o delimitador de massa d'água, a via e a ferrovia já entravam, e uma ponta a menos de 1 m de uma física com `limite_legal` e `limite_especial` vazios também vai para cima dela. O que a regra cobra pelo atributo fica para o motor `dsg_topology`.
- Nenhum workflow da Topo 2.0 embute o `snap_limites`.
- **Prova A/B**, relida no banco depois de gravar, com o dado reposto entre os braços (tolerância `1e-05` grau, cerca de 1 m; projeto em EPSG:4674):
  - as pontas do `llp_limite_legal_l`, do `delimitador_limite_legal_l` e do especial a 0,5 m da física: antes não se moveram; depois foram para cima dela (y de -30,0099955, e de -30,0100045 no especial, para -30,01);
  - as mesmas três pontas a 48 m da física: não se moveram nos dois braços;
  - as cinco delimitações físicas e as duas drenagens: iguais à carga nos dois braços;
  - interação no limite legal: uma drenagem sem vértice no ponto, uma física que acaba em cima dela (em T) e as pontas das duas linhas legais a 0,5 m da drenagem e 0,6 m da física, uma de cada lado. Antes, as duas foram para a drenagem, cada uma a 0,6 m da física e a 1,2 m uma da outra, e o limite não fechava na física. Depois, o lote passa pela drenagem e por último pela física, cujo vértice final fica a 0,6 m da ponta já na drenagem: as duas pontas vão para o T, em cima da drenagem e da física, no mesmo ponto;
  - a mesma interação no especial: antes na drenagem a 0,6 m da física; depois no T;
  - o especial a 0,6 m de um delimitador legal que cruza a física e a 0,5 m da física: antes foi para o legal, a 0,5 m da física; depois a física o leva para ela, e o legal, por último, para o cruzamento, em cima dos dois. A física não tira o especial do legal.

## Pendências

- A sobreposição de regimes (lacuna acima) fica para o motor `dsg_topology`.
