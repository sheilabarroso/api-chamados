import os
import sqlite3

import click
from flasgger import Swagger
from flask import Flask, g, jsonify, request

app = Flask(__name__, instance_relative_config=True)
# Exibe acentos normalmente nas respostas JSON (ex.: "não" em vez de "não")
app.json.ensure_ascii = False
# Mantém os campos na ordem em que foram definidos (id, titulo, ..., status)
app.json.sort_keys = False

# O arquivo do banco fica na pasta instance/ (ignorada pelo Git)
app.config["DATABASE"] = os.path.join(app.instance_path, "chamados.sqlite")

# ---------------------------------------------------------------------------
# Banco de dados (SQLite)
# ---------------------------------------------------------------------------
CAMPOS_CADASTRO = ["titulo", "descricao", "solicitante", "prioridade"]
CAMPOS_ATUALIZACAO = ["titulo", "descricao", "solicitante", "prioridade", "status"]


def get_db():
    """Abre (uma vez por requisição) a conexão com o banco."""
    if "db" not in g:
        os.makedirs(app.instance_path, exist_ok=True)
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(erro=None):
    """Fecha a conexão ao final de cada requisição."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Cria as tabelas definidas em schema.sql sem apagar dados existentes."""
    db = get_db()
    with app.open_resource("schema.sql") as arquivo:
        db.executescript(arquivo.read().decode("utf-8"))
    db.commit()


@app.cli.command("init-db")
def init_db_command():
    """Inicializa o banco de dados (cria a tabela se ainda não existir)."""
    init_db()
    click.echo(f"Banco de dados inicializado em {app.config['DATABASE']}")


def linha_para_dict(linha):
    return {
        "id": linha["id"],
        "titulo": linha["titulo"],
        "descricao": linha["descricao"],
        "solicitante": linha["solicitante"],
        "prioridade": linha["prioridade"],
        "status": linha["status"],
    }


def buscar_por_id(id):
    linha = get_db().execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status"
        " FROM chamados WHERE id = ?",
        (id,),
    ).fetchone()
    return linha_para_dict(linha) if linha is not None else None


# ---------------------------------------------------------------------------
# Validações
# ---------------------------------------------------------------------------
def validar(dados, campos):
    """Retorna uma mensagem de erro ou None se os dados forem válidos."""
    if not isinstance(dados, dict):
        return "O corpo da requisição deve ser um objeto JSON."

    faltando = [c for c in campos if c not in dados]
    if faltando:
        return "Campos obrigatórios ausentes: " + ", ".join(faltando) + "."

    invalidos = [
        c for c in campos if not isinstance(dados[c], str) or not dados[c].strip()
    ]
    if invalidos:
        return "Campos devem ser textos não vazios: " + ", ".join(invalidos) + "."

    return None


def erro(mensagem, status):
    return jsonify({"mensagem": mensagem}), status


def chamado_nao_encontrado():
    return erro("Chamado não encontrado", 404)


@app.errorhandler(404)
def rota_nao_encontrada(e):
    # Mantém as respostas em JSON também para rotas ou IDs inválidos
    # (ex.: /chamados/abc, que não corresponde a um ID inteiro)
    return erro("Recurso não encontrado", 404)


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
            "de chamados de suporte. Os dados são persistidos em um banco "
            "SQLite e permanecem disponíveis após reiniciar a API."
        ),
        "version": "0.4.0",
    },
    "consumes": ["application/json"],
    "produces": ["application/json"],
    "tags": [
        {"name": "Status", "description": "Verificação de funcionamento da API"},
        {"name": "Chamados", "description": "Operações de CRUD de chamados de suporte (SQLite)"},
    ],
    "definitions": {
        "Mensagem": {
            "type": "object",
            "properties": {
                "mensagem": {"type": "string", "example": "Chamado não encontrado"}
            },
        },
        "Erro": {
            "type": "object",
            "properties": {
                "mensagem": {
                    "type": "string",
                    "example": "Campos obrigatórios ausentes: prioridade.",
                }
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
            "required": ["titulo", "descricao", "solicitante", "prioridade", "status"],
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
                "prioridade": {
                    "type": "string",
                    "description": "Prioridade do chamado (ex.: baixa, media, alta)",
                    "example": "alta",
                },
                "status": {
                    "type": "string",
                    "description": "Situação do chamado (ex.: aberto, em_andamento, fechado)",
                    "example": "em_andamento",
                },
            },
        },
        "Chamado": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "description": "Identificador gerado pelo banco de dados",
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
      Cadastra um novo chamado no banco SQLite. O banco gera o `id` e o
      `status` inicial é definido como `aberto`. Os quatro campos são
      obrigatórios e devem ser textos não vazios.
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
      400:
        description: Corpo inválido (não é objeto JSON, campo ausente ou vazio)
        schema:
          $ref: '#/definitions/Erro'
    """
    dados = request.get_json(silent=True)
    mensagem = validar(dados, CAMPOS_CADASTRO)
    if mensagem:
        return erro(mensagem, 400)

    db = get_db()
    cursor = db.execute(
        "INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)"
        " VALUES (?, ?, ?, ?, ?)",
        (
            dados["titulo"],
            dados["descricao"],
            dados["solicitante"],
            dados["prioridade"],
            "aberto",
        ),
    )
    db.commit()

    return jsonify(buscar_por_id(cursor.lastrowid)), 201


@app.get("/chamados")
def listar_chamados():
    """Lista todos os chamados.
    ---
    tags:
      - Chamados
    summary: Listar chamados
    description: >
      Consulta o banco e retorna um array com todos os chamados, ordenados
      pelo `id`. Quando não há chamados, retorna um array vazio (`[]`).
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
    linhas = get_db().execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status"
        " FROM chamados ORDER BY id"
    ).fetchall()
    return jsonify([linha_para_dict(linha) for linha in linhas]), 200


@app.get("/chamados/<int:id>")
def buscar_chamado(id):
    """Consulta um chamado pelo identificador.
    ---
    tags:
      - Chamados
    summary: Consultar chamado por ID
    description: Retorna do banco o chamado cujo `id` foi informado no caminho.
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
      Atualiza no banco os campos `titulo`, `descricao`, `solicitante`,
      `prioridade` e `status` do chamado informado no caminho. Os cinco
      campos são obrigatórios e devem ser textos não vazios. O `id` é
      preservado e nenhum outro chamado é alterado.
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
      400:
        description: Corpo inválido (não é objeto JSON, campo ausente ou vazio)
        schema:
          $ref: '#/definitions/Erro'
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
    """
    if buscar_por_id(id) is None:
        return chamado_nao_encontrado()

    dados = request.get_json(silent=True)
    mensagem = validar(dados, CAMPOS_ATUALIZACAO)
    if mensagem:
        return erro(mensagem, 400)

    db = get_db()
    db.execute(
        "UPDATE chamados"
        " SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?"
        " WHERE id = ?",
        (
            dados["titulo"],
            dados["descricao"],
            dados["solicitante"],
            dados["prioridade"],
            dados["status"],
            id,
        ),
    )
    db.commit()

    return jsonify(buscar_por_id(id)), 200


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """Exclui um chamado.
    ---
    tags:
      - Chamados
    summary: Excluir chamado
    description: >
      Remove do banco o chamado informado no caminho. Em caso de sucesso,
      a resposta não possui corpo.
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
    db = get_db()
    cursor = db.execute("DELETE FROM chamados WHERE id = ?", (id,))
    db.commit()

    if cursor.rowcount == 0:
        return chamado_nao_encontrado()

    return "", 204
