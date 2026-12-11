from flasgger import Swagger
from flask import Flask, jsonify, request

app = Flask(__name__)
# Exibe acentos normalmente nas respostas JSON (ex.: "não" em vez de "não")
app.json.ensure_ascii = False
# Mantém os campos na ordem em que foram definidos (id, titulo, ..., status)
app.json.sort_keys = False

# ---------------------------------------------------------------------------
# Documentação com Flasgger (Swagger 2.0)
#   Interface:      /apidocs/
#   Especificação:  /apispec_1.json
# ---------------------------------------------------------------------------
app.config["SWAGGER"] = {
    "title": "API de Chamados de Suporte",
    "uiversion": 3,
}

template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": (
            "API para cadastro, listagem, consulta, atualização e exclusão "
            "de chamados de suporte. Os dados são mantidos em memória e são "
            "perdidos quando o servidor é reiniciado."
        ),
        "version": "0.3.0",
    },
    "consumes": ["application/json"],
    "produces": ["application/json"],
    "tags": [
        {"name": "Status", "description": "Verificação de funcionamento da API"},
        {"name": "Chamados", "description": "Operações de CRUD de chamados de suporte"},
    ],
    "definitions": {
        "Mensagem": {
            "type": "object",
            "properties": {
                "mensagem": {"type": "string", "example": "Chamado não encontrado"}
            },
        },
        "NovoChamado": {
            "type": "object",
            "required": ["titulo", "descricao", "solicitante", "prioridade"],
            "properties": {
                "titulo": {
                    "type": "string",
                    "description": "Resumo do problema",
                    "example": "Impressora sem conexão",
                },
                "descricao": {
                    "type": "string",
                    "description": "Descrição detalhada do problema",
                    "example": "A impressora do laboratório não aparece na rede.",
                },
                "solicitante": {
                    "type": "string",
                    "description": "Nome de quem abriu o chamado",
                    "example": "Ana",
                },
                "prioridade": {
                    "type": "string",
                    "description": "Prioridade do chamado (ex.: baixa, media, alta)",
                    "example": "media",
                },
            },
        },
        "AtualizacaoChamado": {
            "type": "object",
            "required": ["titulo", "descricao", "solicitante", "status", "prioridade"],
            "properties": {
                "titulo": {
                    "type": "string",
                    "description": "Resumo do problema",
                    "example": "Impressora sem conexão (urgente)",
                },
                "descricao": {
                    "type": "string",
                    "description": "Descrição detalhada do problema",
                    "example": "A impressora do laboratório continua fora da rede.",
                },
                "solicitante": {
                    "type": "string",
                    "description": "Nome de quem abriu o chamado",
                    "example": "Ana",
                },
                "status": {
                    "type": "string",
                    "description": "Situação do chamado (ex.: aberto, em_andamento, fechado)",
                    "example": "em_andamento",
                },
                "prioridade": {
                    "type": "string",
                    "description": "Prioridade do chamado (ex.: baixa, media, alta)",
                    "example": "alta",
                },
            },
        },
        "Chamado": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "description": "Identificador gerado pela API",
                    "example": 1,
                },
                "titulo": {"type": "string", "example": "Impressora sem conexão"},
                "descricao": {
                    "type": "string",
                    "example": "A impressora do laboratório não aparece na rede.",
                },
                "solicitante": {"type": "string", "example": "Ana"},
                "prioridade": {"type": "string", "example": "media"},
                "status": {"type": "string", "example": "aberto"},
            },
        },
    },
}

swagger = Swagger(app, template=template)

# ---------------------------------------------------------------------------
# Armazenamento em memória: os dados são perdidos ao reiniciar o servidor
# ---------------------------------------------------------------------------
chamados = []
proximo_id = 1

CAMPOS_EDITAVEIS = ["titulo", "descricao", "solicitante", "status", "prioridade"]


def buscar_por_id(id):
    for chamado in chamados:
        if chamado["id"] == id:
            return chamado
    return None


def chamado_nao_encontrado():
    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.errorhandler(404)
def rota_nao_encontrada(erro):
    # Mantém as respostas em JSON também para rotas ou IDs inválidos
    # (ex.: /chamados/abc, que não corresponde a um ID inteiro)
    return jsonify({"mensagem": "Recurso não encontrado"}), 404


# ---------------------------------------------------------------------------
# Rotas
# ---------------------------------------------------------------------------
@app.get("/")
def index():
    """Verifica se a API está em funcionamento.
    ---
    tags:
      - Status
    summary: Rota inicial da API
    description: Retorna uma mensagem confirmando que a API está no ar.
    produces:
      - application/json
    responses:
      200:
        description: API em funcionamento
        schema:
          $ref: '#/definitions/Mensagem'
        examples:
          application/json:
            mensagem: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
    """Cadastra um novo chamado.
    ---
    tags:
      - Chamados
    summary: Cadastrar chamado
    description: >
      Cadastra um novo chamado de suporte. A API gera um `id` inteiro e
      único durante a execução e define o `status` inicial como `aberto`.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: body
        description: Dados do chamado a ser cadastrado
        required: true
        schema:
          $ref: '#/definitions/NovoChamado'
    responses:
      201:
        description: Chamado criado com sucesso
        schema:
          $ref: '#/definitions/Chamado'
    """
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
    """Lista todos os chamados.
    ---
    tags:
      - Chamados
    summary: Listar chamados
    description: >
      Retorna um array com todos os chamados cadastrados. Quando não há
      chamados, retorna um array vazio (`[]`).
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados (pode ser vazia)
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:id>")
def buscar_chamado(id):
    """Consulta um chamado pelo identificador.
    ---
    tags:
      - Chamados
    summary: Consultar chamado por ID
    description: Retorna os dados do chamado cujo `id` foi informado no caminho.
    produces:
      - application/json
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
    """
    chamado = buscar_por_id(id)
    if chamado is None:
        return chamado_nao_encontrado()

    return jsonify(chamado), 200


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """Atualiza um chamado existente.
    ---
    tags:
      - Chamados
    summary: Atualizar chamado
    description: >
      Atualiza os campos editáveis (`titulo`, `descricao`, `solicitante`,
      `status` e `prioridade`) do chamado informado no caminho. O `id` é
      preservado. A operação não cria um novo chamado nem altera outros
      registros.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: Identificador do chamado a ser atualizado
      - in: body
        name: body
        description: Novos dados do chamado
        required: true
        schema:
          $ref: '#/definitions/AtualizacaoChamado'
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
    """
    chamado = buscar_por_id(id)
    if chamado is None:
        return chamado_nao_encontrado()

    dados = request.get_json()

    # Atualiza apenas os campos editáveis; o "id" nunca é alterado
    for campo in CAMPOS_EDITAVEIS:
        if campo in dados:
            chamado[campo] = dados[campo]

    return jsonify(chamado), 200


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """Exclui um chamado.
    ---
    tags:
      - Chamados
    summary: Excluir chamado
    description: Remove o chamado informado no caminho. Em caso de sucesso, a resposta não possui corpo.
    produces:
      - application/json
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: Identificador do chamado a ser excluído
    responses:
      204:
        description: Chamado excluído com sucesso (sem corpo na resposta)
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
    """
    chamado = buscar_por_id(id)
    if chamado is None:
        return chamado_nao_encontrado()

    chamados.remove(chamado)

    return "", 204
