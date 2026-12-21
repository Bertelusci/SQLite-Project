import sqlite3
from flask import Flask, jsonify, request
from flask_cors import CORS
from conexao import ligar_bd


# Criar a aplicação Flask
app = Flask(__name__)
CORS(app)  # Habilitar CORS para permitir requisições de diferentes origens 


# GET: consultar todos os alunos
@app.route("/alunos", methods=["GET"])
def listar_alunos():

    conexao = ligar_bd()

    alunos = conexao.execute(
        "SELECT * FROM Aluno ORDER BY Nome ASC"
    ).fetchall()

    conexao.close()

    resultado = [dict(aluno) for aluno in alunos]

    return jsonify(resultado), 200


# GET: consultar um aluno pelo seu ID
@app.route("/alunos/<int:id>", methods=["GET"])
def consultar_aluno(id):

    conexao = ligar_bd()

    aluno = conexao.execute(
        "SELECT * FROM Aluno WHERE Id_Aluno = ?",
        (id,)
    ).fetchone()

    conexao.close()

    if aluno is None:
        return jsonify({"erro": "Aluno não encontrado"}), 404

    return jsonify(dict(aluno)), 200


# POST: criar um novo aluno
@app.route("/alunos", methods=["POST"])
def criar_aluno():

    dados = request.get_json(silent=True)

    # Verificar se foi enviado JSON
    if not isinstance(dados, dict):
        return jsonify({"erro": "É necessário enviar dados em formato JSON"}), 400

    # Verificar se todos os campos obrigatórios existem
    campos_obrigatorios = ["nome", "data_nascimento", "id_turma"]

    for campo in campos_obrigatorios:
        if campo not in dados or dados[campo] is None:
            return jsonify({"erro": f"O campo {campo} é obrigatório"}), 400

    # Validar os dados recebidos
    nome = dados["nome"]
    data_nascimento = dados["data_nascimento"]
    id_turma = dados["id_turma"]

    if not isinstance(nome, str) or not nome.strip():
        return jsonify({"erro": "O nome é inválido"}), 400

    if not isinstance(data_nascimento, str) or not data_nascimento.strip():
        return jsonify({"erro": "A data de nascimento é inválida"}), 400

    if isinstance(id_turma, bool) or not isinstance(id_turma, int):
        return jsonify({"erro": "O ID da turma deve ser um número inteiro"}), 400

    conexao = ligar_bd()

    try:
        cursor = conexao.execute(
            """
            INSERT INTO Aluno (Nome, Data_Nascimento, Id_Turma)
            VALUES (?, ?, ?)
            """,
            (nome.strip(), data_nascimento.strip(), id_turma)
        )

        novo_id = cursor.lastrowid
        conexao.commit()

        aluno = conexao.execute(
            "SELECT * FROM Aluno WHERE Id_Aluno = ?",
            (novo_id,)
        ).fetchone()

        return jsonify(dict(aluno)), 201

    except sqlite3.IntegrityError:
        conexao.rollback()
        return jsonify({"erro": "Não foi possível criar o aluno. Verifica se a turma existe."}), 400

    finally:
        conexao.close()


# PUT: atualizar os dados de um aluno
@app.route("/alunos/<int:id>", methods=["PUT"])
def atualizar_aluno(id):

    dados = request.get_json(silent=True)

    # Verificar se foi enviado JSON
    if not isinstance(dados, dict):
        return jsonify({"erro": "É necessário enviar dados em formato JSON"}), 400

    # Verificar os campos obrigatórios
    campos_obrigatorios = ["nome", "data_nascimento", "id_turma"]

    for campo in campos_obrigatorios:
        if campo not in dados or dados[campo] is None:
            return jsonify({"erro": f"O campo {campo} é obrigatório"}), 400

    # Validar os dados recebidos
    nome = dados["nome"]
    data_nascimento = dados["data_nascimento"]
    id_turma = dados["id_turma"]

    if not isinstance(nome, str) or not nome.strip():
        return jsonify({"erro": "O nome é inválido"}), 400

    if not isinstance(data_nascimento, str) or not data_nascimento.strip():
        return jsonify({"erro": "A data de nascimento é inválida"}), 400

    if isinstance(id_turma, bool) or not isinstance(id_turma, int):
        return jsonify({"erro": "O ID da turma deve ser um número inteiro"}), 400

    conexao = ligar_bd()

    try:
        # Verificar se o aluno existe
        aluno = conexao.execute(
            "SELECT * FROM Aluno WHERE Id_Aluno = ?",
            (id,)
        ).fetchone()

        if aluno is None:
            return jsonify({"erro": "Aluno não encontrado"}), 404

        # Atualizar os dados do aluno
        conexao.execute(
            """
            UPDATE Aluno
            SET Nome = ?, Data_Nascimento = ?, Id_Turma = ?
            WHERE Id_Aluno = ?
            """,
            (nome.strip(), data_nascimento.strip(), id_turma, id)
        )

        conexao.commit()

        # Consultar os dados atualizados
        aluno_atualizado = conexao.execute(
            "SELECT * FROM Aluno WHERE Id_Aluno = ?",
            (id,)
        ).fetchone()

        return jsonify(dict(aluno_atualizado)), 200

    except sqlite3.IntegrityError:
        conexao.rollback()
        return jsonify({"erro": "Não foi possível atualizar o aluno. Verifica se a turma existe."}), 400

    finally:
        conexao.close()


# DELETE: eliminar um aluno
@app.route("/alunos/<int:id>", methods=["DELETE"])
def eliminar_aluno(id):

    conexao = ligar_bd()

    try:
        # Verificar se o aluno existe
        aluno = conexao.execute(
            "SELECT * FROM Aluno WHERE Id_Aluno = ?",
            (id,)
        ).fetchone()

        if aluno is None:
            return jsonify({"erro": "Aluno não encontrado"}), 404

        # Verificar se existem telefones associados ao aluno
        telefones = conexao.execute(
            "SELECT * FROM TelefoneAluno WHERE Id_Aluno = ?",
            (id,)
        ).fetchone()

        if telefones is not None:
            return jsonify({
                "erro": "Não é possível eliminar este aluno porque existem telefones associados."
            }), 409

        # Eliminar o aluno
        conexao.execute(
            "DELETE FROM Aluno WHERE Id_Aluno = ?",
            (id,)
        )

        conexao.commit()

        # Resposta 204: eliminação concluída, sem conteúdo
        return "", 204

    finally:
        conexao.close()


# Iniciar o servidor
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
