import sqlite3
from pathlib import Path


class Repositorio:

    def __init__(self, caminho_banco: str):

        caminho = Path(caminho_banco)
        caminho.parent.mkdir(parents=True, exist_ok=True)

        self.conexao = sqlite3.connect(caminho)

        self.conexao.execute("""
            CREATE TABLE IF NOT EXISTS identificadores (
                identificador TEXT PRIMARY KEY
            ) WITHOUT ROWID
        """)

        self.conexao.commit()

    def inserir_lote(self, identificadores):

        # Insere o lote no banco e ignora IDs repetidos.
        self.conexao.executemany(
            """
            INSERT OR IGNORE INTO identificadores
            (identificador) VALUES (?)
            """,
            ((identificador,) for identificador in identificadores)
        )

        self.conexao.commit()

    def consultar(self, identificador: str) -> bool:

        cursor = self.conexao.execute(
            "SELECT 1 FROM identificadores WHERE identificador = ?",
            (identificador,)
        )

        # Uma linha na resposta confirma que o ID está no banco.
        return cursor.fetchone() is not None

    def quantidade_registros(self) -> int:

        cursor = self.conexao.execute(
            "SELECT COUNT(*) FROM identificadores"
        )

        return cursor.fetchone()[0]

    def limpar(self):

        self.conexao.execute("DELETE FROM identificadores")

        self.conexao.commit()

    def fechar(self):

        self.conexao.close()