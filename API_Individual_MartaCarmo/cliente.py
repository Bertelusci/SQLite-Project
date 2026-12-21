# cliente.py  -  CLIENTE REST (menu no terminal)  -  Parte: CURSOS
#
# Papel deste ficheiro: mostrar um menu, ENVIAR pedidos HTTP ao servidor
# e MOSTRAR a resposta. O cliente não sabe nada de SQL nem da BD:
# só fala com a API (é essa a vantagem de uma API).
#
# Instalar uma vez:  pip install requests
# Usar: 1.º terminal -> python Servidor.py   |   2.º terminal -> python cliente.py


import json
import requests                      # biblioteca para fazer pedidos HTTP

URL_BASE = "http://localhost:5000"   # endereço do servidor (igual ao 'servers' do YAML)
TIMEOUT = 5                          # segundos à espera de resposta



# Funções auxiliares

def mostrar(resposta):
    """Mostra o código HTTP e o JSON recebido."""
    print(f"\n>> Código HTTP: {resposta.status_code}")
    if resposta.content:
        try:
            print(json.dumps(resposta.json(), indent=2, ensure_ascii=False))
        except ValueError:
            print(resposta.text)
    else:
        print("(sem conteúdo)")


def pedir_inteiro(texto):
    """Pede um número inteiro ao utilizador (repete até ser válido)."""
    while True:
        valor = input(texto).strip()
        if valor.isdigit():
            return int(valor)
        print("Valor inválido: escreve um número inteiro.")


def pedir_dados_curso():
    """Pede os campos de um curso e devolve o dicionário a enviar em JSON."""
    nome = input("Nome: ").strip()
    tipo = input("Tipo (ex. Intensivo): ").strip()
    duracao = pedir_inteiro("Duração (horas): ")
    modalidade = input("Modalidade (Presencial/Remoto): ").strip()
    return {"nome": nome, "tipo": tipo, "duracao": duracao, "modalidade": modalidade}



# Funções que chamam a API (1 por rota do servidor)

def obter_curso():  # GET /cursos/{id}
    id_curso = pedir_inteiro("Id do curso: ")
    mostrar(requests.get(f"{URL_BASE}/cursos/{id_curso}", timeout=TIMEOUT))


def criar_curso():  # POST /cursos
    dados = pedir_dados_curso()
    mostrar(requests.post(f"{URL_BASE}/cursos", json=dados, timeout=TIMEOUT))


def atualizar_curso():  # PUT /cursos/{id}
    id_curso = pedir_inteiro("Id do curso a atualizar: ")
    dados = pedir_dados_curso()
    mostrar(requests.put(f"{URL_BASE}/cursos/{id_curso}", json=dados, timeout=TIMEOUT))


def apagar_curso():   # DELETE /cursos/{id}
    id_curso = pedir_inteiro("Id do curso a apagar: ")
    mostrar(requests.delete(f"{URL_BASE}/cursos/{id_curso}", timeout=TIMEOUT))


def estatisticas():    # GET /cursos/estatisticas/modalidade
    mostrar(requests.get(f"{URL_BASE}/cursos/estatisticas/modalidade", timeout=TIMEOUT))



# Menu principal

OPCOES = {
    "1": ("Consultar curso por id ", obter_curso),
    "2": ("Criar curso ", criar_curso),
    "3": ("Atualizar curso ", atualizar_curso),
    "4": ("Apagar curso ", apagar_curso),
    "5": ("Estatísticas por modalidade ", estatisticas),
}


def menu():
    while True:
        print("\n===== GESTÃO ESCOLAR - CURSOS =====")
        for numero, (texto, _) in OPCOES.items():
            print(f"{numero} - {texto}")
        print("0 - Sair")
        escolha = input("Opção: ").strip()

        if escolha == "0":
            print("Até logo!")
            break
        if escolha not in OPCOES:
            print("Opção inválida.")
            continue
        try:
            OPCOES[escolha][1]()       # chama a função escolhida
        except requests.exceptions.ConnectionError:
            print("\n!! Não consegui ligar ao servidor. "
                  "Está a correr 'python Servidor.py' noutro terminal?")
        except requests.exceptions.Timeout:
            print("\n!! O servidor demorou demasiado a responder.")


if __name__ == "__main__":
    menu()


