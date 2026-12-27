"""Valida as linhas distribuídas sem precisar do banco do SAP."""

import json
import unittest
from graphlib import TopologicalSorter
from pathlib import Path


class LinhasSAP(unittest.TestCase):
    def test_linhas_oficiais(self):
        raiz = Path(__file__).resolve().parents[1]
        arquivos = sorted(raiz.glob("*/*/linha_producao/*.json"))
        self.assertTrue(arquivos)
        for arquivo in arquivos:
            with self.subTest(arquivo=arquivo.name):
                self.conferir(json.loads(arquivo.read_bytes()))

    def conferir(self, linha):
        self.assertIn("versao", linha)
        self.assertNotIn("versão", linha)
        fases = linha["fases"]
        self.assertEqual([f["ordem"] for f in fases], list(range(1, len(fases) + 1)))
        nomes = [s["nome"] for f in fases for s in f["subfases"]]
        self.assertEqual(len(nomes), len(set(nomes)))
        camadas = linha["propriedades_camadas"]
        chaves = {(c["subfase"], c["schema"], c["camada"]) for c in camadas}
        self.assertEqual(len(chaves), len(camadas))
        self.assertTrue(all(c["subfase"] in nomes for c in camadas))
        executaveis = {c["subfase"] for c in camadas if not c["camada_apontamento"]}
        anteriores = {nome: set() for nome in nomes}
        for fase in fases:
            self.assertNotEqual(fase["tipo_fase_id"], 16)
            if fase["tipo_fase_id"] != 5:
                for subfase in fase["subfases"]:
                    self.assertIn(subfase["nome"], executaveis)
            for regra in fase.get("pre_requisito_subfase", []):
                antes, depois = regra["subfase_anterior"], regra["subfase_posterior"]
                self.assertIn(antes, nomes)
                self.assertIn(depois, nomes)
                self.assertNotEqual(antes, depois)
                if regra["tipo_pre_requisito_id"] == 1:
                    anteriores[depois].add(antes)
        tuple(TopologicalSorter(anteriores).static_order())
        for fase in fases:
            if fase["tipo_fase_id"] == 3:
                inicio = min(fase["subfases"], key=lambda s: s["ordem"])
                self.assertIn("Verificação Final", anteriores[inicio["nome"]])


if __name__ == "__main__":
    unittest.main()
