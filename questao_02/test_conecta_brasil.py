import unittest
import json

from pathlib import Path
from tempfile import TemporaryDirectory

from union_find import UnionFind
from grafo import Grafo
from kruskal import Kruskal
from conecta_brasil import ConectaBrasil


class TestUnionFind(unittest.TestCase):

    def test_estado_inicial(self):
        uf = UnionFind(5)

        self.assertEqual(uf.quantidade_componentes(), 5)
        self.assertFalse(uf.conectados(1, 2))

    def test_uniao(self):
        uf = UnionFind(5)

        self.assertTrue(uf.union(1, 2))
        self.assertTrue(uf.conectados(1, 2))
        self.assertEqual(uf.quantidade_componentes(), 4)

    def test_uniao_repetida(self):
        uf = UnionFind(3)

        uf.union(1, 2)

        self.assertFalse(uf.union(1, 2))
        self.assertEqual(uf.quantidade_componentes(), 2)

    def test_tamanho_componente(self):
        uf = UnionFind(5)

        uf.union(1, 2)
        uf.union(2, 3)

        self.assertEqual(uf.tamanho_componente(1), 3)

    def test_vertice_invalido(self):
        uf = UnionFind(5)

        with self.assertRaises(ValueError):
            uf.find(6)


class TestGrafo(unittest.TestCase):

    def test_adicionar_arestas(self):
        grafo = Grafo(3)

        grafo.adicionar_aresta(1, 2, 10)
        grafo.adicionar_aresta(2, 3, 20)

        self.assertEqual(grafo.quantidade_arestas(), 2)
        self.assertEqual(grafo.custo_total, 30)

    def test_custo_invalido(self):
        grafo = Grafo(3)

        with self.assertRaises(ValueError):
            grafo.adicionar_aresta(1, 2, -5)

    def test_vertice_invalido(self):
        grafo = Grafo(3)

        with self.assertRaises(ValueError):
            grafo.adicionar_aresta(1, 4, 10)


class TestKruskal(unittest.TestCase):

    def test_rede_conectada(self):
        grafo = Grafo(3)

        grafo.adicionar_aresta(1, 2, 10)
        grafo.adicionar_aresta(2, 3, 20)
        grafo.adicionar_aresta(1, 3, 50)

        kruskal = Kruskal(grafo)
        kruskal.executar()

        self.assertTrue(kruskal.rede_conectada())
        self.assertEqual(kruskal.custo_minimo, 30)
        self.assertEqual(len(kruskal.arestas_selecionadas), 2)
        self.assertEqual(kruskal.arestas_descartadas, 1)

    # Confere o resultado quando as conexões disponíveis deixam grupos separados.
    def test_rede_desconectada(self):
        grafo = Grafo(4)

        grafo.adicionar_aresta(1, 2, 10)
        grafo.adicionar_aresta(3, 4, 20)

        kruskal = Kruskal(grafo)
        kruskal.executar()

        self.assertFalse(kruskal.rede_conectada())
        self.assertEqual(kruskal.custo_minimo, 30)
        self.assertEqual(kruskal.obter_componentes(), [[1, 2], [3, 4]])

        self.assertTrue(kruskal.consultar_conectividade(1, 2))
        self.assertFalse(kruskal.consultar_conectividade(1, 4))

    def test_arestas_duplicadas(self):
        grafo = Grafo(3)

        grafo.adicionar_aresta(1, 2, 50)
        grafo.adicionar_aresta(1, 2, 10)
        grafo.adicionar_aresta(2, 3, 20)

        kruskal = Kruskal(grafo)
        kruskal.executar()

        self.assertEqual(kruskal.custo_minimo, 30)
        self.assertEqual(len(kruskal.arestas_selecionadas), 2)

    def test_autolacos(self):
        grafo = Grafo(3)

        grafo.adicionar_aresta(1, 1, 1)
        grafo.adicionar_aresta(1, 2, 10)
        grafo.adicionar_aresta(2, 3, 20)

        kruskal = Kruskal(grafo)
        kruskal.executar()

        self.assertEqual(kruskal.custo_minimo, 30)
        self.assertEqual(kruskal.arestas_descartadas, 1)

    def test_custos_iguais(self):
        grafo = Grafo(3)

        grafo.adicionar_aresta(1, 2, 10)
        grafo.adicionar_aresta(2, 3, 10)
        grafo.adicionar_aresta(1, 3, 10)

        kruskal = Kruskal(grafo)
        kruskal.executar()

        self.assertTrue(kruskal.rede_conectada())
        self.assertEqual(kruskal.custo_minimo, 20)
        self.assertEqual(len(kruskal.arestas_selecionadas), 2)

    def test_vertice_isolado(self):
        grafo = Grafo(3)

        grafo.adicionar_aresta(1, 2, 10)

        kruskal = Kruskal(grafo)
        kruskal.executar()

        self.assertFalse(kruskal.rede_conectada())
        self.assertEqual(kruskal.obter_componentes(), [[1, 2], [3]])

    def test_registro_decisoes(self):
        grafo = Grafo(3)

        grafo.adicionar_aresta(1, 2, 10)
        grafo.adicionar_aresta(2, 3, 20)

        kruskal = Kruskal(grafo)
        kruskal.executar()

        self.assertEqual(len(kruskal.decisoes), 2)
        self.assertEqual(kruskal.decisoes[0]["grupos_restantes"], 2)
        self.assertEqual(kruskal.decisoes[1]["grupos_restantes"], 1)
        self.assertEqual(kruskal.decisoes[1]["custo_acumulado"], 30)


class TestConectaBrasil(unittest.TestCase):

    def test_integracao(self):
        with TemporaryDirectory() as pasta:
            pasta = Path(pasta)

            rede = pasta / "rede.txt"

            rede.write_text(
                "3 3\n"
                "1 2 10\n"
                "2 3 20\n"
                "1 3 50\n",
                encoding="utf-8"
            )

            conecta = ConectaBrasil()
            metricas = conecta.executar(rede)

            self.assertEqual(metricas["custo_minimo"], 30)
            self.assertEqual(metricas["economia"], 50)
            self.assertAlmostEqual(
                metricas["percentual_economia"], 62.5
            )

            resultados = pasta / "resultados"

            conecta.gerar_relatorios(resultados)

            self.assertTrue(
                (resultados / "relatorio.json").exists()
            )

            self.assertTrue(
                (resultados / "decisoes.csv").exists()
            )

            self.assertTrue(
                (resultados / "componentes.json").exists()
            )

            historico = resultados / "historico.txt"
            self.assertTrue(historico.exists())

            self.assertEqual(
                historico.read_text(encoding="utf-8"),
                "Conexão: 1 - 2\n"
                "Custo: 10\n"
                "Grupos independentes restantes: 2\n\n"
                "Conexão: 2 - 3\n"
                "Custo: 20\n"
                "Grupos independentes restantes: 1\n\n"
            )

            with (resultados / "relatorio.json").open(
                encoding="utf-8"
            ) as arquivo:
                dados = json.load(arquivo)

            self.assertEqual(dados["custo_minimo"], 30)


if __name__ == "__main__":
    unittest.main()