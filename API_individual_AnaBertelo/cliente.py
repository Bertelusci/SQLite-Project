
import requests

# Endereço da nossa API
URL = "http://127.0.0.1:5001/alunos"


# GET: consultar todos os alunos
def listar_alunos():

    resposta = requests.get(URL)

    if resposta.status_code == 200:
        alunos = resposta.json()

        print("\n--- LISTA DE ALUNOS ---")

        for aluno in alunos:
            print(
                f"ID: {aluno['Id_Aluno']} | "
                f"Nome: {aluno['Nome']} | "
                f"Data de nascimento: {aluno['Data_Nascimento']} | "
                f"Turma: {aluno['Id_Turma']}"
            )
    else:
        print("Erro ao consultar os alunos:", resposta.status_code)


# GET: consultar um aluno pelo ID
def consultar_aluno():

    id_aluno = input("Introduz o ID do aluno: ")

    resposta = requests.get(f"{URL}/{id_aluno}")

    if resposta.status_code == 200:
        print("\n--- DADOS DO ALUNO ---")
        print(resposta.json())

    elif resposta.status_code == 404:
        print("Aluno não encontrado.")

    else:
        print("Erro:", resposta.status_code)


# POST: criar um novo aluno
def criar_aluno():

    nome = input("Nome do aluno: ")
    data_nascimento = input("Data de nascimento (AAAA-MM-DD): ")
    id_turma = int(input("ID da turma: "))

    dados = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "id_turma": id_turma
    }

    resposta = requests.post(URL, json=dados)

    if resposta.status_code == 201:
        print("\nAluno criado com sucesso!")
        print(resposta.json())

    else:
        print("Erro ao criar aluno:", resposta.status_code)
        print(resposta.text)


# PUT: atualizar um aluno
def atualizar_aluno():

    id_aluno = input("ID do aluno a atualizar: ")

    nome = input("Novo nome: ")
    data_nascimento = input("Nova data de nascimento (AAAA-MM-DD): ")
    id_turma = int(input("Novo ID da turma: "))

    dados = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "id_turma": id_turma
    }

    resposta = requests.put(f"{URL}/{id_aluno}", json=dados)

    if resposta.status_code == 200:
        print("\nAluno atualizado com sucesso!")
        print(resposta.json())

    elif resposta.status_code == 404:
        print("Aluno não encontrado.")

    else:
        print("Erro ao atualizar aluno:", resposta.status_code)
        print(resposta.text)


# DELETE: eliminar um aluno
def eliminar_aluno():

    id_aluno = input("ID do aluno a eliminar: ")

    resposta = requests.delete(f"{URL}/{id_aluno}")

    if resposta.status_code == 204:
        print("\nAluno eliminado com sucesso!")

    elif resposta.status_code == 404:
        print("Aluno não encontrado.")

    elif resposta.status_code == 409:
        print("Não é possível eliminar: existem telefones associados.")

    else:
        print("Erro ao eliminar aluno:", resposta.status_code)
        print(resposta.text)


# Menu principal
def menu():

    while True:

        print("\n===== API DA ESCOLA =====")
        print("1 - Consultar todos os alunos")
        print("2 - Consultar aluno por ID")
        print("3 - Criar aluno")
        print("4 - Atualizar aluno")
        print("5 - Eliminar aluno")
        print("0 - Sair")

        opcao = input("\nEscolhe uma opção: ")

        try:
            if opcao == "1":
                listar_alunos()

            elif opcao == "2":
                consultar_aluno()

            elif opcao == "3":
                criar_aluno()

            elif opcao == "4":
                atualizar_aluno()

            elif opcao == "5":
                eliminar_aluno()

            elif opcao == "0":
                print("Até breve!")
                break

            else:
                print("Opção inválida. Tenta novamente.")

        except requests.exceptions.ConnectionError:
            print("Não foi possível ligar ao servidor. Verifica se está ligado.")

        except ValueError:
            print("Valor inválido. Verifica os dados introduzidos.")


# Executar o programa
if __name__ == "__main__":
    menu()
