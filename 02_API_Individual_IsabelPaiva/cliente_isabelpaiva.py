
import requests
from tabulate import tabulate

url = "http://127.0.0.1:5000/funcionarios"

while True:
    print("\n=== GESTÃO DE FUNCIONÁRIOS ===")
    print("1. Consultar funcionários")
    print("2. Criar funcionário")
    print("3. Atualizar funcionário")
    print("4. Eliminar funcionário")
    print("0. Sair")

    opcao = input("Escolha uma opção: ")

    # GET - Consultar funcionários
    if opcao == "1":
        resposta = requests.get(url)
        print(tabulate(resposta.json(), headers="keys", tablefmt="grid"))

    # POST - Criar funcionário
    elif opcao == "2":
        nome = input("Nome do funcionário: ")
        print("1. Funcionário")
        print("2. Subcontratado")
        tipo = input("Escolha o tipo: ")

        if tipo == "1":
            print("1. Administrativo - Interno")
            print("2. Gestão - Interno")
            print("3. Suporte informático - Interno")
            print("4. Docente - Interno")
            print("5. Docente - Externo")
            id_tipofuncionario = int(input("ID do tipo de funcionário: "))
            id_tiposubcontratado = None

        elif tipo == "2":
            print("1. Contas Certas - Contabilidade")
            print("2. Digital Media - Marketing")
            print("3. Limpeza Total - Limpeza")
            print("4. Manutenção 360 - Manutenção")
            id_tiposubcontratado = int(input("ID do tipo de subcontratado: "))
            id_tipofuncionario = None

        else:
            print("Tipo inválido.")
            continue

        dados = {
            "Nome": nome,
            "Id_Tipofuncionario": id_tipofuncionario,
            "Id_Tiposubcontratado": id_tiposubcontratado
        }

        resposta = requests.post(url, json=dados)
        print(resposta.status_code)
        print(resposta.json())

    # PUT - Atualizar funcionário
    elif opcao == "3":
        id_funcionario = int(input("ID do funcionário a atualizar: "))
        nome = input("Novo nome do funcionário: ")
        print("1. Funcionário")
        print("2. Subcontratado")
        tipo = input("Escolha o tipo: ")

        if tipo == "1":
            print("1. Administrativo - Interno")
            print("2. Gestão - Interno")
            print("3. Suporte informático - Interno")
            print("4. Docente - Interno")
            print("5. Docente - Externo")
            id_tipofuncionario = int(input("ID do tipo de funcionário: "))
            id_tiposubcontratado = None

        elif tipo == "2":
            print("1. Contas Certas - Contabilidade")
            print("2. Digital Media - Marketing")
            print("3. Limpeza Total - Limpeza")
            print("4. Manutenção 360 - Manutenção")
            id_tiposubcontratado = int(input("ID do tipo de subcontratado: "))
            id_tipofuncionario = None

        else:
            print("Tipo inválido.")
            continue

        dados = {
            "Nome": nome,
            "Id_Tipofuncionario": id_tipofuncionario,
            "Id_Tiposubcontratado": id_tiposubcontratado
        }

        resposta = requests.put(f"{url}/{id_funcionario}", json=dados)
        print(resposta.status_code)
        print(resposta.json())

    # DELETE - Eliminar funcionário
    elif opcao == "4":
        id_funcionario = int(input("ID do funcionário a eliminar: "))
        resposta = requests.delete(f"{url}/{id_funcionario}")
        print(resposta.status_code)

        if resposta.status_code == 204:
            print("Funcionário eliminado com sucesso.")
        else:
            print(resposta.json())

    # Sair
    elif opcao == "0":
        print("Programa terminado.")
        break

    else:
        print("Opção inválida.")
