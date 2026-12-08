# EDGV Topo 2.0: Modelos QGIS Topônimos da Carta Ortoimagem

------------------------------------

Modelos e workflow do DSGTools para os topônimos da carta ortoimagem na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais para Carta Ortoimagem (`lp_cdgv_orto_edgv_30topo20.json`), subfase "Extração de Topônimos". Portados da EDGV 3.0 Orto 2.5 em 2026-12-08. A carta ortoimagem sai da Topo 2.0, com o corte do produto aplicado na criação do banco de edição.

## Classes utilizadas

- aux_observacao_a;
- aux_observacao_l;
- aux_observacao_p;
- aux_revisao_a;
- aux_revisao_l;
- aux_revisao_p;
- elemnat_curva_nivel_l;
- elemnat_toponimo_fisiografico_natural_l;
- elemnat_toponimo_fisiografico_natural_p;
- llp_localidade_a;
- llp_localidade_p;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/orto/toponimos.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/orto/toponimos/` (4);
- modelos gerais da carta ortoimagem usados pelo workflow: `edgv_topo/2_0/modelo_qgis/orto/gerais/` (13), que não se editam pelo tema: o conserto que mudaria um geral vira variante na pasta do tema.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `orto/gerais/manipulacao_preliminar_geometria.model3` | - | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | - | para | não |
| 3 | Unir linhas com o mesmo conjunto de atributos | `orto/gerais/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | Identificar linhas entrelaçadas | `orto/toponimos/identifica_toponimos_fisiograficos_naturais_l_entrelacados.model3` | `flags_linhas_entrelacadas` | para | não |
| 5 | Limpeza suave das linhas | `orto/gerais/limpeza_suave_linhas.model3` | - | para | sim |
| 6 | Identifica problemas de construção entre geometrias | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 7 | Corrige compartilhamento de vértices entre camadas | `orto/gerais/corrige_compartilhamento_de_vertices.model3` | - | para | não |
| 8 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | - | para | não |
| 9 | Limpeza completa das linhas | `orto/gerais/limpeza_completa_linhas.model3` | `saida_clean_flags` | para | sim |
| 10 | Identifica problemas de construção entre geometrias pós limpeza completa | `orto/gerais/identifica_problemas_construcao_entre_geometrias.model3` | `flags_a`, `flags_l`, `flags_p` | para | não |
| 11 | Simplificação de Douglas-Peucker | `orto/gerais/simplificacao_linhas.model3` | `flags_simplificacao` | para | sim |
| 12 | Identificar geometrias inválidas e ângulos pequenos entre camadas pós Douglas-Peucker | `orto/gerais/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | - | para | não |
| 13 | Identificar geometrias com densidade incorreta de vértices | `orto/toponimos/identifica_geometrias_com_densidade_incorreta_de_vertices.model3` | `flag_densidade_incorreta_vertices` | para | não |
| 14 | Identificar undershoot com moldura e conexão de linhas | `orto/gerais/identifica_undershoot_moldura_conexao_linhas.model3` | `flags_undershoot_l` | para | não |
| 15 | Identificar Z | `orto/gerais/identifica_z.model3` | `flag_z` | para | não |
| 16 | Identificar overlaps dentro da mesma camada | `orto/gerais/identifica_overlaps_linhas.model3` | `flags_overlaps_l` | para | não |
| 17 | Identificar toponimos linha com mesmo conjunto de atributos | `orto/gerais/identificar_linhas_nao_unidas_com_mesmo_atributo.model3` | `flag_linhas_nao_mergeadas` | para | não |
| 18 | Identificar erros de ortografia no atributo nome | `orto/gerais/identifica_erro_ortografia_atributo_nome.model3` | - | para | sim |
| 19 | Identificar erros de atributação | `orto/toponimos/identifica_erros_atributacao.model3` | - | para | sim |
| 20 | Identificar erros de relacionamentos espaciais | `orto/toponimos/identifica_erros_relacionamentos_espaciais_toponimos.model3` | `flags_p`, `flags_l` | para | não |

## Decisões do porte da Orto 2.5

1. **Fonte de cada passo.** O XML embutido no workflow da Orto 2.5 (`edgv_orto/2_5/workflow/toponimos_cdgv_orto_25.workflow`), que é o que roda na produção. Em 7 passos o .model3 da pasta da Orto 2.5 diferia do embutido.
2. **Camadas.** Não há mapa oficial Orto 2.5 para Topo 2.0 em modelagens. A tradução encadeia dois mapas oficiais: `conversao_modelagens/arquivos_mapeamento/conversao_pg-edgv-300topo14_pg-edgv-300orto25.json`, lido ao contrário, e `edgv_300_topo/2_0/conversao/conversao_pg-edgv300topo14_pg-edgv-topo20.json`; depois confere o corte do produto em `edgv_300_topo/2_0/conversao/conversao_pg-edgv-topo20_pg-edgv-topo20-carta-orto.json`. Toda camada da Orto 2.5 que o workflow cita passa com o mesmo nome. Nenhuma camada fora do corte. Os passos citam `llp_localidade_p` e os topônimos fisiográficos; `llp_aglomerado_rural_p` e `llp_nome_local_p` da Orto 2.5 só aparecem no .model3 defasado da pasta `toponimos/` da Orto 2.5, não no passo embutido, e na Topo 2.0 viram `llp_localidade_p` (tipos 5 a 8), que o corte mantém.
3. **Lista negra de atributos.** Saem `operador_criacao`, `data_criacao`, `operador_atualizacao` e `data_atualizacao`, que deixaram o modelo na revisão 0.19.0, e `carta_simbolizacao`, `simbolizar_carta_mini`, `rotular_carta_mini` e `geometry_error`, que não existem na Topo 2.0, além das duplicatas. Entram as colunas da extensão que não são chave da feição (`geocodigo`, `fontes`, `status_ciclo_vida`, `validacao`, `confirmacao_geometria`, `confirmacao_atributos`, `acuracia_planimetrica`, `acuracia_altimetrica`, `data_confirmacao` e `escala_minima_derivacao`) e, onde a lista já ignorava a edição (`texto_edicao`), os atributos de edição da 2.0 (`ancora_horizontal`, `ancora_vertical`, `config_comprimento_simb`, `exibir_lado_simbologia`, `exibir_linha_rotulo`, `exibir_ponta_simbologia`, `exibir_rotulo_aproximado`, `largura_simbologia`, `ordem_simbologia`, `posicao_rotulo`, `rank_zoom`, `simb_ponto` e `suprimir_simbologia`).
4. **Regras de atributo** embutidas em TEXT e RULEDATA: o texto de `edgv_topo/2_0/regra_atributacao/orto/toponimos.json` no commit do porte (6 regras). Quando o arquivo mudar, regere o workflow. Na Orto 2.5 o workflow embutia 179 regras que não são as do tema: 172 delas estão no `regras_300_topo.json` da Topo 1.3 (legado).
5. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0_Orto`, para os modelos da carta ortoimagem não se misturarem aos da carta topográfica na caixa de ferramentas. O workflow passa a se chamar "{DISPLAY}".
6. **Gerais e variantes.** O modelo que mora em `gerais/` na Orto 2.5 vai para `orto/gerais/` na variante portada comum a dois ou mais temas; a variante que só este tema usa fica na pasta do tema. A sincronia procura primeiro a pasta do tema e depois `orto/gerais/`: um nome que o tema usa como geral não existe na pasta do tema, e a variante desse nome leva o sufixo do tema.

