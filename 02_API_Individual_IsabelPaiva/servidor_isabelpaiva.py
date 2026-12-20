from flask import Flask, request
import sqlite3

app = Flask(__name__)

def ligar_bd():
    conn = sqlite3.connect('escola_final.db')
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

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
            conn-close()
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

if __name__ == "__main__":
    app.run()