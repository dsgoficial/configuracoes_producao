# EDGV Topo 2.0: Modelos QGIS Edição

------------------------------------

Modelos e workflow de edição da carta topográfica na produção EDGV Topo 2.0 (modelo 1.0.0), na linha de produção de Conjunto de Dados Geoespaciais Vetoriais. Os passos usam os algoritmos do plugin `ferramentas_edicao` (provedor `ferramentasedicao`) e do DSGTools. Portados da Topo 1.4 (`edgv_topo/1_4/workflow/edicao.workflow`) em 2026-12-08, pelo método do piloto da ferrovia, com o conserto do passo 1 na rodada 2 do mesmo dia (decisão 5).

## Classes utilizadas

- cobter_area_edificada_a, cobter_massa_dagua_a, cobter_vegetacao_a;
- constr_deposito_a e _p, constr_edificacao_a e _p, constr_extracao_mineral_a e _p, constr_ocupacao_solo_a, _l e _p;
- edicao_borda_elemento_hidrografico_l, edicao_grid_edicao_l, edicao_grid_numerico_p, edicao_identificador_trecho_rod_p, edicao_limite_especial_l, edicao_ponto_mudanca_p, edicao_simb_area_p, edicao_simb_direcao_corrente_p, edicao_simb_torre_energia_p, edicao_simb_vegetacao_p, edicao_texto_generico_l;
- elemnat_curva_nivel_l, elemnat_elemento_hidrografico_a e _p, elemnat_ponto_cotado_p, elemnat_sumidouro_vertedouro_p, elemnat_trecho_drenagem_l;
- infra_barragem_l, infra_elemento_energia_a, _l e _p, infra_elemento_infraestrutura_a e _p, infra_elemento_viario_l, infra_ferrovia_l, infra_pista_pouso_a, _l e _p, infra_via_deslocamento_l;
- llp_limite_especial_a, llp_limite_legal_l;
- aux_moldura_a, aux_moldura_area_continua_a ou moldura (a camada que o SAP carrega), na ordem em que o modelo acha a primeira com feição.

Vários passos leem a escala da variável de projeto `@productiontools_scale`, que o SAP põe no projeto.

## Arquivos

