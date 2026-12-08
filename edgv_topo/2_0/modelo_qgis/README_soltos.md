# EDGV Topo 2.0: Modelos QGIS soltos

------------------------------------

Modelos do DSGTools que nenhum workflow embute, portados da Topo 1.4 e da Orto 2.5 em 2026-12-08 (porte dos modelos soltos) e consertados na rodada 2 do porte (2026-12-08). Este arquivo cobre os que não têm README de tema próprio: os da raiz desta pasta e os que caíram em pasta de outro tema. Os limites estão em `limites/README.md` e os transportes da carta ortoimagem em `orto/transportes/README.md`.

| Modelo | Origem | Rodada 2 |
|---|---|---|
| `complementa_centroides.model3` | Topo 1.4, raiz | sem mudança |
| `fechar_poligonos_massa_dagua.model3` | Topo 1.4, raiz | alinhado à regra da massa d'água |
| `invalid_geometries_corpo_dagua.model3` | Topo 1.4, raiz | sem mudança |
| `area_edificada/linha_para_multilinha_delimitador_area_edificada.model3` | Topo 1.4 | sem mudança |
| `area_edificada/seccionar_linhas_com_linhas.model3` | Topo 1.4 | consertado |
| `orto/planimetria/identifica_angulos_de_construcao_incorretos.model3` | Orto 2.5 | sem mudança |
| `orto/planimetria/identifica_erros_relacionamentos_espaciais_planimetria.model3` | Orto 2.5 | lista negra desmembrada, massa d'água pela regra, torre fora |
| `orto/hidrografia_altimetria/identificar_drenagens_nao_segmentadas_nas_interseccoes.model3` | Orto 2.5 | sem mudança |
| `orto/hidrografia_altimetria/identificar_pontas_soltas_pequenas_hidrografia.model3` | Orto 2.5 | sem mudança |

## Cópias removidas na rodada 2

Iguais byte a byte a outro arquivo, conferidas por comparação de bytes antes de apagar:

| Removido | Era cópia de |
|---|---|
| `vegetacao/seccionar_linhas_com_linhas.model3` | `area_edificada/seccionar_linhas_com_linhas.model3` (as duas também são iguais na Topo 1.4) |
| `gerais_edit_area_edificada/ajusta_conectividade_linhas.model3` | `gerais/ajusta_conectividade_linhas.model3` (iguais também na Topo 1.4) |
| `orto/ferrovia/snap_hierarquico_ferrovia.model3` | o passo 10 ("Snap Hierárquico", `snap_hierarquico_via_deslocamento.model3`) embutido em `edgv_orto/2_5/workflow/ferrovia_cdgv_orto.workflow`; o porte desse passo está em `workflow/orto/ferrovia.workflow` e em `orto/ferrovia/snap_hierarquico_ferrovia_carta_orto.model3` |
| `orto/transportes/identifica_linhas_pequenas.model3` | `orto/transportes/identifica_linhas_pequenas_transporte.model3` |

## Construção de polígono pela regra do motor

Régua: `nucleo/regras/topo20.regras` do repositório `dsg_topology` (branch `main`, commit d32566f), regra da massa d'água, linhas 34 a 39.

| Regra | `fechar_poligonos_massa_dagua` (topo) | `identifica_erros_relacionamentos_espaciais_planimetria` (orto) |
|---|---|---|
| centroide `centroide_massa_dagua_p`, `sem_centroide=suprime` (34) | já era; supressão verdadeira | supressão passou de falso a verdadeiro |
| `iguais=nome,tipo,regime` (34) | a lista negra saiu da variável `@attribute_black_list` (campos da 1.4 separados por ponto e vírgula, que o QGIS leu como um nome só) e virou lista fixa com os demais campos do centroide | lista desmembrada, um campo por item |
| `delimitador_massa_dagua_l obrigatorio` (35) | já era; delimitador não usado é apontado | já era |
| `infra_barragem_l` (36) | já era | entrou |
| via e ferrovia com `tipo_elemento_viario in 601,602` (37 e 38) | entraram, por `extractbyexpression` | entraram, por `extractbyexpression` (as duas estão no corte) |
| `moldura` = anel de `aux_moldura_area_continua_a` (22 e 39) | `aux_moldura_area_continua_a` primeiro na lista | idem |

Lacunas: via e ferrovia filtradas precisam estar no projeto, porque o `extractbyexpression` falha com camada ausente. Na orto, o corte só traz via federal ou estadual (e a que carrega divisa): a represa fechada por via municipal sobre barragem fica aberta no banco da carta ortoimagem, porque a regra não redesenha a barragem por baixo da via.

## Consertos da rodada 2 (2026-12-08)

Prova A/B no banco de teste Topo 2.0, mesmas feições sintéticas para antes (estado da rodada 1) e depois, projeto em EPSG:4674, que é o CRS do projeto que o SAP monta.

- **`fechar_poligonos_massa_dagua`.** Antes: 1 polígono, do tamanho da moldura, porque a represa fechada por via sobre barragem (601) ficou aberta e o centroide dela caiu na face de fora; a massa d'água com dois centroides de mesma chave foi apontada como conflito, porque a lista negra não excluía `observacao`; 1 delimitador não usado. Depois: 2 polígonos (a massa d'água e a represa), 0 conflito, 0 delimitador não usado; a via com `tipo_elemento_viario` 97 que cruza a massa d'água não a cortou.
- **`area_edificada/seccionar_linhas_com_linhas`.** O `dsgtools:lineonlineoverlayer` mudou no DSGTools 4.17.49 (2025-05-23): passou a exigir camadas de referência e a gravar o resultado em camada nova, sem editar a entrada. O que edita no lugar é o `dsgtools:overlaylineswithlinesandupdate`, e os três passos passaram a ele, com a tolerância de antes (`1e-06`) e, como referência de cada camada, as outras duas (drenagem, via, ferrovia). Antes: falha "At least one reference line layer is required". Depois, relido no banco: drenagem de 6 para 9 feições (seccionada no cruzamento com a via e com outra drenagem), ferrovia de 1 para 2, via de 18 para 29 (seccionada nos cruzamentos com drenagem, ferrovia e com ela mesma).
- **`orto/planimetria/identifica_erros_relacionamentos_espaciais_planimetria`.** A lista negra da construção da massa d'água era um item só com vírgulas, que o QGIS lê como um nome de campo: com ela, o polígono não se gravava ("Could not store attribute status_ciclo_vida") e nenhum ponto saía dentro de massa d'água. Desmembrada, e com a regra acima, as duas subestações sintéticas dentro de massa d'água foram apontadas (a da represa fechada por via 601 e a do lado de uma via 97 que não corta). A torre (`tipo` 1401) saiu dos filtros das regras espaciais, porque está fora do corte: antes 4 subestações ou torres desconectadas, depois 3, sem a torre.

## O que não é defeito do modelo

O `enforcespatialrules` falhava com "Could not load source layer for INPUT: output_<uuid> not found" na rodada 1. A causa é o projeto de teste sem CRS: com o projeto em EPSG:4674 o passo roda, nos dois estados. Com o projeto sem CRS ou em EPSG:4326 ele volta a falhar. O defeito é do DSGTools (branch `dev`, 5.4.0): `spatialRelationsHandler.setupLayer` reprojeta a camada filtrada quando o CRS dela difere do projeto, por `LayerHandler.reprojectLayer`, que chama `AlgRunner().runReprojectLayer(layer, targetEpsg, output)` sem o contexto, e a camada temporária não é achada. Fica registrado para o DSGTools; o modelo não muda.

## Pendências

- **Seccionar com as outras camadas.** O passo novo secciona cada rede nos cruzamentos com as outras duas, o que o passo da 1.4 não fazia (ele só limpava a própria camada). A drenagem passa a ser cortada em todo cruzamento com via e ferrovia. Manter assim, ou referenciar só a própria camada, é decisão do chefe; referenciar a própria camada não serve com o algoritmo de hoje, porque ele grava a entrada seccionada e depois regrava a mesma camada como referência.
