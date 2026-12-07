import json
from pathlib import Path


class Relatorio:

    def __init__(self):
        self.metricas = {
            "total_consultas": 0,
            "consultas_dispensadas": 0,
            "verificacoes_definitivas": 0,
            "identificadores_encontrados": 0,
            "alarmes_falsos": 0
        }

    def registrar(self, possivelmente_conhecido, encontrado=False):

        self.metricas["total_consultas"] += 1

        if not possivelmente_conhecido:
            self.metricas["consultas_dispensadas"] += 1
            return

        self.metricas["verificacoes_definitivas"] += 1

        # Se o banco descartar um ID indicado pelo filtro, conta um alarme falso.
        if encontrado:
            self.metricas["identificadores_encontrados"] += 1
        else:
            self.metricas["alarmes_falsos"] += 1

    def consolidar(self):

        # Um ID ausente pode ter sido dispensado ou gerado um alarme falso.
        desconhecidos = (
            self.metricas["consultas_dispensadas"]
            + self.metricas["alarmes_falsos"]
        )

        total = self.metricas["total_consultas"]

        self.metricas["identificadores_desconhecidos"] = desconhecidos

        self.metricas["taxa_observada_alarmes_falsos"] = (
            self.metricas["alarmes_falsos"] / desconhecidos
            if desconhecidos else None
        )

        self.metricas["percentual_consultas_dispensadas"] = (
            self.metricas["consultas_dispensadas"] / total * 100
            if total else 0
        )

    def adicionar_metricas(self, metricas):
        self.metricas.update(metricas)

    def salvar(self, caminho):

        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)

        with caminho.open("w", encoding="utf-8") as arquivo:
            json.dump(
                self.metricas,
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