import argparse
import csv
from pathlib import Path

from conecta_brasil import ConectaBrasil


CENARIOS = ["A", "B", "C", "D"]


def executar_experimento(nome, args):
    print(f"\n=== CENÁRIO {nome} ===")

    caminho_rede = Path(args.dados) / f"rede_{nome}.txt"

    pasta_resultados = (
        Path(args.resultados) / f"cenario_{nome}"
    )

    conecta = ConectaBrasil()

    print("Carregando e processando a rede...")

    conecta.executar(caminho_rede)

    metricas = conecta.gerar_relatorios(pasta_resultados)

    return {
        "cenario": nome,
        **metricas
    }


def salvar_comparativo(resultados, caminho):
    caminho.parent.mkdir(parents=True, exist_ok=True)

    with caminho.open(
        "w", encoding="utf-8", newline=""
    ) as arquivo:

        escritor = csv.DictWriter(
            arquivo,
            fieldnames=list(resultados[0])
        )

        escritor.writeheader()
        escritor.writerows(resultados)


def main():
    parser = argparse.ArgumentParser(
        description="Experimentos da Operação Conecta Brasil"
    )

    parser.add_argument(
        "--dados",
        default="dados"
    )

    parser.add_argument(
        "--resultados",
        default="resultados_experimentos"
    )

    args = parser.parse_args()

    resultados = []

    # Executa cada rede e guarda suas métricas para comparar os cenários.
    for nome in CENARIOS:
        metricas = executar_experimento(nome, args)
        resultados.append(metricas)

    caminho = Path(args.resultados) / "comparativo.csv"

    salvar_comparativo(resultados, caminho)

    print("\n=== EXPERIMENTOS FINALIZADOS ===")
    print(f"Comparativo disponível em: {caminho.resolve()}")


if __name__ == "__main__":
    main()