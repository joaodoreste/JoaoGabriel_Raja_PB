import argparse
from pathlib import Path

from conecta_brasil import ConectaBrasil


def main():
    pasta = Path(__file__).resolve().parent
    caso = pasta.parent / "avaliacao-final-testes" / "q2_conecta" / "fixos" / "04_desconectada_com_isolado"
    parser = argparse.ArgumentParser(
        description="Operação Conecta Brasil"
    )

    parser.add_argument(
        "--rede",
        default=caso / "rede.txt",
        help="Caminho do arquivo de entrada da rede."
    )

    parser.add_argument(
        "--resultados",
        default=pasta / "resultados" / caso.name,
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
    print(f"Rede: {args.rede}")

    conecta = ConectaBrasil()

    print("\nCarregando e processando a rede...")

    # Lê a rede e calcula quais conexões usar.
    metricas = conecta.executar(args.rede)

    print(f"\nMunicípios analisados: {metricas['quantidade_vertices']}")
    print(f"Conexões disponíveis: {metricas['quantidade_arestas']}")

    print("\nConexões selecionadas:\n")

    for aresta in conecta.kruskal.arestas_selecionadas[:100]:
        print(
            f"{aresta.origem} - {aresta.destino} | "
            f"Custo: {aresta.custo}"
        )

    if metricas["arestas_selecionadas"] > 100:
        print(
            "\nListagem completa disponível em "
            "historico.txt e decisoes.csv."
        )

    print("\n----------------------------")

    print(f"Total de conexões: {metricas['arestas_selecionadas']}")
    print(f"Custo total: {metricas['custo_minimo']}")

    print(
        f"\nCusto de todas as conexões: "
        f"{metricas['custo_total_original']}"
    )

    # Se todas as cidades ficaram ligadas, mostra a economia da rede.
    if metricas["rede_conectada"]:
        print(f"Economia obtida: {metricas['economia']}")

        percentual = (
            f"{metricas['percentual_economia']:.2f}"
            .replace(".", ",")
        )

        print(f"Economia percentual: {percentual}%")

        print("\nSituação: REDE COMPLETAMENTE CONECTADA")

    else:
        print("\nSituação: PROJETO INVIÁVEL — REDE DESCONECTADA")

        print(
            f"Grupos independentes: "
            f"{metricas['quantidade_componentes']}"
        )

        print("Grupos completos disponíveis em componentes.json.")

        print(
            "O custo apresentado corresponde "
            "à floresta geradora mínima."
        )

    conecta.gerar_relatorios(args.resultados)

    # Responde usando os grupos que o Kruskal já calculou.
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