"""Prova dos modelos de transporte da Topo, sem janela e sem banco.

    python-qgis.bat prova_transportes.py <pasta com o pacote DsgTools> <pasta de perfil a criar>

Planta casos em camadas de memória, roda os modelos deste repositório no QGIS e compara o que cada
um acusou com o esperado. Sai com 1 se algum caso falha.
"""
import json
import os
import re
import sys
import types
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from qgis.core import (  # noqa: E402
    QgsApplication,
    QgsFeature,
    QgsGeometry,
    QgsProcessingContext,
    QgsProcessingFeedback,
    QgsProcessingModelAlgorithm,
    QgsProject,
    QgsVectorLayer,
    QgsXmlUtils,
)
from qgis.PyQt.QtXml import QDomDocument  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent / "edgv_topo"
VIA, FERROVIA, MOBILIDADE, RIO = "infra_via_deslocamento_l", "infra_ferrovia_l", "infra_mobilidade_urbana_l", "elemnat_trecho_drenagem_l"
LINHAS = [VIA, FERROVIA, MOBILIDADE, RIO, "infra_travessia_hidroviaria_l", "infra_elemento_viario_l", "infra_barragem_l"]
RETA, CRUZA, LONGE = [(1, 5), (5, 5), (9, 5)], [(5, 1), (5, 5), (5, 9)], [(1, 9.5), (9, 9.5)]
PONTE, GALERIA = {"tipo_elemento_viario": 203}, {"em_galeria_bueiro": 1}

INTERSECCAO = "interseccao/verifica_interseccoes"
REGRAS = "via_deslocamento/identifica_erros_relacionamentos_espaciais_transportes"
# Modelo, caso, o que há nele, e o texto que tem de sair em cada achado (nenhum, se vazio).
CASOS = [
    (INTERSECCAO, "ferrovia cruza rio sem obra", [(VIA, {}, LONGE), (FERROVIA, {}, RETA), (RIO, {}, CRUZA)], ["ferrovia"]),
    (INTERSECCAO, "ferrovia com ponte sobre o rio", [(VIA, {}, LONGE), (FERROVIA, PONTE, RETA), (RIO, {}, CRUZA)], []),
    (INTERSECCAO, "ferrovia sobre rio em galeria", [(VIA, {}, LONGE), (FERROVIA, {}, RETA), (RIO, GALERIA, CRUZA)], []),
    (INTERSECCAO, "via cruza rio sem obra, e não há ferrovia", [(VIA, {}, RETA), (RIO, {}, CRUZA)], ["via"]),
    (REGRAS, "via igual à ferrovia", [(VIA, {}, RETA), (FERROVIA, {}, RETA)], [f"toda em cima de {FERROVIA}"]),
    (REGRAS, "via mais curta, em cima da ferrovia", [(VIA, {}, RETA[:2]), (FERROVIA, {}, RETA)], [f"toda em cima de {FERROVIA}"]),
    (REGRAS, "via igual à mobilidade urbana", [(VIA, {}, RETA), (MOBILIDADE, {}, RETA)], [f"toda em cima de {MOBILIDADE}"]),
    (REGRAS, "via em parte sobre a ferrovia", [(VIA, {}, [*RETA[:2], (5, 9)]), (FERROVIA, {}, RETA)], ["Sobreposição inválida"]),
    (REGRAS, "via cruza a ferrovia e acaba na mobilidade", [(VIA, {}, CRUZA), (FERROVIA, {}, RETA), (MOBILIDADE, {}, [(1, 9), (5, 9), (9, 9)])], []),
]


def camada(nome, coisas, tipo="MultiLineString"):
    c = QgsVectorLayer(f"{tipo}?crs=EPSG:4674&field=tipo_elemento_viario:integer&field=em_galeria_bueiro:integer", nome, "memory")
    for attrs, pontos in coisas:
        f = QgsFeature(c.fields())
        v = ", ".join(f"{-51 + x / 1000} {-30 + y / 1000}" for x, y in pontos)
        f.setGeometry(QgsGeometry.fromWkt(f"MULTIPOLYGON((({v})))" if tipo == "MultiPolygon" else f"MULTILINESTRING(({v}))"))
        f["tipo_elemento_viario"], f["em_galeria_bueiro"] = attrs.get("tipo_elemento_viario", 97), attrs.get("em_galeria_bueiro", 2)
        c.dataProvider().addFeatures([f])
    return c


def nome(texto):
    return re.search(r'<Option[^>]*name="model_name"[^>]*>', texto)[0]


def copias(versao, modelo):
    """O modelo da pasta e cada passo de workflow que o embute."""
    texto = (RAIZ / versao / "modelo_qgis" / f"{modelo}.model3").read_text(encoding="utf-8")
    yield "arquivo", texto
    for w in sorted((RAIZ / versao / "workflow").glob("*.workflow")):
        for i, passo in enumerate(json.loads(w.read_text(encoding="utf-8"))["workflowItemList"], 1):
            if nome(passo["source"]["data"]) == nome(texto):
                yield f"{w.name}, passo {i}", passo["source"]["data"]


def roda(processing, texto, coisas):
    proj = QgsProject.instance()
    proj.removeAllMapLayers()
    for n in LINHAS:
        proj.addMapLayer(camada(n, [c[1:] for c in coisas if c[0] == n]))
    proj.addMapLayer(camada("aux_moldura_a", [({}, [(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)])], "MultiPolygon"))
    xml, modelo = QDomDocument(), QgsProcessingModelAlgorithm()
    xml.setContent(texto)
    assert modelo.loadVariant(QgsXmlUtils.readVariant(xml.documentElement()))
    modelo.initAlgorithm()
    ctx = QgsProcessingContext()
    ctx.setProject(proj)
    saidas = {p.name(): "memory:" for p in modelo.destinationParameterDefinitions()}
    r = processing.run(modelo, saidas, context=ctx, feedback=QgsProcessingFeedback(False))
    camadas = [ctx.getMapLayer(r[k]) if isinstance(r[k], str) else r[k] for k in saidas if r.get(k)]
    return [str(f["reason"]) for c in camadas for f in c.getFeatures()]


def main(pacote, perfil):
    app = QgsApplication([], False, perfil)
    app.initQgis()
    sys.path[:0] = [str(Path(QgsApplication.pkgDataPath()) / "python" / "plugins"), pacote]
    # O pacote entra sem o __init__, que abre a interface do plugin.
    sys.modules["DsgTools"] = types.ModuleType("DsgTools")
    sys.modules["DsgTools"].__path__ = [str(Path(pacote) / "DsgTools")]
    import processing
    from DsgTools.core.DSGToolsProcessingAlgs.dsgtoolsProcessingAlgorithmProvider import DSGToolsProcessingAlgorithmProvider
    from processing.core.Processing import Processing

    Processing.initialize()
    dsg = DSGToolsProcessingAlgorithmProvider()
    QgsApplication.processingRegistry().addProvider(dsg)
    falhas = 0
    for versao in ("1_4", "2_0"):
        for modelo, caso, coisas, espera in CASOS:
            for onde, texto in copias(versao, modelo):
                saiu = roda(processing, texto, coisas)
                bom = len(saiu) == len(espera) and all(e in s for e, s in zip(espera, sorted(saiu)))
                falhas += not bom
                print("passa " if bom else "FALHA ", versao, "|", caso, "|", onde, "" if bom else saiu)
    print(falhas, "falhas")
    sys.stdout.flush()
    os._exit(1 if falhas else 0)


main(*sys.argv[1:])
