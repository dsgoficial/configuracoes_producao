# EDGV Topo 2.0: Preparo da Vegetação

------------------------------------

Modelos, workflow e estilos do DSGTools para o preparo automático da vegetação a partir de raster de classificação (MapBiomas ou Sentinel) na produção EDGV Topo 2.0 (modelo 1.0.0), na escala 1:50.000. Portados da Topo 1.4 em 2026-12-08, no porte dos modelos para a Topo 2.0.

## Arquivos

- workflow: `edgv_topo/2_0/preparo_veg/workflow/Preparo_Veg_Automatica_50k.workflow`, que embute cada modelo por cópia;
- modelos do raster, rodados antes do workflow: `models/01-Clipa_Area`, `02-Trata_Raster` e `03-Extrai_Poligonos`, iguais aos da 1.4 salvo o `model_group`;
- modelos do workflow: `models/04-Corrige_Vertices_Linhas_e_Delimitadores`, `05-dangles` e `06-fechar_poligonos`, e as quatro variantes dos modelos gerais que o workflow embute (`manipulacao_preliminar_geometria`, `identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas`, `unir_linhas_com_mesmo_conjunto_de_atributos`, `limpeza_suave_linhas`), que na 1.4 só existiam embutidas. Só `limpeza_suave_linhas` é igual ao de `edgv_topo/2_0/modelo_qgis/gerais/`;
- `estilos/` (4 .qml) e `mapbiomas_to_edgv_topo.json`, copiados da 1.4 byte a byte: todo código de destino do mapeamento existe no domínio `tipo` da vegetação da 2.0, com o mesmo nome.

Editou um modelo no QGIS? O passo embutido no workflow não muda sozinho: regere o workflow para que cada passo seja igual, byte a byte, ao .model3 da pasta.

## Ordem dos processos do workflow

| # | Passo | Modelo | Camadas de flag | Ao levantar flag | Pausa depois |
|---|---|---|---|---|---|
| 1 | Manipulação preliminar de geometrias | `models/manipulacao_preliminar_geometria.model3` | - | para | não |
| 2 | Identifica geometrias inválidas (com correção) e ângulos pequenos | `models/identifica_e_corrige_geometria_invalida_identifica_angulos_pequenos_identifica_angulos_pequenos_entre_camadas.model3` | `flags_geometrias_invalidas` | para | não |
| 3 | Unir linhas com mesmo conjunto de atributos | `models/unir_linhas_com_mesmo_conjunto_de_atributos.model3` | - | para | não |
| 4 | Limpeza Suave das Linhas | `models/limpeza_suave_linhas.model3` | - | para | sim |
| 5 | Corrige Conectividade Linhas e Delimitadores | `models/04-Corrige_Vertices_Linhas_e_Delimitadores.model3` | - | para | sim |
| 6 | Identifica Pontas Soltas Delimitadores | `models/05-dangles.model3` | `dangles` | para | não |
| 7 | Fechar Poligonos de Vegetacao | `models/06-fechar_poligonos.model3` | `flag_poligono`, `flags_geometria_invalida` | para | não |

## Decisões do porte da Topo 1.4

1. **Fonte de cada passo.** O XML embutido no workflow da 1.4. O `05-dangles` da pasta da 1.4 difere do embutido, e valeu o embutido.
2. **Camadas.** `edicao_area_sem_dados_a` vira `llp_area_sem_dados_a`, pelo mapa de classes Topo 1.3 para Topo 1.4 encadeado ao da conversão Topo 1.4 para Topo 2.0. As demais passam 1:1 pelo mapa da conversão Topo 1.4 para Topo 2.0, e `moldura` é a camada do SAP.
3. **Lista negra de atributos.** A mesma regra da área edificada e da vegetação: saem as quatro colunas de autoria e os campos que não existem na 2.0, e entram as dez colunas da extensão que não são chave da feição. O campo `DN`, que o `gdal:polygonize` cria no `03-Extrai_Poligonos`, não é coluna da EDGV e não mudou.
4. **Rótulos.** `model_group` passa a `CDGV_EDGV_Topo_2_0` (na 1.4 os modelos do raster estavam em `Processa_VEG` ou sem grupo), e o workflow passa a se chamar "Preparo_Veg_Automatica_50k EDGV Topo 2.0".

