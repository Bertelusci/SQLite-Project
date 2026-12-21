import sqlite3
from flask import Flask, jsonify, request, abort, make_response
from flask_cors import CORS
from conexao import ligar_bd
from pathlib import Path

# Criar a aplicação Flask
app = Flask(__name__)
CORS(app)  # Habilitar CORS para permitir requisições de diferentes origens 
PASTA_QUERIES = Path(__file__).resolve().parent / "queries_cursos" #Leitura do caminho para a pasta e modalidades queries_cursos(marta)
MODALIDADES = ("Presencial", "Remoto") #Define as modalidades de cursos disponíveis(marta)

def queries(ficheiro, parametros=None, modo="todos"):
    sql = (PASTA_QUERIES / ficheiro).read_text(encoding="utf-8")

    conn = ligar_bd()

    try:
        cursor = conn.execute(sql, parametros or {})

        if modo == "um":
            linha = cursor.fetchone()
            return dict(linha) if linha else None

        if modo == "todos":
            return [dict(linha) for linha in cursor.fetchall()]

        conn.commit()
        return {"linhas": cursor.rowcount, "ultimo_id": cursor.lastrowid}

    finally:
        conn.close()


def validar_curso():
    if not request.is_json:
        abort(400)

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        abort(400)

    nome = dados.get("nome")
    tipo = dados.get("tipo")
    duracao = dados.get("duracao")
    modalidade = dados.get("modalidade")

    if not isinstance(nome, str) or not nome.strip():
        abort(400)

    if tipo is not None and not isinstance(tipo, str):
        abort(400)

    if isinstance(duracao, bool) or not isinstance(duracao, int) or duracao < 1:
        abort(400)

    if modalidade not in MODALIDADES:
        abort(400)

    return {"nome": nome.strip(), "tipo": tipo, "duracao": duracao, "modalidade": modalidade}

    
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

#servidor_isabelpaiva
@app.route("/funcionarios", methods=["GET"])
def consultar_funcionarios():
    conn = ligar_bd()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Funcionario")
    rows = [dict(row) for row in cur.fetchall()]
    conn.close()
    return rows

@app.route("/funcionarios", methods=["POST"])
def criar_funcionario():
    if not request.is_json:
         return {"erro": "Pedido inválido"}, 400
    
    dados = request.get_json()
    nome = dados.get("Nome")
    id_subcontratado = dados.get("Id_Tiposubcontratado")
    id_tipo = dados.get("Id_Tipofuncionario")

    if not nome:
        return {"erro": "O nome é obrigatório"}, 400
    
    conn = ligar_bd()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO Funcionario (Nome, Id_Tiposubcontratado, Id_Tipofuncionario) VALUES (?, ?, ?)",
            (nome, id_subcontratado, id_tipo)
        )
        conn.commit()
        id_funcionario = cur.lastrowid

    except sqlite3.IntegrityError:
        conn.close()
        return {"erro": "Dados inválidos"}, 400

    except sqlite3.IntegrityError:
            conn.close()
            return {"erro": "Erro interno do servidor"}, 500

    conn.close()
    return {
        "Id_Funcionario": id_funcionario,
        "Nome": nome,
        "Id_Tiposubcontratado": id_subcontratado,
        "Id_Tipofuncionario": id_tipo
    }, 201    

@app.route("/funcionarios/<int:Id_Funcionario>", methods=["PUT"])
def atualizar_funcionario(Id_Funcionario):
    if not request.is_json:
        return {"erro": "Pedido inválido"}, 400

    dados = request.get_json()
    nome = dados.get("Nome")
    id_tiposubcontratado = dados.get("Id_Tiposubcontratado")
    id_tipofuncionario = dados.get("Id_Tipofuncionario")

    if not nome:
        return {"erro": "O nome é obrigatório"}, 400

    conn = ligar_bd()
    cur = conn.cursor()
    try:
        cur.execute(
            "UPDATE Funcionario SET Nome = ?, Id_Tiposubcontratado = ?, Id_Tipofuncionario = ? WHERE Id_Funcionario = ?", (nome, id_tiposubcontratado, id_tipofuncionario, Id_Funcionario)
            )

        if cur.rowcount == 0:
            conn.close()
            return {"erro:":"Funcionário não encontrado"}, 400

        conn.commit()

    except sqlite3.IntegrityError:
        conn.close()
        return {"erro": "Dados inválidos"}, 400

    except sqlite3.Error:
        conn.close()
        return {"erro": "Erro interno do servidor"}, 500

        conn.close()

    return {
        "Id_Funcionario": Id_Funcionario,
        "Nome": nome,
        "Id_Tiposubcontratado": id_tiposubcontratado,
        "Id_Tipofuncionario": id_tipofuncionario
    }, 200

@app.route("/funcionarios/<int:Id_Funcionario>", methods=["DELETE"])
def eliminar_funcionario(Id_Funcionario):
    conn = ligar_bd()
    cur = conn.cursor()

    try:
        cur.execute(
            "DELETE FROM Funcionario WHERE Id_Funcionario = ?", (Id_Funcionario,)
        )

        if cur.rowcount == 0:
            conn.close()
            return {"erro": "Funcionário não encontrado"}, 404
        
        conn.commit()

    except sqlite3.IntegrityError:
        conn.close()
        return {"erro": "Funcionário associado a cursos ou turmas"}, 409

    except sqlite3.Error:
        conn.close()
        return {"erro": "Erro interno do servidor"}, 500

    conn.close()
    return '', 204

#OPERAÇÕES DA MARTA — CURSOS
#GET
@app.get("/cursos/<int:id_curso>")
def obter_curso(id_curso):
    curso = queries("Querie1.sql", {"id": id_curso}, modo="um")
    if curso is None:
        abort(404)
    return jsonify(curso)


#POST
@app.post("/cursos")
def criar_curso():
    dados = validar_curso()
    resultado = queries("Querie2.sql", dados, modo="escrita")
    curso = queries("Querie1.sql", {"id": resultado["ultimo_id"]}, modo="um")
    resposta = make_response(jsonify(curso), 201)
    resposta.headers["Location"] = f"/cursos/{curso['id_curso']}"
    return resposta


#PUT
@app.put("/cursos/<int:id_curso>")
def atualizar_curso(id_curso):
    dados = validar_curso()
    dados["id"] = id_curso
    resultado = queries("Querie3.sql", dados, modo="escrita")
    if resultado["linhas"] == 0:
        abort(404)
    return jsonify(queries("Querie1.sql", {"id": id_curso}, modo="um"))


#DELETE
@app.delete("/cursos/<int:id_curso>")
def apagar_curso(id_curso):
    resultado = queries("Querie4.sql", {"id": id_curso}, modo="escrita")
    if resultado["linhas"] == 0:
        abort(404)
    return "", 204

#OPERAÇÃO ESTATÍSTICA DE GRUPO
@app.route("/estatisticas/cursos", methods=["GET"])
def estatisticas_cursos():

    sql = (Path(__file__).resolve().parent / "queries_grupo.sql").read_text(encoding="utf-8")

    conn = ligar_bd()
    cur = conn.cursor()
    cur.execute(sql)

    rows = [dict(row) for row in cur.fetchall()]

    conn.close()

    return jsonify(rows), 200

# Iniciar o servidor
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
