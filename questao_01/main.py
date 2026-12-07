import argparse
from pathlib import Path

from sentinela import Sentinela


def main():
    pasta = Path(__file__).resolve().parent
    caso = pasta.parent / "avaliacao-final-testes" / "q1_sentinela" / "grandes" / "grande_200k_100k"
    parser = argparse.ArgumentParser(
        description="Operação Sentinela"
    )

    parser.add_argument("--historico", default=caso / "historico.txt")
    parser.add_argument("--consultas", default=caso / "consultas.txt")
    parser.add_argument("--capacidade", type=int, default=2000000)
    parser.add_argument("--taxa-erro", type=float, default=0.01)
    parser.add_argument("--banco", default=":memory:")
    parser.add_argument("--resultados", default=pasta / "resultados" / caso.name)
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
        print(f"Histórico: {args.historico}")
        print(f"Consultas: {args.consultas}")

        print("\nCarregando registros históricos...")
        # Carrega os IDs que servirão de referência para as consultas.
        sentinela.carregar_historico(args.historico)

        # IDs no terminal usam a mesma classificação da consulta em lote.
        if args.consultar:
            for identificador in args.consultar:
                print(f"\n{sentinela.formatar_consulta(identificador)}")
            return

        print("\nProcessando consultas...")
        # Lê o arquivo de consultas e grava o resultado de cada ID.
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
