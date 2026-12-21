
import sqlite3
from pathlib import Path

# Identificar a pasta onde está este ficheiro
PASTA = Path(__file__).resolve().parent

# Caminho da base de dados
BASE_DADOS = PASTA / "escola.db"

def criar_base_dados():
    conexao = sqlite3.connect(BASE_DADOS)

    try:
        conexao.execute("PRAGMA foreign_keys = ON")

        # Executar o script que cria as tabelas
        with open(PASTA / "tabelas.sql", "r", encoding="utf-8") as ficheiro:
            conexao.executescript(ficheiro.read())

        # Inserir os dados iniciais
        with open(PASTA / "dados.sql", "r", encoding="utf-8") as ficheiro:
            conexao.executescript(ficheiro.read())

        conexao.commit()
        print("Base de dados criada com sucesso!")

    except sqlite3.Error as erro:
        conexao.rollback()
        print("Erro ao criar a base de dados:", erro)

    finally:
        conexao.close()


if __name__ == "__main__":
    criar_base_dados()
