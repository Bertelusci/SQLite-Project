import sqlite3
from pathlib import Path

# Localizar a base de dados
PASTA = Path(__file__).resolve().parent
BASE_DADOS = PASTA / "escola.db"

# Estabelecer ligação à base de dados
conexao = sqlite3.connect(BASE_DADOS)

# Consultar todos os alunos
alunos = conexao.execute(
    "SELECT * FROM Aluno ORDER BY Id_Aluno"
).fetchall()

# Mostrar os resultados
print("Lista de alunos:")

for aluno in alunos:
    print(aluno)

print("\nTotal de alunos:", len(alunos))

# Fechar ligação
conexao.close()