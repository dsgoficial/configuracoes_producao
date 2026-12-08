# EDGV Topo 2.0: Modelos QGIS do SAP

------------------------------------

Modelos que o SAP roda como etapa, sem workflow, na produção EDGV Topo 2.0 (modelo 1.0.0). Portados da Topo 1.4 em 2026-12-08, com a fonte no próprio .model3 da pasta `edgv_topo/1_4/modelo_sap/`, e consertados na segunda rodada.

## Modelos

| Modelo | O que faz | Classes |
|---|---|---|
| `altitude_pista_pouso.model3` | Carrega o MDE do servidor e grava a altitude da pista de pouso | infra_pista_pouso_p, infra_pista_pouso_l, infra_pista_pouso_a |
| `geom_invalida.model3` | Identifica geometria inválida e ângulo fora do limite | toda camada carregada; moldura, aux_moldura_a ou aux_moldura_area_continua_a |
| `intersec_curva_drenagem.model3` | Drenagem que cruza a mesma curva de nível mais de uma vez (saída `resultado`) ou corre sobre ela (saída `resultado_sobreposicao`) | elemnat_curva_nivel_l, elemnat_trecho_drenagem_l, moldura |
| `intersec_viario.model3` | Interseção do viário com a drenagem e a margem | infra_via_deslocamento_l, infra_ferrovia_l, elemnat_trecho_drenagem_l, delimitador_massa_dagua_l |
| `ponta_solta_drenagem.model3` | Ponta solta na drenagem | elemnat_trecho_drenagem_l, moldura |
| `spell_check.model3` | Ortografia do atributo `nome` (saída `saida_verifica_ortografia_nome`) | toda camada carregada |

## Decisões do porte da Topo 1.4

1. **Camadas e campos.** Todos os nomes citados existem na Topo 2.0 com o mesmo nome, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0. O spell check lê o campo `nome` em toda camada carregada, e o DSGTools pula, sem erro, a camada que não tem o campo: na 2.0, `centroide_area_edificada_p` e `cobter_area_edificada_a` perderam o `nome`.
2. **Credencial.** O `altitude_pista_pouso` da 1.4 trazia usuário e senha como valor padrão dos parâmetros de conexão ao servidor do MDE. O portado deixa os dois em branco, e o SAP passa a conexão na hora de rodar.
3. **Rótulos.** O `model_group` passa a `CDGV_EDGV_Topo_2_0` (na 1.4 era `Generico` ou vazio). O SAP 2.3.5 guarda o modelo pelo nome e pelo XML (`dgeo.qgis_models`), e nem ele nem o SAP_Gerente e o SAP_Operador (branch `sap3`) filtram modelo por grupo.

## Consertos da segunda rodada (2026-12-08)

1. **`intersec_curva_drenagem`** ligava a saída `OUTPUT` do `identifycountourstreamintersection` e passava o parâmetro `RUNNING_INSIDE_MODEL`, que o algoritmo do DSGTools 5.4 não tem mais. O parâmetro sai, o recorte pela moldura passa a ler `POINT_FLAGS` (a drenagem que cruza a mesma curva mais de uma vez) e um segundo recorte lê `LINE_FLAGS` (a drenagem que corre sobre a curva), exportado como `resultado_sobreposicao`. No banco de teste a versão da primeira rodada falhou no recorte, e a consertada apontou 1 cruzamento duplo e 1 sobreposição, nas duas drenagens sintéticas do caso. O cruzamento simples não é apontado, pelo desenho do algoritmo.
2. **`spell_check`** passava a saída do spell checker como `OUTPUT`, onde o algoritmo grava em `FLAGS`, e o modelo não tinha saída nenhuma: mesmo rodando, as flags se perdiam. Passa a ter o desenho de `edgv_topo/2_0/modelo_qgis/gerais/identifica_erro_ortografia_atributo_nome.model3` (`FLAGS` no dicionário e a saída `saida_verifica_ortografia_nome`), com o nome "Spell Checker" que o SAP mostra. No teste a versão da primeira rodada falhou no lote, e a consertada apontou o `nome` com erro de grafia ("Rio Grnade").

## Defeitos herdados e limites do teste

- **`altitude_pista_pouso`** não roda sem o servidor do MDE, que o SAP informa (no teste: "Incorrect parameter value for dbname", também com o projeto em EPSG:4674, o CRS do projeto que o SAP monta). Não foi exercitado.

## Pendências

- O `spell_check` agora difere de `gerais/identifica_erro_ortografia_atributo_nome.model3` só no `model_name`. Se o SAP puder carregar o geral, a cópia sai.
