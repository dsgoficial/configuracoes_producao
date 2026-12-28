# configuracoes_producao

Configurações utilizadas na linha de produção nas OMDS/DSG

Aqui estão disponibilizados as seguintes configurações:
* Menus
* Estilos
* Regras de atributação
* Modelos
* Workflows
* Linhas de produção do SAP

## Linhas de produção do SAP

Os arquivos em `linha_producao` pressupõem que os insumos já estejam organizados na base contínua. A primeira fase do CDGV é Extração. Nas cartas topográficas e ortoimagens, a primeira fase é Edição. O SAP prepara a base durante a configuração do lote, sem atribuir uma tarefa de Preparo ao operador.

Os cadastros que ainda incluem Preparo (tipo de fase 16) continuam válidos. Nos lotes novos o SAP ignora essa fase. Se o lote já contém etapas ou unidades de trabalho de Preparo, ele conserva o fluxo anterior.

Na extração de CDGV, a primeira validação espera a Verificação Final da área. O gerente libera e integra o lote inteiro. Depois da integração, o SAP gera os ZIPs e os carrega no Acervo. O gerente libera as cartas vinculadas por MI, quando quiser. A entrega das cartas depende da aprovação do chefe. Nenhuma dessas operações cria uma etapa de Disseminação.

Para conferir os vínculos de todas as linhas sem consultar o banco, execute `python .dev/test_linhas_sap.py` com Python 3.9 ou superior.
