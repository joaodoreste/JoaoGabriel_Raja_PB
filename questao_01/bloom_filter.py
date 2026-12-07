import math
import hashlib


class BloomFilter:

    def __init__(self, capacidade: int, taxa_erro: float):

        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")

        if not 0 < taxa_erro < 1:
            raise ValueError("A taxa de erro deve estar entre 0 e 1.")

        self.capacidade = capacidade
        self.taxa_erro = taxa_erro

        self.tamanho = math.ceil(
            -(capacidade * math.log(taxa_erro))
            / (math.log(2) ** 2)
        )

        self.quantidade_hashes = max(
            1, round((self.tamanho / capacidade) * math.log(2))
        )

        self.bits = bytearray((self.tamanho + 7) // 8)

    def _gerar_hashes(self, identificador: str):
        dados = identificador.encode("utf-8")
        digest = hashlib.sha256(dados).digest()

        # Duas partes do hash permitem calcular todas as posições do ID.
        hash1 = int.from_bytes(digest[:16], "big")
        hash2 = int.from_bytes(digest[16:], "big")

        for i in range(self.quantidade_hashes):
            yield (hash1 + i * hash2) % self.tamanho

    def inserir(self, identificador: str):

        for posicao in self._gerar_hashes(identificador):

            indice_byte, indice_bit = divmod(posicao, 8)

            # Marca o bit correspondente a esta posição do ID.
            self.bits[indice_byte] |= 1 << indice_bit

    def consultar(self, identificador: str) -> bool:
            #tamanho do pulo
        for posicao in self._gerar_hashes(identificador):

            indice_byte, indice_bit = divmod(posicao, 8)

            # Um único bit apagado já confirma a ausência do ID.
            if not self.bits[indice_byte] & (1 << indice_bit):
                return False

        return True

    def memoria_bytes(self) -> int:
        return len(self.bits)

    def memoria_mb(self) -> float:
        return self.memoria_bytes() / (1024 ** 2)