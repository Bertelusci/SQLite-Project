
# Importa a classe Flask da biblioteca flask

# É esta classe que permite criar o servidor web
from flask import Flask


# Cria a aplicação Flask
# __name__ identifica o ficheiro Python onde a aplicação está definida
app = Flask(__name__)


# Define uma rota (URL) para a página inicial
# Quando alguém acede a http://localhost:5000/, esta função é executada
@app.get("/")


# Define a função que será executada quando a rota "/" for chamada
def home():

    return "Olá, Flask!" # mensagem ao navegador (browser)

