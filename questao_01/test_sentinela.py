import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from bloom_filter import BloomFilter
from repositorio import Repositorio
from sentinela import Sentinela


class TestBloomFilter(unittest.TestCase):

    def test_insercao_e_consulta(self):
        bloom = BloomFilter(1000, 0.01)

        bloom.inserir("USR-001")

        self.assertTrue(bloom.consultar("USR-001"))

    def test_filtro_vazio(self):
        bloom = BloomFilter(1000, 0.01)

        self.assertFalse(bloom.consultar("USR-001"))

    def test_ausencia_de_falsos_negativos(self):
        bloom = BloomFilter(10000, 0.01)

        for i in range(10000):
            bloom.inserir(f"USR-{i}")

        for i in range(10000):
            self.assertTrue(bloom.consultar(f"USR-{i}"))

    def test_capacidade_invalida(self):
        with self.assertRaises(ValueError):
            BloomFilter(0, 0.01)

    def test_taxa_invalida(self):
        with self.assertRaises(ValueError):
            BloomFilter(1000, 1.5)

    def test_dimensionamento_memoria(self):
        bloom_a = BloomFilter(1000, 0.05)
        bloom_b = BloomFilter(1000, 0.01)
        bloom_c = BloomFilter(1000, 0.001)

        self.assertLess(
            bloom_a.memoria_bytes(),
            bloom_b.memoria_bytes()
        )

        self.assertLess(
            bloom_b.memoria_bytes(),
            bloom_c.memoria_bytes()
        )


class TestRepositorio(unittest.TestCase):

    def test_verificacao_definitiva(self):
        with TemporaryDirectory() as pasta:
            repositorio = Repositorio(
                str(Path(pasta) / "teste.db")
            )

            try:
                repositorio.inserir_lote([
                    "USR-001",
                    "USR-002"
                ])

                self.assertTrue(
                    repositorio.consultar("USR-001")
                )

                self.assertFalse(
                    repositorio.consultar("USR-999")
                )

                self.assertEqual(
                    repositorio.quantidade_registros(), 2
                )

            finally:
                repositorio.fechar()


class TestSentinela(unittest.TestCase):

    def test_integracao(self):
        with TemporaryDirectory() as pasta:
            pasta = Path(pasta)

            historico = pasta / "historico.txt"

            historico.write_text(
                "USR-001\nUSR-002\nUSR-003\n",
                encoding="utf-8"
            )

            sentinela = Sentinela(
                1000,
                0.01,
                str(pasta / "teste.db")
            )

            try:
                sentinela.carregar_historico(historico)

                classificacao, verificacao = sentinela.consultar(
                    "USR-001"
                )

                self.assertEqual(
                    classificacao,
                    "POSSIVELMENTE_CONHECIDO"
                )

                self.assertEqual(verificacao, "ENCONTRADO")

                _, verificacao = sentinela.consultar("USR-999")

                self.assertIn(
                    verificacao,
                    ["DISPENSADA", "NÃO_ENCONTRADO"]
                )

                self.assertEqual(
                    sentinela.relatorio.metricas["total_consultas"],
                    2
                )

            finally:
                sentinela.fechar()


if __name__ == "__main__":
    unittest.main()