- workflow: `edgv_topo/2_0/workflow/edicao.workflow`, que embute cada modelo por cópia;
- modelos do tema: `edgv_topo/2_0/modelo_qgis/edicao/` (21); o workflow não usa modelo geral.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Gera Grid de Edição | `edicao/gera_grid.model3` | - | para | não |
| 2 | Ajusta Orientação da Curva de Nível | `edicao/ajusta_orientacao_curva_nivel.model3` | - | para | não |
| 3 | Configura Atributos de Edição (Topo) | `edicao/configura_atributos_edicao_CT.model3` | - | para | não |
| 4 | Configura Sobreposição de Limite Legal e Especial | `edicao/configura_sobreposicao_limite_legal.model3` | - | para | não |
| 5 | Define Tamanho do Texto | `edicao/define_tamanho_texto.model3` | - | para | não |
| 6 | Define Rotação de Edificação | `edicao/define_rotacao_edificacao.model3` | - | para | não |
| 7 | Define Largura de Barragem | `edicao/define_largura_barragem.model3` | - | para | sim |
| 8 | Define Largura de Elemento Viário | `edicao/define_largura_elemento_viario.model3` | - | para | sim |
| 9 | Define Rotação de Corredeira e Queda d'água | `edicao/define_rotacao_corredeira_e_queda_dagua.model3` | - | para | sim |
| 10 | Define Rotação de Sumidouro | `edicao/define_rotacao_sumidouro.model3` | - | para | sim |
| 11 | Insere Identificador de Trecho Rodoviário | `edicao/insere_identificador_trecho_rodoviario.model3` | - | para | sim |
| 12 | Insere Símbolos de Vegetação/Torre de Energia/Borda de Elemento Hidrográfico | `edicao/insere_simbolos_sem_ponto_mudanca.model3` | - | para | sim |
| 13 | Insere Ponto de Mudança | `edicao/insere_ponto_mudanca.model3` | `Flags Ponto de Mudanca` | para | sim |
| 14 | Insere Símbolos de Ocupação do Solo | `edicao/insere_simbolo_de_ocupacao_do_solo.model3` | - | para | sim |
| 15 | Insere Símbolos de Extração Mineral | `edicao/insere_simbolo_extracao_mineral.model3` | - | para | sim |
| 16 | Insere Símbolos de Elemento de Energia | `edicao/insere_simbolo_de_elemento_energia.model3` | - | para | sim |
| 17 | Insere Símbolo de Edificação | `edicao/insere_simbolo_de_edificacao.model3` | - | para | não |
| 18 | Fixa Posição dos Rótulos | `edicao/fixa_posicao_dos_rotulos.model3` | - | para | não |
| 19 | Verifica Sobreposição de Símbolos | `edicao/verifica_sobreposicao_simbolos.model3` | `flags_sobreposicao_simbologia` | para | não |
| 20 | Identifica Rótulos Fora da Moldura | `edicao/identifica_rotulos_fora_da_moldura.model3` | `flags_fora_da_moldura` | para | não |
| 21 | Identifica Sobreposição de Rótulos | `edicao/identifica_sobreposicao_rotulos.model3` | `flags_sobreposicao_rotulos` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4. Nos 21 passos ele era igual ao .model3 da pasta da 1.4.
2. **Camadas.** Toda camada citada passa 1:1, pelo mapa de classes da conversão Topo 1.4 para Topo 2.0 (`conversao_pg-edgv300topo14_pg-edgv-topo20.json`, no repositório `modelagens`); nenhum nome mudou. `moldura` é a camada do SAP e não muda.
3. **`infra_elemento_viario_p` (passo 8, definir largura de elemento viário).** A camada não existe na 2.0 nem existia na 1.4: o elemento viário é só linha nos dois modelos, e o mapa de conversão leva `infra_elemento_viario` a `infra_elemento_viario` (a linha), sem destino para o ponto. A `aux_elemento_viario_p` da 2.0 não é par: é a fila de obras de arte que a fonte externa trouxe como ponto, sem atributo de largura. O algoritmo `ferramentasedicao:bridgeandmanholewidth` também não lê mais o ponto: o commit 5a01f1b8 do `ferramentas_edicao` (2025-01-04, "remove elemento viario p de BridgeAndManholeWidth", hoje na branch `qgis4`) tirou do algoritmo as entradas `INPUT_LAYER_P`, `INPUT_FIELD_LAYER_P` e `ONLY_SELECTED_P`, e o modelo da 1.4, anterior ao commit, seguia passando as três. O porte removeu do modelo as três entradas órfãs, sem trocar nenhuma outra. O passo segue lendo a linha `infra_elemento_viario_l`; a entrada `INPUT_RAILWAY`, que o algoritmo ganhou depois do modelo, resolve pelo padrão `infra_ferrovia_l`.
4. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0`, e o workflow passa a se chamar "Edição EDGV Topo 2.0".
5. **Escala da grade (passo 1), consertada na rodada 2.** A expressão herdada da 1.4 levava 5000 a 250000 aos índices 1 a 6 do `ferramentasedicao:makegrid` e caía em 7 em qualquer outro caso, inclusive sem `@productiontools_scale` e na escala 1:2.000, e o algoritmo só conhece os índices 0 a 6: o passo parava com `KeyError: 7`. A expressão nova leva 2000 ao índice 0 e, fora das sete escalas, chama `to_int` sobre o texto do erro, e o QGIS para o passo com "Could not evaluate expression for parameter INPUT_SCALE for Gera Vetor de Grade: Cannot convert 'ERRO: a variável de projeto productiontools_scale está ausente ou fora de 2000, 5000, 10000, 25000, 50000, 100000 e 250000; defina-a nas variáveis do projeto antes de gerar a grade' to int". Falhar com mensagem, e não cair num índice válido, porque o índice válido gera em silêncio a grade de outra escala: na bancada, a forma que devolve nulo ou texto passa pela validação do parâmetro, o algoritmo lê 0 e grava a grade de 1:2.000 (4315 linhas onde a de 1:25.000 tem 80). No banco de teste: sem a variável, o modelo antigo para com `KeyError` e o novo para com a mensagem, sem gravar nada nos dois; com 25000, os dois gravam 23 linhas e 18 números, iguais; com 2000, o antigo para e o novo grava 752 linhas e 12 números.

Nenhum passo tem lista negra de atributos nem regra de atributo embutida.

## Resultado da prova no banco Topo 2.0 de teste

Os 21 passos rodaram em ordem no QGIS 4, com o DSGTools e o `ferramentas_edicao` da branch `qgis4`, com `@productiontools_scale` = 25000, contra feições sintéticas; depois o workflow da 1.4 rodou sobre a mesma carga. Os dois deram o mesmo resultado em todo passo, e o banco relido depois de cada um ficou igual campo a campo. Editaram, relido do banco: a grade (23 linhas e 18 números), o texto da curva de nível, a rotação e os atributos de edição da edificação, a posição do rótulo do rio, a largura de símbolo da ponte (vazia para 0,7, com `config_comprimento_simb` 2) e os símbolos de torre de energia (0 para 4). Com uma edificação e um ponto cotado em cima da rodovia, a verificação de sobreposição de símbolos apontou 1.

Os passos de barragem, sumidouro, identificador de trecho rodoviário, ponto de mudança, extração mineral, elemento de energia área, fixação de rótulos e rótulos fora da moldura ou sobrepostos rodaram sem erro, mas a carga sintética não tinha o caso que eles editam ou apontam.

## Pendências

- **Verificar sobreposição de símbolos** (passo 19) para com `TypeError: 'NoneType' object is not iterable` quando não há sobreposição nenhuma, no modelo portado e no da 1.4: no `ferramentas_edicao`, branch `qgis4`, o `removeOutputFeatures` de `modules/processings/verifySymbolOverlap.py` devolve `None` quando o conjunto de feições é vazio (`if nFeats == 0: return`, linha 1174 no commit d7ff8bd8, que é a ponta da `qgis4` em 2026-12-08), e o `processAlgorithm` recebe o retorno na linha 631 e o itera logo depois. É defeito do plugin, não do modelo, e fica registrado aqui sem conserto: o modelo não tem como contorná-lo, e o plugin não é deste repositório. O conserto provável é devolver o conjunto vazio nas saídas antecipadas da função.
- **Outros 14 parâmetros de escala** em 13 modelos deste workflow (configurar atributos de edição, tamanho de texto, fixar rótulos, rótulos fora da moldura e sobrepostos, identificador de trecho rodoviário, ponto de mudança, símbolos de ocupação do solo, de energia, de extração mineral, de torre e de vegetação, sobreposição de símbolos e distância mínima da rotação de edificação) usam o mesmo `if` em cadeia e, sem `@productiontools_scale`, caem em silêncio num valor fixo (3, 0 ou 50), isto é, editam na escala errada sem aviso. O conserto da decisão 5 vale para eles, mas o índice de cada algoritmo tem de ser conferido no código do `ferramentas_edicao`, e isso não entrou na rodada 2.
