# EDGV Topo 2.0: Modelos QGIS Intersecção Transportes x Hidrografia

------------------------------------

Modelos e workflow do DSGTools para a intersecção entre transportes e hidrografia na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Portados da Topo 1.4 em 2026-12-08, pelo método do piloto da ferrovia.

## Classes utilizadas

- infra_via_deslocamento_l, infra_ferrovia_l e elemnat_trecho_drenagem_l, citadas pelo nome nos passos do tema;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição;
- nos passos que usam todas as camadas carregadas, as demais camadas que o SAP carrega no lote;
- nos modelos fora do workflow, também infra_mobilidade_urbana_l, infra_travessia_hidroviaria_l, infra_elemento_viario_l e infra_barragem_l.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/interseccao.workflow`, que embute cada modelo por cópia (na 1.4 ele morava nesta pasta, como `workflow_interseccao_topo.workflow`);
- modelos do tema usados pelo workflow (3): `identifica_erros_atributacao_interseccao`, `identifica_erros_elemento_viario_transporte` e `identifica_erros_elemento_viario_hidrografia`;
- modelos do tema fora do workflow (6), portados do .model3 da pasta da 1.4: `corrige_compartilhamento_de_vertices_intersec`, `identifica_entrelacamento`, `identifica_vertice_nao_compartilhado_nas_interseccoes`, `identifica_vertice_nao_compartilhado_nos_segmentos_compartilhados_interseccoes`, `verifica_elementos_viarios` e `verifica_interseccoes`;
- variante de geral, na mesma pasta (1): `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos`, que aqui corrige (`TYPE` verdadeiro) e no geral comum não; o workflow procura primeiro aqui e depois em `gerais/`;
- modelos gerais usados pelo workflow: `edgv_topo/2_0/modelo_qgis/gerais/` (13).

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `gerais/manipulacao_preliminar_geometria.model3` | `flags_unicode_invalido_a`, `flags_unicode_invalido_l`, `flags_unicode_invalido_p` | para | não |
| 2 | Identificar geometrias inválidas (com correção) e ângulos pequenos | `interseccao/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Unir linhas com mesmo conjunto de atributos | `gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | Limpeza Suave das Linhas | `gerais/limpeza_suave_linhas.model3` | - | para | sim |
| 5 | Identificar problemas de construção entre geometrias | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 6 | Corrige compartilhamento de vértices entre camadas | `gerais/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 7 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós correção de vértices | `interseccao/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos.model3` | `flags_geometrias_invalidas` | para | não |
| 8 | Limpeza completa das linhas | `gerais/limpeza_completa_linhas.model3` | - | para | sim |
| 9 | Identificar problemas de construção entre geometrias pós limpeza completa | `gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 10 | Simplificação de Douglas-Peucker | `gerais/simplificacao_linhas.model3` | - | para | sim |
| 11 | Identificar problemas de compartilhamento de vértices | `gerais/identifica_problemas_compartilhamento_vertices.model3` | `flag_vertices_proximo_arestas`, `flag_geometrias_invalidas`, `flag_vertices_nao_compartilhados_interseccoes`, `flag_vertice_nao_compartilhado_em_seg_compartilhado` | para | não |
| 12 | Identificar geometrias com densidade incorreta de vértices | `gerais/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 13 | Identificar undershoot com moldura e conexão de linhas | `gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | avisa | não |
| 14 | Identificar Z | `gerais/identifica_z.model3` | `flag_z` | para | não |
| 15 | Identificar overlaps dentro da mesma camada | `gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 16 | Identificar erros de ortografia no atributo nome | `gerais/identifica_erro_ortografia_atributo_nome.model3` | - | para | sim |
| 17 | Identificar erros de atributação | `interseccao/identifica_erros_atributacao_interseccao.model3` | `flags_erros_atributos` | avisa | sim |
| 18 | Identificar erros de relacionamentos espaciais nos elementos viários de transportes | `interseccao/identifica_erros_elemento_viario_transporte.model3` | `flags_elemento_viario_via_deslocamento_solto`, `flags_elemento_viario_ferrovia_solto` | para | não |
| 19 | Identificar erros de relacionamentos espaciais nos elementos viários de hidrografia | `interseccao/identifica_erros_elemento_viario_hidrografia.model3` | `flags_elemento_viario_solto` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4. Três gerais da pasta da 1.4 estavam defasados do embutido: `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos` (passos 2 e 7), `unir_linhas_com_mesmo_conjunto_de_atributos` (3) e `limpeza_suave_linhas` (4). Os três modelos do tema eram iguais ao embutido.
2. **Camadas.** Todas passam 1:1, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0 (`conversao_pg-edgv300topo14_pg-edgv-topo20.json`); `infra_elemento_viario_l` e `infra_barragem_l` continuam existindo na 2.0. `moldura` é a camada do SAP e não muda.
3. **Elemento viário.** Os passos 18 e 19 já tratavam a obra de arte como atributo da linha, que é o modelo da 2.0: o 18 aponta o trecho de via ou ferrovia com `tipo_elemento_viario` diferente de 97 e 9999 cujas pontas não tocam trecho sem elemento viário, e o 19 faz o mesmo com a drenagem em galeria ou bueiro (`em_galeria_bueiro` = 1). Os códigos que a 2.0 acrescenta ao domínio (205 Ponte flutuante, 601 Barragem, 602 Dique, 701 Corte e 702 Aterro, changelog da Topo 2.0, seções 1.8 e 5) entram sem mudar o modelo, porque o filtro é "diferente de 97 e 9999": o trecho de via sobre a barragem também tem de se ligar à via nas duas pontas. A `aux_elemento_viario_p`, fila de obra de arte que veio como ponto de fonte externa, não é lida por nenhum passo.
4. **Lista negra de atributos** (passos 1, 3, 8 e 10): a mesma regra do piloto da ferrovia.
5. **Regras de atributo** embutidas em `identifica_erros_atributacao_interseccao` (passo 17): o texto de `edgv_topo/2_0/regra_atributacao/regras_300_topo.json` no HEAD (blob `eaf3c7a`), pela decisão do Chefe da DGEO para a carta topográfica. Na 1.4 o passo embutia regras próprias: 61 regras, com metadado "EDGV 3.0 Orto 2.2.6", das quais 57 estão no `interseccao.json` da 1.4. O Chefe da DGEO decidiu, em 2026-12-08, que todos os temas da topo usam a `regras_300_topo.json`; o `interseccao.json` do tema não é lido pelo workflow. De suas 204 combinações de tabela, atributo e regra, 190 estão iguais na `regras_300_topo.json`, e as 14 que só ele tem são, em geral, versões mais cruas que ela refinou ou alertas de "incomum".
6. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0`, também nos quatro modelos que na 1.4 estavam no grupo "EDGV 3.0 Orto - Intersecções". O `model_name` de `identifica_erros_atributacao_interseccao` trazia o nome do modelo de limites e passa a "Identifica erros de atributação da intersecção"; o de `corrige_compartilhamento_de_vertices_intersec` repetia o do geral de mesmo nome e passa a "Corrige compartilhamento de vértices entre camadas (intersecção)". O workflow passa a se chamar "Intersecção Transportes x Hidrografia EDGV Topo 2.0".

## Consertos da rodada 2 (2026-12-08)

1. **A obra de arte também no atributo da via, nos três modelos fora do workflow.** Na Topo 2.0 a ponte, o vau, o túnel, o viaduto e a via sobre barragem ou dique são `tipo_elemento_viario` da própria via, e `infra_elemento_viario_l` fica para o caso puro (changelog da Topo 2.0, seção 1.8). Os modelos da 1.4 só liam a classe. Os três campos usados abaixo são NOT NULL no DDL da 2.0.
   - `verifica_interseccoes`: o cruzamento de drenagem com via só entra na conta se a via não tem obra de arte que deixe a água passar (`"tipo_elemento_viario" not in (101,102,201,202,203,204,205,301,302,401,402,601,602)`) e se a drenagem não está em galeria ou bueiro (`"em_galeria_bueiro" <> 1`). Ficam de fora 701 Corte e 702 Aterro, que na 1.4 eram `infra_alteracao_fisiografica_antropica_l` e não abonavam o cruzamento. A classe `infra_elemento_viario_l` e a `infra_barragem_l` continuam abonando, como na 1.4. O filtro entra antes do `lineintersections`, e não como "ponto disjunto da via com obra": o ponto calculado sobre a própria via pode cair fora dela por arredondamento.
   - `verifica_elementos_viarios`: aponta, além do elemento da classe, a via com ponte ou vau no atributo (`201` a `205`, `401` e `402`) que não cruza drenagem, e junta os dois braços antes do recorte pela moldura. Na classe, o modelo passa a olhar só o que transpõe drenagem (`"tipo" in (201,202,203,204,205,401,402,501)`): na 1.4 ele apontava também o túnel, o viaduto e a passagem elevada longe de rio, que não têm por que cruzar drenagem.
   - `identifica_entrelacamento`: a entrada passa a ser a classe junto com a via de `tipo_elemento_viario` diferente de 97 e 9999, comparada com as vias.
2. **`corrige_compartilhamento_de_vertices_intersec`**: o arquivo da pasta voltou a ser o do porte do grupo do tema, com o `model_name` "Corrige compartilhamento de vértices entre camadas (intersecção)"; o porte avulso tinha gravado o nome do geral. Os outros cinco modelos fora do workflow eram iguais, byte a byte, ao porte do grupo.

## Prova

- Estática: o conferidor aprova o workflow e a pasta do tema (5.980 referências, 0 reprovadas), e cada passo embutido é igual, byte a byte, ao .model3 achado primeiro na pasta do tema e depois em `gerais/` do repositório (sincronia 0). Ele reprova o workflow da 1.4 contra a 2.0 (33 reprovações, 9 distintas) e as cópias alteradas de propósito (código 503 fora do domínio, campo `em_galeria_bueir` e `tipo_elemento_viari` inexistentes).
- Rodada 2, A/B no mesmo banco, modelo da rodada 1 contra o de agora:
  - `verifica_interseccoes` apontava 4 cruzamentos e agora aponta 2. Saíram os dois falsos: a drenagem sob a ponte gravada no atributo da via (-51,2235, -30,02) e a galeria que cruza a via (-51,217, -30,02). Ficaram os dois verdadeiros: a drenagem que cruza a via sem obra (-51,2425, -30,02) e a que cruza a via em aterro (-51,234, -30,047).
  - `verifica_elementos_viarios` apontava 2 e agora aponta 3. Saiu o viaduto da classe longe de rio; ficou a ponte solta da classe; entraram a ponte solta no atributo e a ponte no atributo que não cruza drenagem. O viaduto no atributo não é apontado.
  - `identifica_entrelacamento` apontava 0 e agora aponta 1, a ponte no atributo que cruza três vezes a via vizinha.
- Dinâmica da rodada 1, num banco Topo 2.0 de teste com 11 vias, 2 ferrovias, 1 mobilidade urbana, 1 travessia e 6 drenagens sintéticas: o passo 18 apontou as duas pontas da ponte solta e nenhuma da ponte ligada à via dos dois lados; o 19 apontou as duas pontas da galeria solta e nenhuma da galeria entre dois trechos normais; unir linhas uniu as duas vias de mesmo conjunto de atributos (11 para 10); o 17 apontou os atributos a preencher das duas vias com 9999.

## Conserto da rodada 4 (2026-12-08): o texto da flag de interseção

- **`verifica_interseccoes` dizia "drenagem permanente" e confere toda drenagem.** Decisão do chefe: a conferência continua em toda drenagem, porque a carta manda deixar o `regime` Desconhecido sem fonte, e filtrar `regime` = 1 sumiria com ela; só o texto muda. O motivo passou de "interseccao de drenagem permanente com via_deslocamento nao possui elemento viario" para "Intersecção de drenagem com via de deslocamento não possui elemento viário". O modelo não está em workflow, e nenhum outro modelo do perfil tinha o texto.
- **Prova A/B** no banco de teste Topo 2.0, projeto em EPSG:4674: uma via com `tipo_elemento_viario` 97 cruzada por uma drenagem permanente (`regime` 1) e por uma temporária (`regime` 3), as duas fora de galeria. Antes e depois, 2 apontamentos, nos dois cruzamentos; antes os dois diziam "drenagem permanente", inclusive o da temporária, e depois os dois trazem o texto novo.

## A ferrovia no `verifica_interseccoes` (decisão do chefe, 2026-12-22)

- **A ferrovia que cruza a drenagem sem obra de arte passava calada**, porque o modelo só lia a via. Agora ele junta `infra_via_deslocamento_l` e `infra_ferrovia_l` antes do filtro de obra de arte, e a ferrovia segue o mesmo critério da via, com o texto "Intersecção de drenagem com ferrovia não possui elemento viário". O que ele aponta na via não muda, e folha sem ferrovia, ou com a camada vazia, roda como antes. Na 1.4 o conserto é o mesmo, com o filtro só na ferrovia.
- **A ferrovia que cruza a via sem estar dividida não entrou aqui**, porque já é apontada na subfase da via: passo 21 do `via_deslocamento.workflow`, "Line from input not split on intersection".
- **Prova**: `.dev/prova_transportes.py`, no QGIS 4. Numa folha real de 3.504 vias, 36 ferrovias e 5.317 drenagens, os apontamentos passam de 1.260 para 1.325, e os 65 novos são todos de ferrovia.

## Defeitos e lacunas que ficam

- **O passo 2 e o 7 corrigem e escondem a geometria que não conseguem consertar.** O `identifyandfixinvalidgeometries` roda aqui com `TYPE` verdadeiro, e no DSGTools 5.4.0 (`core/GeometricTools/layerHandler.py`, `identifyInvalidGeometries`, função `evaluate`) a flag é zerada quando há correção e só volta se o `make_valid` mudar a geometria. No banco de teste, com a camada em edição, o vértice duplicado foi consertado e a autointerseção passou sem flag nem conserto; fora de edição, as duas flags somem e nada é gravado. O conserto é no plugin.
- **Unicode e GRASS.** O passo 1 (unicode) pede o canvas e os passos com GRASS (4, 8 e 10) não gravam no runner, como no piloto. A conferência deles fica para o operador, no QGIS com a interface.
- **Os passos 4, 8, 10 e 16 não declaram camada de flag**, como na 1.4, mas pausam depois de rodar e carregam a saída, então o workflow não segue sozinho.
