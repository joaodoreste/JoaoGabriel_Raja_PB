import argparse
import random
from pathlib import Path


# Define a quantidade de cidades, de conexões e se a rede é conectada.
CENARIOS = {
    "A": (100, 500, True),
    "B": (5000, 25000, True),
    "C": (50000, 250000, True),
    "D": (100, 500, False)
}


def gravar_conexao(arquivo, origem, destino, sorteio):
    # Sorteia o custo da ligação entre as duas cidades.
    custo = sorteio.randint(1, 10000)
    arquivo.write(f"{origem} {destino} {custo}\n")


def gerar_rede(caminho, vertices, arestas, conectada, seed):
    # Usa a seed para repetir os mesmos sorteios.
    sorteio = random.Random(seed)

    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)

    # Coloca as cidades em um grupo ou divide a rede em dois grupos.
    if conectada:
        grupos = [list(range(1, vertices + 1))]
    else:
        metade = vertices // 2

        grupos = [
            list(range(1, metade + 1)),
            list(range(metade + 1, vertices + 1))
        ]

    with caminho.open("w", encoding="utf-8") as arquivo:
        # Grava o total de cidades e conexões na primeira linha.
        arquivo.write(f"{vertices} {arestas}\n")

        for grupo in grupos:
            sorteio.shuffle(grupo)

            # Liga cada cidade a outra que já apareceu na lista.
            for indice in range(1, len(grupo)):
                cidade = grupo[indice]
                indice_anterior = sorteio.randrange(indice)
                gravar_conexao(arquivo, cidade, grupo[indice_anterior], sorteio)

        # A primeira cidade de cada grupo já entrou sem precisar de conexão.
        conexoes_iniciais = vertices - len(grupos)
        for _ in range(arestas - conexoes_iniciais):
            grupo = sorteio.choice(grupos)
            origem, destino = sorteio.sample(grupo, 2)
            gravar_conexao(arquivo, origem, destino, sorteio)


def main():
    parser = argparse.ArgumentParser(
        description="Gerador de redes da Operação Conecta Brasil"
    )

    parser.add_argument("--saida", default="dados")
    parser.add_argument("--seed", type=int, default=42)

    args = parser.parse_args()

    pasta = Path(args.saida)

    print("=== GERAÇÃO DE REDES ===")

    # Gera um arquivo para cada cenário.
    for nome, configuracao in CENARIOS.items():
        vertices, arestas, conectada = configuracao

        caminho = pasta / f"rede_{nome}.txt"

        gerar_rede(caminho, vertices, arestas, conectada, args.seed)

        print(f"\nCenário {nome}")
        print(f"Cidades: {vertices}")
        print(f"Conexões: {arestas}")
        print(f"Rede conectada: {conectada}")
        print(f"Arquivo: {caminho}")

    print("\n=== GERAÇÃO FINALIZADA ===")


if __name__ == "__main__":
    main()
