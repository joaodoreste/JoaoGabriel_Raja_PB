import csv
import json
from pathlib import Path

from kruskal import Kruskal


class Relatorio:

    def __init__(self, kruskal: Kruskal):
        self.kruskal = kruskal
        self.metricas = {}

    def consolidar(self):
        grafo = self.kruskal.grafo

        custo_total = grafo.custo_total
        custo_minimo = self.kruskal.custo_minimo
        rede_conectada = self.kruskal.rede_conectada()

        economia = None
        percentual_economia = None

        # Calcula a economia quando a rede alcança todas as cidades.
        if rede_conectada:
            economia = custo_total - custo_minimo

            percentual_economia = (
                economia / custo_total * 100
                if custo_total > 0 else 0
            )

        self.metricas = {
            "quantidade_vertices": grafo.quantidade_vertices,
            "quantidade_arestas": grafo.quantidade_arestas(),
            "arestas_selecionadas": len(
                self.kruskal.arestas_selecionadas
            ),
            "arestas_descartadas": self.kruskal.arestas_descartadas,
            "rede_conectada": rede_conectada,
            "quantidade_componentes": (
                self.kruskal.union_find.quantidade_componentes()
            ),
            "custo_total_original": custo_total,
            "custo_minimo": custo_minimo,
            "economia": economia,
            "percentual_economia": percentual_economia,
            "tempo_execucao_segundos": self.kruskal.tempo_execucao
        }

        return self.metricas

    def adicionar_metricas(self, metricas):
        self.metricas.update(metricas)

    def salvar_json(self, caminho):
        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)

        with caminho.open("w", encoding="utf-8") as arquivo:
            json.dump(
                self.metricas,
                arquivo,
                indent=4,
                ensure_ascii=False
            )

    def salvar_decisoes(self, caminho):
        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)

        campos = [
            "etapa",
            "origem",
            "destino",
            "custo",
            "grupo_origem",
            "grupo_destino",
            "tamanho_grupo_origem",
            "tamanho_grupo_destino",
            "novo_grupo",
            "custo_acumulado",
            "grupos_restantes"
        ]

        with caminho.open(
            "w", encoding="utf-8", newline=""
        ) as arquivo:

            escritor = csv.DictWriter(
                arquivo,
                fieldnames=campos
            )

            escritor.writeheader()
            escritor.writerows(self.kruskal.decisoes)

    def salvar_historico(self, caminho):
        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)

        with caminho.open("w", encoding="utf-8") as arquivo:
            for decisao in self.kruskal.decisoes:
                arquivo.write(
                    f"Conexão: {decisao['origem']} - {decisao['destino']}\n"
                    f"Custo: {decisao['custo']}\n"
                    f"Grupos independentes restantes: {decisao['grupos_restantes']}\n\n"
                )

    def salvar_componentes(self, caminho):
        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)

        # Reúne as cidades que ficaram ligadas por algum caminho.
        componentes = self.kruskal.obter_componentes()

        with caminho.open("w", encoding="utf-8") as arquivo:
            json.dump(
                componentes,
                arquivo,
                indent=4,
                ensure_ascii=False
            )

    def exibir(self):
        print("\n=== RELATÓRIO DE EXECUÇÃO ===\n")

        for chave, valor in self.metricas.items():
            if isinstance(valor, float):
                print(f"{chave}: {valor:.6f}")
            else:
                print(f"{chave}: {valor}")