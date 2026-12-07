from time import perf_counter

from grafo import Grafo
from union_find import UnionFind


class Kruskal:

    def __init__(self, grafo: Grafo):
        self.grafo = grafo
        self.union_find = UnionFind(grafo.quantidade_vertices)

        self.arestas_selecionadas = []
        self.decisoes = []

        self.custo_minimo = 0
        self.arestas_descartadas = 0
        self.tempo_execucao = 0

    def executar(self):
        inicio = perf_counter()

        self.union_find = UnionFind(
            self.grafo.quantidade_vertices
        )

        self.arestas_selecionadas = []
        self.decisoes = []
        self.custo_minimo = 0
        self.arestas_descartadas = 0

        # Começa pelas conexões mais baratas.
        arestas_ordenadas = sorted(
            self.grafo.arestas,
            key=lambda aresta: aresta.custo
        )

        for aresta in arestas_ordenadas:

            origem = aresta.origem
            destino = aresta.destino

            raiz_origem = self.union_find.find(origem)
            raiz_destino = self.union_find.find(destino)

            # Cidades no mesmo grupo já têm um caminho entre elas.
            if raiz_origem == raiz_destino:
                continue

            tamanho_origem = (
                self.union_find.tamanho_componente(origem)
            )

            tamanho_destino = (
                self.union_find.tamanho_componente(destino)
            )

            # A conexão escolhida passa a ligar os dois grupos.
            self.union_find.union(origem, destino)

            self.arestas_selecionadas.append(aresta)
            self.custo_minimo += aresta.custo

            self.decisoes.append({
                "etapa": len(self.arestas_selecionadas),
                "origem": origem,
                "destino": destino,
                "custo": aresta.custo,
                "grupo_origem": raiz_origem,
                "grupo_destino": raiz_destino,
                "tamanho_grupo_origem": tamanho_origem,
                "tamanho_grupo_destino": tamanho_destino,
                "novo_grupo": self.union_find.find(origem),
                "custo_acumulado": self.custo_minimo,
                "grupos_restantes": (
                    self.union_find.quantidade_componentes()
                )
            })

            if self.union_find.quantidade_componentes() == 1:
                break

        self.arestas_descartadas = (
            self.grafo.quantidade_arestas()
            - len(self.arestas_selecionadas)
        )

        self.tempo_execucao = perf_counter() - inicio

        return self.arestas_selecionadas

    def rede_conectada(self) -> bool:
        return self.union_find.quantidade_componentes() == 1

    def consultar_conectividade(self, origem: int, destino: int):
        return self.union_find.conectados(origem, destino)

    def obter_componentes(self):
        componentes = {}

        for vertice in range(1, self.grafo.quantidade_vertices + 1):
            raiz = self.union_find.find(vertice)

            componentes.setdefault(raiz, []).append(vertice)

        return list(componentes.values())