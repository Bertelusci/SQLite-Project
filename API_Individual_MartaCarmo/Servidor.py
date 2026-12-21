# Servidor.py  -  SERVIDOR REST (Flask)  -  Parte: CURSOS
#
# Papel deste ficheiro: ficar À ESPERA de pedidos HTTP, ir buscar/alterar
# dados à base de dados SQLite e DEVOLVER a resposta em JSON.
#
# Fluxo:  cliente.py --HTTP--> Servidor.py --SQL--> escola_final.db
#                    <--JSON--              <--dados--
# As queries NÃO estão aqui: estão em ficheiros à parte (Querie1.sql, ...)
# e a função queries() lê o ficheiro e executa-o.



import sqlite3    # biblioteca para falar com o SQLite
from pathlib import Path     # para construir caminhos de ficheiros
from flask import Flask, request, jsonify, abort, make_response


# Criar a aplicação Flask

app = Flask(__name__)
app.json.ensure_ascii = False       # mostra "Programação" e não "Programa\u00e7\u00e3o"


# Configuração (nome da base de dados e onde estão as queries)

BASE_DIR = Path(__file__).resolve().parent     # pasta onde está este ficheiro
DB_FILE = BASE_DIR / "escola_final.db"         # base de dados SQLite do grupo
PASTA_QUERIES = BASE_DIR                       # Querie1.sql, ... ficam ao lado deste ficheiro
MODALIDADES = ("Presencial", "Remoto")         # valores que existem na BD



# Ligação à base de dados + função queries()

def queries(ficheiro, parametros=None, modo="todos"):
    """Lê um ficheiro .sql (ex. Querie1.sql) e executa-o na base de dados.

    ficheiro   : nome do ficheiro, ex. "Querie1.sql"
    parametros : dicionário com os valores, ex. {"id": 3}
    modo       : "um"     -> devolve 1 linha (dicionário) ou None
                 "todos"  -> devolve lista de linhas (SELECT)
                 "escrita"-> INSERT/UPDATE/DELETE: faz commit e devolve
                             {"linhas": nº de linhas afetadas, "ultimo_id": id criado}
    """
    if not DB_FILE.exists():
        # sem esta verificação o SQLite criava uma BD vazia sem avisar
        raise FileNotFoundError(f"Base de dados não encontrada: {DB_FILE}")

    sql = (PASTA_QUERIES / ficheiro).read_text(encoding="utf-8")   # lê o .sql

    conn = sqlite3.connect(DB_FILE)    # abre a ligação
    conn.row_factory = sqlite3.Row    # linhas acessíveis por nome da coluna
    conn.execute("PRAGMA foreign_keys = ON")    # o SQLite só respeita FKs se pedirmos
    try:
        cursor = conn.execute(sql, parametros or {})   # executa a query
        if modo == "um":
            linha = cursor.fetchone()
            return dict(linha) if linha else None
        if modo == "todos":
            return [dict(linha) for linha in cursor.fetchall()]
        conn.commit()     # grava as alterações
        return {"linhas": cursor.rowcount, "ultimo_id": cursor.lastrowid}
    finally:
        conn.close()    # fecha a ligação



# Validação dos dados que chegam do cliente (devolve 400 se mal)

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
        abort(400)  # nome é obrigatório
    if tipo is not None and not isinstance(tipo, str):
        abort(400)
    if isinstance(duracao, bool) or not isinstance(duracao, int) or duracao < 1:
        abort(400)    # duração: inteiro >= 1
    if modalidade not in MODALIDADES:
        abort(400)    # só Presencial/Remoto

    return {"nome": nome.strip(), "tipo": tipo, "duracao": duracao, "modalidade": modalidade}



# Rotas (cada uma = verbo HTTP + endereço + Querie)


# GET /cursos/3  ->  Querie1 (SELECT)
@app.get("/cursos/<int:id_curso>")
def obter_curso(id_curso):
    curso = queries("Querie1.sql", {"id": id_curso}, modo="um")
    if curso is None:
        abort(404)     # não existe
    return jsonify(curso)  # 200 + JSON


# POST /cursos  ->  Querie2 (INSERT)
@app.post("/cursos")
def criar_curso():
    dados = validar_curso()
    resultado = queries("Querie2.sql", dados, modo="escrita")
    curso = queries("Querie1.sql", {"id": resultado["ultimo_id"]}, modo="um")
    resposta = make_response(jsonify(curso), 201)    # 201 = criado
    resposta.headers["Location"] = f"/cursos/{curso['id_curso']}"
    return resposta


# PUT /cursos/3  ->  Querie3 (UPDATE)
@app.put("/cursos/<int:id_curso>")
def atualizar_curso(id_curso):
    dados = validar_curso()
    dados["id"] = id_curso
    resultado = queries("Querie3.sql", dados, modo="escrita")
    if resultado["linhas"] == 0:
        abort(404)    # nenhum curso foi alterado
    return jsonify(queries("Querie1.sql", {"id": id_curso}, modo="um"))


# DELETE /cursos/3  ->  Querie4 (DELETE)
@app.delete("/cursos/<int:id_curso>")
def apagar_curso(id_curso):
    resultado = queries("Querie4.sql", {"id": id_curso}, modo="escrita")
    if resultado["linhas"] == 0:
        abort(404)
    return "", 204    # 204 = sucesso sem conteúdo


# GET /cursos/estatisticas/modalidade  ->  Querie5 (COUNT/SUM/AVG + GROUP BY)
@app.get("/cursos/estatisticas/modalidade")
def estatisticas_modalidade():
    return jsonify(queries("Querie5.sql", modo="todos"))


# Erros em JSON (em vez da página HTML por defeito)

@app.errorhandler(400)
def pedido_invalido(erro):
    return jsonify({"error": "Bad Request"}), 400

@app.errorhandler(404)
def nao_encontrado(erro):
    return jsonify({"error": "Not Found"}), 404

@app.errorhandler(sqlite3.IntegrityError) # ex. apagar curso com turmas
def conflito(erro):
    return jsonify({"error": "Conflict: existem registos associados"}), 409

@app.errorhandler(Exception)   # qualquer outro erro inesperado
def erro_interno(erro):
    if hasattr(erro, "code") and erro.code and erro.code < 500:
        return erro   # deixa passar 405, etc.
    return jsonify({"error": "Internal Server Error", "detalhe": str(erro)}), 500


# Arrancar o servidor (python Servidor.py)
if __name__ == "__main__":
    app.run(debug=True)     # http://localhost:50