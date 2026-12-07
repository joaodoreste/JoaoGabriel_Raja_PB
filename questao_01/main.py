import argparse
from pathlib import Path

from sentinela import Sentinela


def main():
    parser = argparse.ArgumentParser(
        description="Operação Sentinela"
    )

    parser.add_argument("--historico", default="dados/historico.txt")
    parser.add_argument("--consultas", default="dados/consultas.txt")
    parser.add_argument("--capacidade", type=int, default=2000000)
    parser.add_argument("--taxa-erro", type=float, default=0.01)
    parser.add_argument("--banco", default="dados/sentinela.db")
    parser.add_argument("--resultados", default="resultados")
    parser.add_argument(
        "--consultar",
        nargs="+",
        metavar="ID",
        help="Consulta um ou mais identificadores e exibe o resultado no terminal."
    )

    args = parser.parse_args()
    resultados = Path(args.resultados)

    sentinela = Sentinela(
        args.capacidade,
        args.taxa_erro,
        args.banco
    )

    try:
        print("=== OPERAÇÃO SENTINELA ===")

        print("\nCarregando registros históricos...")
        sentinela.carregar_historico(args.historico)

        if args.consultar:
            for identificador in args.consultar:
                print(f"\n{sentinela.formatar_consulta(identificador)}")
            return

        print("\nProcessando consultas...")
        sentinela.processar_consultas(
            args.consultas,
            resultados / "consultas_resultado.txt"
        )

        sentinela.gerar_relatorio(
            resultados / "relatorio.json"
        )

    finally:
        sentinela.fechar()


if __name__ == "__main__":
    main()