## Rodada 2 (2026-12-08): consertos e alinhamento ao motor de topologia

- Nenhum conserto neste tema.

## Pendências

- Nenhuma própria do tema.

## Limites do teste fora da interface (não são defeito do porte)

- **GRASS.** Limpeza suave, limpeza completa e simplificação usam o GRASS, que o runner fora da interface não tem configurado; não rodaram no teste, como não roda nenhum modelo que chama o GRASS nesse ambiente.
- **Unicode inválido.** A manipulação preliminar de geometrias pede o canvas do QGIS no passo de unicode e falha fora da interface, como na Topo 1.4; antes de falhar, o runner grava o que os passos anteriores do modelo já editaram (remoção de feição duplicada). A variante de hidrografia não tem o passo de unicode e rodou.
- **Snap hierárquico.** Falha fora da interface com "A field with the same name (featid) already exists", defeito que já existia na 1.4 (no teste da rodada 1 falhou em via de deslocamento e em hidrografia; na ferrovia rodava porque a referência era a via, ausente do projeto, e com a ferrovia como referência falha igual).
- **CRS do projeto.** Na rodada 2 os seis workflows e os modelos do SAP rodaram de novo com o projeto em EPSG:4674, o CRS do projeto que o SAP monta. Nenhuma falha mudou de classe: as de GRASS, unicode, snap hierárquico, direcionamento da drenagem e geometria inválida do dado de teste seguem iguais, e nenhum passo falhou por camada que não carrega ou por reprojeção.
- A conferência desses passos fica para o operador, no QGIS com a interface.
