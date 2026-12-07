import time
import sys
from pathlib import Path

from bloom_filter import BloomFilter
from repositorio import Repositorio
from relatorio import Relatorio


class Sentinela:

    def __init__(self, capacidade, taxa_erro, banco):
        self.bloom = BloomFilter(capacidade, taxa_erro)
        self.repositorio = Repositorio(banco)
        self.relatorio = Relatorio()

    def carregar_historico(self, caminho):
        inicio = time.perf_counter()
        lote = []
        total = 0

        self.repositorio.limpar()
        self.bloom = BloomFilter(
            self.bloom.capacidade,
            self.bloom.taxa_erro
        )

        with open(caminho, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                identificador = linha.strip()

                if not identificador:
                    continue

                if total >= self.bloom.capacidade:
                    raise ValueError(
                        "Capacidade do filtro excedida."
                    )

                self.bloom.inserir(identificador)
                lote.append(identificador)
                total += 1

                # Grava vários IDs por transação no SQLite.
                if len(lote) >= 10000:
                    self.repositorio.inserir_lote(lote)
                    lote.clear()

            if lote:
                self.repositorio.inserir_lote(lote)

        self.relatorio.adicionar_metricas({
            "registros_historicos": total,
            "tempo_carregamento_segundos":
                time.perf_counter() - inicio
        })

        return total

    def consultar(self, identificador):
        if not self.bloom.consultar(identificador):
            self.relatorio.registrar(False)

            return (
                "DEFINITIVAMENTE_DESCONHECIDO",
                "DISPENSADA"
            )

        # O filtro apontou uma possível presença. O banco confirma.
        encontrado = self.repositorio.consultar(identificador)

        self.relatorio.registrar(True, encontrado)

        return (
            "POSSIVELMENTE_CONHECIDO",
            "ENCONTRADO" if encontrado else "NÃO_ENCONTRADO"
        )

    def processar_consultas(self, caminho, saida):
        inicio = time.perf_counter()

        saida = Path(saida)
        saida.parent.mkdir(parents=True, exist_ok=True)

        with open(caminho, "r", encoding="utf-8") as arquivo, \
                saida.open("w", encoding="utf-8") as resultado:

            for linha in arquivo:
                identificador = linha.strip()

                if not identificador:
                    continue

                resultado.write(self.formatar_consulta(identificador) + "\n\n")

        self.relatorio.adicionar_metricas({
            "tempo_consultas_segundos":
                time.perf_counter() - inicio
        })

    def formatar_consulta(self, identificador: str) -> str:
        classificacao, verificacao = self.consultar(identificador)
        # Só marca como suspeito o ID confirmado no histórico.
        status = "SUSPEITO" if verificacao == "ENCONTRADO" else "NÃO SUSPEITO"

        return (
            f"{identificador}\n"
            f"Classificação: {classificacao}\n"
            f"Verificação definitiva: {verificacao}\n"
            f"Resultado: {status}"
        )

    def gerar_relatorio(self, caminho):
        self.relatorio.consolidar()

        self.relatorio.adicionar_metricas({
            "capacidade_configurada": self.bloom.capacidade,
            "taxa_desejada_alarmes_falsos": self.bloom.taxa_erro,
            "quantidade_bits": self.bloom.tamanho,
            "quantidade_hashes": self.bloom.quantidade_hashes,
            "memoria_bytes": self.bloom.memoria_bytes(),
            "memoria_mib": self.bloom.memoria_mb(),
            "memoria_bytearray_com_overhead":
                sys.getsizeof(self.bloom.bits)
        })

        self.relatorio.salvar(caminho)
        self.relatorio.exibir()

        return self.relatorio.metricas

    def fechar(self):
        self.repositorio.fechar()