## Arquivos FME da 1.4 (não portados)

Os quatro `.fmw` de `edgv_topo/1_4/preparo_veg/fme/` ficaram fora do porte, por serem de outro formato. O `desconstroi_poligonos.fmw` lê e grava as tabelas de moldura, centroide de vegetação, cobertura de área edificada e de massa d'água, os delimitadores de área edificada, área sem dados, massa d'água e vegetação, o polígono de área sem dados, drenagem, barragem, ferrovia, vala e via de deslocamento, e usa as colunas de autoria, que não existem na 2.0. Os três `generaliza_poligonos_*` usam só `DN`, `tipo`, `mi`, `inom` e a moldura, e a variante com recorte por MI também usa as colunas de autoria. Antes de rodar algum deles num banco Topo 2.0, os nomes de tabela e de coluna precisam do mesmo porte.

## Decisões da segunda rodada

1. **`06-fechar_poligonos` alinhado ao `topo20.regras`** (repositório `1cgeo/dsg_topology`, branch `main`, commit d32566f, `nucleo/regras/topo20.regras`), linhas 92 a 106. Entram como linhas a mobilidade urbana, a delimitação física e o delimitador de área sem dados; o delimitador de vegetação, os de massa d'água e de área edificada, a drenagem, a vala, a ferrovia, a barragem e a via já estavam. A moldura já era procurada primeiro em `aux_moldura_area_continua_a` (linha 22), e as máscaras já eram as da regra (`llp_area_sem_dados_a`, `cobter_massa_dagua_a`, `cobter_area_edificada_a`, linhas 104 a 106). O delimitador de área sem dados entrou porque o DSGTools descarta a face dentro da máscara, mas não usa a borda dela como linha, ao contrário do motor (linhas 7 a 9).

## Resultado no banco de teste

Num banco Topo 2.0 vazio com feições sintéticas de cada caso, os mesmos dados recarregados a cada rodada, o arquivo da primeira rodada (A) contra o atual (B): A construiu 2 vegetações e apontou conflito de atributo onde a mobilidade urbana e a delimitação física separam tipos diferentes; B construiu 6, sem conflito.

## Lacunas: o que o DSGTools não expressa

- **Linha obrigatória além do delimitador.** Só o delimitador de vegetação é conferido como delimitador não utilizado. `delimitador_massa_dagua_l` e `delimitador_area_edificada_l`, obrigatórios nas linhas 95 e 102, entram como linhas comuns.
- **Máscara construída na hora.** O motor usa a massa d'água, a área sem dados e a área edificada que ele mesmo constrói antes; aqui a máscara é a camada gravada.

## Passos com GRASS: reclassificados na segunda rodada

`limpeza_suave_linhas` e o `03-Extrai_Poligonos` usam GRASS. Na primeira rodada falharam com "GRASS GIS folder is not configured", e a falha era do executor de teste, não do modelo: o Python do QGIS sem interface (`python-qgis.bat`) não carrega o ambiente do GRASS, que o `qgis.bat` da instalação carrega (`apps/grass/grass84/etc/env.bat`, que define `GISBASE`). Com esse ambiente, `limpeza_suave_linhas` rodou no banco de teste e partiu as linhas nas interseções. O `03-Extrai_Poligonos` roda antes do workflow, sobre o raster, e não foi testado. O CRS do projeto (EPSG:4674, o do projeto que o SAP monta) não mudou nenhum passo deste workflow: os que falham sem ele falham igual com ele, pelo mesmo motivo.

## Defeitos que o porte não corrige

- **`04-Corrige_Vertices_Linhas_e_Delimitadores`** falha nos dois (1.4 e 2.0) com "This mode applies when the input and reference layer are the same", com o projeto com e sem CRS. O modelo só passa a lista de camadas ao ajuste de conectividade de linhas do DSGTools (`topologicalLineConnectivityAdjustmentAlgorithm`), e é o próprio algoritmo que chama o `qgis:snapgeometries` com a mesma camada como entrada e referência, no modo que o QGIS 4 recusa (`algRunner.py`, `runSnapGeometriesToLayer`, branch `dev` do DSGTools). O conserto é no plugin, não no modelo.
