import argparse

from conecta_brasil import ConectaBrasil


def main():
    parser = argparse.ArgumentParser(
        description="Operação Conecta Brasil"
    )

    parser.add_argument(
        "--rede",
        default="dados/rede.txt",
        help="Caminho do arquivo de entrada da rede."
    )

    parser.add_argument(
        "--resultados",
        default="resultados",
        help="Diretório dos relatórios gerados."
    )

    parser.add_argument(
        "--consultar",
        nargs=2,
        type=int,
        action="append",
        metavar=("ORIGEM", "DESTINO"),
        help="Consulta a conectividade entre duas cidades."
    )

    args = parser.parse_args()

    print("=== OPERAÇÃO CONECTA BRASIL ===")

    conecta = ConectaBrasil()

    print("\nCarregando e processando a rede...")

    conecta.executar(args.rede)
    conecta.gerar_relatorios(args.resultados)

    if args.consultar:
        print("\n=== CONSULTAS DE CONECTIVIDADE ===\n")

        for origem, destino in args.consultar:
            conectadas = conecta.consultar_conectividade(
                origem, destino
            )

            resultado = (
                "CONECTADAS"
                if conectadas
                else "NÃO CONECTADAS"
            )

            print(
                f"Cidades {origem} e {destino}: {resultado}"
            )


if __name__ == "__main__":
    main()