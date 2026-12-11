from flask import Flask, jsonify, request

app = Flask(__name__)
# Exibe acentos normalmente nas respostas JSON (ex.: "não" em vez de "não")
app.json.ensure_ascii = False
# Mantém os campos na ordem em que foram definidos (id, titulo, ..., status)
app.json.sort_keys = False

# Armazenamento em memória: os dados são perdidos ao reiniciar o servidor
chamados = []
proximo_id = 1


@app.get("/")
def index():
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    proximo_id += 1

    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    return jsonify(chamados), 200


@app.get("/chamados/<id>")
def buscar_chamado(id):
    # Um id que não é número inteiro (ex.: /chamados/abc) também não existe
    if id.isdigit():
        for chamado in chamados:
            if chamado["id"] == int(id):
                return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404
