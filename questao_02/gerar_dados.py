import argparse
import random
from pathlib import Path


CENARIOS = {
    "A": (100, 500, True),
    "B": (5000, 25000, True),
    "C": (50000, 250000, True),
    "D": (100, 500, False)
}


def gerar_rede(caminho, vertices, arestas, conectada, seed):
    rng = random.Random(seed)

    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)

    if conectada:
        grupos = [list(range(1, vertices + 1))]
    else:
        metade = vertices // 2

        grupos = [
            list(range(1, metade + 1)),
            list(range(metade + 1, vertices + 1))
        ]

    quantidade_gerada = 0

    with caminho.open("w", encoding="utf-8") as arquivo:
        arquivo.write(f"{vertices} {arestas}\n")

        for grupo in grupos:
            rng.shuffle(grupo)

            for i in range(1, len(grupo)):
                origem = grupo[i]
                destino = grupo[rng.randrange(i)]
                custo = rng.randint(1, 10000)

                arquivo.write(
                    f"{origem} {destino} {custo}\n"
                )

                quantidade_gerada += 1

        while quantidade_gerada < arestas:
            grupo = rng.choice(grupos)

            origem, destino = rng.sample(grupo, 2)
            custo = rng.randint(1, 10000)

            arquivo.write(
                f"{origem} {destino} {custo}\n"
            )

            quantidade_gerada += 1


def main():
    parser = argparse.ArgumentParser(
        description="Gerador de redes da Operação Conecta Brasil"
    )

    parser.add_argument(
        "--saida",
        default="dados"
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42
    )

    args = parser.parse_args()

    pasta = Path(args.saida)

    print("=== GERAÇÃO DE REDES ===")

    for nome, configuracao in CENARIOS.items():
        vertices, arestas, conectada = configuracao

        caminho = pasta / f"rede_{nome}.txt"

        gerar_rede(
            caminho,
            vertices,
            arestas,
            conectada,
            args.seed
        )

        print(f"\nCenário {nome}")
        print(f"Cidades: {vertices}")
        print(f"Conexões: {arestas}")
        print(f"Rede conectada: {conectada}")
        print(f"Arquivo: {caminho}")

    print("\n=== GERAÇÃO FINALIZADA ===")


if __name__ == "__main__":
    main()