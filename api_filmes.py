from flask import Flask, jsonify

app = Flask(__name__)

filmes = [
    {"id": 1, "nome": "pantera negra"},
    {"id": 2, "nome": "vingadores"},
    {"id": 3, "nome": "carros 2"}
]

@app.route("/filmes", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de filmes - Acesse/filmes"})

@app.route("/filmes", methods=["GET"])
def listar_filmes(): 
    return jsonify (filmes)

if __name__ == "__main__":
 app.run(port=5001)