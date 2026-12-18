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
    dados = request.get_json()
    nome = dados.get("Nome")
    id_subcontratado = dados.get("Id_Tiposubcontratado")
    id_tipo = dados.get("Id_Tipofuncionario")
        if not nome:
        return {"erro": "O nome é obrigatório"}, 400
    conn = ligar_bd()
    cur = conn.cursor()
    cur.execute("INSERT INTO Funcionario (Nome, Id_Tiposubcontratado, Id_Tipofuncionario) VALUES (?, ?, ?)", (nome, id_subcontratado, id_tipo)
    )
    conn.commit()
    id_funcionario = cur.lastrowid
    conn.close()
    return{
        "Id_Funcionario": id_funcionario,
        "Nome": nome, 
        "Id_Tiposubcontratado": id_subcontratado,
        "Id_Tipofuncionario": id_tipo
    }, 201


if __name__ == "__main__":
    app.run()