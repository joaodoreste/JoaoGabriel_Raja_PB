import tracemalloc
from pathlib import Path
from time import perf_counter

from grafo import Grafo
from kruskal import Kruskal
from relatorio import Relatorio


class ConectaBrasil:

    def __init__(self):
        self.grafo = None
        self.kruskal = None
        self.relatorio = None

    def executar(self, caminho_rede):
        # Mede a memória usada pelo Python durante a leitura e o cálculo da rede.
        tracemalloc.start()

        try:
            inicio = perf_counter()

            self.grafo = Grafo.carregar_arquivo(caminho_rede)

            tempo_carregamento = perf_counter() - inicio

            # Seleciona as conexões de menor custo entre os grupos.
            self.kruskal = Kruskal(self.grafo)
            self.kruskal.executar()

            tempo_total = perf_counter() - inicio

            memoria_atual, memoria_pico = (
                tracemalloc.get_traced_memory()
            )

        finally:
            tracemalloc.stop()

        self.relatorio = Relatorio(self.kruskal)
        self.relatorio.consolidar()

        self.relatorio.adicionar_metricas({
            "tempo_carregamento_segundos": tempo_carregamento,
            "tempo_total_segundos": tempo_total,
            "memoria_atual_bytes": memoria_atual,
            "memoria_pico_bytes": memoria_pico,
            "memoria_atual_mib": memoria_atual / (1024 ** 2),
            "memoria_pico_mib": memoria_pico / (1024 ** 2)
        })

        return self.relatorio.metricas

    def consultar_conectividade(self, origem, destino):
        if self.kruskal is None:
            raise RuntimeError("A rede ainda não foi processada.")

        return self.kruskal.consultar_conectividade(
            origem, destino
        )

    def gerar_relatorios(self, pasta_resultados):
        if self.relatorio is None:
            raise RuntimeError("A rede ainda não foi processada.")

        pasta = Path(pasta_resultados)
        pasta.mkdir(parents=True, exist_ok=True)

        self.relatorio.salvar_json(
            pasta / "relatorio.json"
        )

        self.relatorio.salvar_decisoes(
            pasta / "decisoes.csv"
        )

        self.relatorio.salvar_historico(
            pasta / "historico.txt"
        )

        self.relatorio.salvar_componentes(
            pasta / "componentes.json"
        )

        self.relatorio.exibir()

        return self.relatorio.metricas