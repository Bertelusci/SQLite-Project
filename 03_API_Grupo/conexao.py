import sqlite3
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent
BASE_DADOS = PASTA / "escola.db"


def ligar_bd():
    conexao = sqlite3.connect(BASE_DADOS)

    conexao.row_factory = sqlite3.Row

    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao