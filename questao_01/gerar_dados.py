import argparse
import random
from pathlib import Path


def gerar_historico(caminho, quantidade):
    with caminho.open("w", encoding="utf-8") as arquivo:
        for i in range(quantidade):
            arquivo.write(f"USR-{i:08X}\n")


def gerar_consultas(caminho, historico, quantidade,
                    percentual_conhecidos, seed):

    gerador = random.Random(seed)

    conhecidos = int(quantidade * percentual_conhecidos)
    desconhecidos = quantidade - conhecidos

    with caminho.open("w", encoding="utf-8") as arquivo:
        for _ in range(quantidade):

            restantes = conhecidos + desconhecidos

            if gerador.randrange(restantes) < conhecidos:
                identificador = gerador.randrange(historico)
                conhecidos -= 1
            else:
                identificador = gerador.randrange(
                    historico, historico * 2
                )
                desconhecidos -= 1

            arquivo.write(f"USR-{identificador:08X}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Gerador de dados - Operação Sentinela"
    )

    parser.add_argument("--historico", type=int, default=2000000)
    parser.add_argument("--consultas", type=int, default=500000)
    parser.add_argument("--conhecidos", type=float, default=0.10)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--saida", default="dados")

    args = parser.parse_args()

    if args.historico <= 0 or args.consultas <= 0:
        parser.error("As quantidades devem ser positivas.")

    if not 0 <= args.conhecidos <= 1:
        parser.error("A proporção deve estar entre 0 e 1.")

    pasta = Path(args.saida)
    pasta.mkdir(parents=True, exist_ok=True)

    print("Gerando registros históricos...")

    gerar_historico(
        pasta / "historico.txt",
        args.historico
    )

    print("Gerando consultas...")

    gerar_consultas(
        pasta / "consultas.txt",
        args.historico,
        args.consultas,
        args.conhecidos,
        args.seed
    )

    print("\n=== DADOS GERADOS ===")
    print(f"Registros históricos: {args.historico}")
    print(f"Consultas: {args.consultas}")
    print(f"Consultas conhecidas: {int(args.consultas * args.conhecidos)}")
    print(f"Arquivos disponíveis em: {pasta.resolve()}")


if __name__ == "__main__":
    main()