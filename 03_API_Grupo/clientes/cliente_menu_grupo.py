#O subprocess permite executar outro programa Python e a variável pasta identifica a pasta onde estão os clientes.
import requests
from tabulate import tabulate
import subprocess
from pathlib import Path

pasta = Path(__file__).resolve().parent

while True:
    print("\n===== GESTÃO ESCOLAR =====")
    print("1 - Gestão de alunos")
    print("2 - Gestão de funcionários")
    print("3 - Gestão de cursos")
    print("4 - Consultar estatísticas por curso")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        break

    elif opcao == "1":
        subprocess.run(["python3", str(pasta / "cliente_ab.py")])
    elif opcao == "2":
        subprocess.run(["python3", str(pasta / "cliente_isabelpaiva.py")])
    elif opcao == "3":
        subprocess.run(["python3", str(pasta / "cliente_mc.py")])
    elif opcao == "4":
        resposta = requests.get("http://127.0.0.1:5000/estatisticas/cursos")
        print(tabulate(resposta.json(), headers="keys", tablefmt="grid"))

    else:
        print("Opção inválida.")