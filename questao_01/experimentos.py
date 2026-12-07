import argparse
import csv
from pathlib import Path

from sentinela import Sentinela


# Cada configuração define uma taxa desejada de falsos positivos.
CONFIGURACOES = {
    "A": 0.05,
    "B": 0.01,
    "C": 0.001
}


def executar_experimento(nome, taxa, args):
    print(f"\n=== EXPERIMENTO {nome} ===")
    print(f"Taxa desejada: {taxa * 100}%")

    pasta = Path(args.resultados) / f"configuracao_{nome}"
    pasta.mkdir(parents=True, exist_ok=True)

    sentinela = Sentinela(
        args.capacidade,
        taxa,
        args.banco
    )

    try:
        print("Carregando histórico...")
        sentinela.carregar_historico(args.historico)

        print("Processando consultas...")
        sentinela.processar_consultas(
            args.consultas,
            pasta / "consultas_resultado.txt"
        )

        metricas = sentinela.gerar_relatorio(
            pasta / "relatorio.json"
        )

        return {
            "configuracao": nome,
            **metricas
        }

    finally:
        sentinela.fechar()


def salvar_comparativo(resultados, caminho):
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(
            arquivo,
            fieldnames=list(resultados[0])
        )

        escritor.writeheader()
        # Grava uma linha por configuração para comparar as métricas.
        escritor.writerows(resultados)


def main():
    parser = argparse.ArgumentParser(
        description="Experimentos da Operação Sentinela"
    )

    parser.add_argument("--capacidade", type=int, default=2000000)
    parser.add_argument("--historico", default="dados/historico.txt")
    parser.add_argument("--consultas", default="dados/consultas.txt")
    parser.add_argument("--banco", default="dados/sentinela.db")
    parser.add_argument("--resultados", default="resultados_experimentos")

    args = parser.parse_args()

    resultados = []

    for nome, taxa in CONFIGURACOES.items():
        metricas = executar_experimento(nome, taxa, args)
        resultados.append(metricas)

    caminho = Path(args.resultados) / "comparativo.csv"

    salvar_comparativo(resultados, caminho)

    print("\n=== EXPERIMENTOS FINALIZADOS ===")
    print(f"Comparativo disponível em: {caminho.resolve()}")


if __name__ == "__main__":
    main()