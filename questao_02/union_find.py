class UnionFind:

    def __init__(self, quantidade_vertices: int):
        if quantidade_vertices <= 0:
            raise ValueError("A quantidade de vértices deve ser positiva.")

        self.quantidade_vertices = quantidade_vertices
        # No início, cada cidade representa seu próprio grupo.
        self.pai = list(range(quantidade_vertices + 1))
        self.tamanho = [1] * (quantidade_vertices + 1)
        self.tamanho[0] = 0
        self.componentes = quantidade_vertices

    def find(self, vertice: int) -> int:
        if not 1 <= vertice <= self.quantidade_vertices:
            raise ValueError("Vértice inválido.")

        # Encurta o caminho até a cidade que representa o grupo.
        while self.pai[vertice] != vertice:
            pai = self.pai[vertice]
            self.pai[vertice] = self.pai[pai]
            vertice = self.pai[vertice]

        return vertice

    def union(self, a: int, b: int) -> bool:
        raiz_a = self.find(a)
        raiz_b = self.find(b)

        if raiz_a == raiz_b:
            return False

        # Liga o grupo menor ao maior para manter os caminhos curtos.
        if self.tamanho[raiz_a] < self.tamanho[raiz_b]:
            raiz_a, raiz_b = raiz_b, raiz_a

        self.pai[raiz_b] = raiz_a
        self.tamanho[raiz_a] += self.tamanho[raiz_b]

        self.componentes -= 1

        return True

    def conectados(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    def quantidade_componentes(self) -> int:
        return self.componentes

    def tamanho_componente(self, vertice: int) -> int:
        return self.tamanho[self.find(vertice)]