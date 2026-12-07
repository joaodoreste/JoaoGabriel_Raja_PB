from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Aresta:
    origem: int
    destino: int
    custo: int


class Grafo:

    def __init__(self, quantidade_vertices: int):
        if quantidade_vertices <= 0:
            raise ValueError("A quantidade de vértices deve ser positiva.")

        self.quantidade_vertices = quantidade_vertices
        self.arestas = []
        self.custo_total = 0

    def adicionar_aresta(self, origem: int, destino: int, custo: int):
        if not 1 <= origem <= self.quantidade_vertices:
            raise ValueError("Vértice de origem inválido.")

        if not 1 <= destino <= self.quantidade_vertices:
            raise ValueError("Vértice de destino inválido.")

        if custo <= 0:
            raise ValueError("O custo deve ser positivo.")

        # Guarda as duas cidades da conexão e o custo de ligá-las.
        aresta = Aresta(origem, destino, custo)

        self.arestas.append(aresta)
        self.custo_total += custo

    def quantidade_arestas(self) -> int:
        return len(self.arestas)

    @classmethod
    def carregar_arquivo(cls, caminho):
        caminho = Path(caminho)

        with caminho.open("r", encoding="utf-8") as arquivo:
            cabecalho = arquivo.readline().split()

            if len(cabecalho) != 2:
                raise ValueError("Cabeçalho inválido.")

            # A primeira linha informa quantas cidades e conexões esperar.
            vertices, arestas = map(int, cabecalho)

            if arestas < 0:
                raise ValueError("Quantidade de arestas inválida.")

            grafo = cls(vertices)

            for numero_linha, linha in enumerate(arquivo, start=2):
                if not linha.strip():
                    continue

                valores = linha.split()

                if len(valores) != 3:
                    raise ValueError(
                        f"Formato inválido na linha {numero_linha}."
                    )

                origem, destino, custo = map(int, valores)

                grafo.adicionar_aresta(origem, destino, custo)

            if grafo.quantidade_arestas() != arestas:
                raise ValueError(
                    "A quantidade de arestas não corresponde ao cabeçalho."
                )

        return grafo