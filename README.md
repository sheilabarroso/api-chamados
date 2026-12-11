# API de Chamados de Suporte

## Estudante

**Nome completo:** Sheila Matias Barroso

## Objetivo do projeto

Desenvolver uma API de chamados de suporte utilizando Python e Flask, com o ambiente e as dependências gerenciados pelo `uv`.

Nesta etapa (semana 03), a API oferece o **CRUD completo** de chamados: **cadastrar**, **listar**, **consultar por identificador**, **atualizar** e **excluir**. Todas as operações estão documentadas com **Flasgger** (Swagger 2.0) e foram testadas pela Swagger UI. O registro dos testes está em [`TESTES.md`](TESTES.md).

Os dados ficam armazenados **em memória** (em uma lista Python), por isso são perdidos quando o servidor é reiniciado. Esse comportamento é esperado nesta etapa, que não utiliza banco de dados.

## Tecnologias

- Python
- Flask
- Flasgger (documentação Swagger 2.0)
- uv (ambiente e dependências)

## Pré-requisitos

- [uv](https://docs.astral.sh/uv/) instalado. Caso não tenha:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Instalação das dependências

Na pasta do projeto, execute:

```bash
uv sync --locked
```

Esse comando cria o ambiente virtual `.venv` e instala exatamente as versões registradas no `uv.lock` (Flask e Flasgger).

## Execução da aplicação

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A aplicação ficará disponível em `http://localhost:5000`. No GitHub Codespaces, a porta `5000` aparece na aba **Portas (Ports)** e pode ser aberta no navegador.

## Documentação da API (Swagger)

Com a aplicação em execução, acesse:

| Recurso                          | Endereço                                  |
|----------------------------------|-------------------------------------------|
| Swagger UI (documentação e testes) | `http://localhost:5000/apidocs/`        |
| Especificação JSON (Swagger 2.0)   | `http://localhost:5000/apispec_1.json`  |

Na Swagger UI, abra uma operação, clique em **Try it out**, preencha o `id` e/ou o corpo JSON e clique em **Execute** para testá-la.

## Endpoints

| Método | Rota             | Descrição                          | Status de sucesso |
|--------|------------------|------------------------------------|-------------------|
| GET    | `/`              | Verifica se a API está funcionando | 200               |
| POST   | `/chamados`      | Cadastra um novo chamado           | 201               |
| GET    | `/chamados`      | Lista todos os chamados            | 200               |
| GET    | `/chamados/{id}` | Consulta um chamado pelo `id`      | 200 (ou 404)      |
| PUT    | `/chamados/{id}` | Atualiza um chamado pelo `id`      | 200 (ou 404)      |
| DELETE | `/chamados/{id}` | Exclui um chamado pelo `id`        | 204 (ou 404)      |

As respostas são em JSON (`Content-Type: application/json`), exceto a exclusão bem-sucedida (`204`), que não possui corpo.

### GET /

```bash
curl -i http://localhost:5000/
```

Resposta (`200 OK`):

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### POST /chamados — exemplo de cadastro

Envie um JSON com os campos `titulo`, `descricao`, `solicitante` e `prioridade`:

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

Resposta (`201 Created`). A API gera o `id` (inteiro e único durante a execução) e define o `status` inicial como `aberto`:

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

Cada novo cadastro recebe o próximo `id` (1, 2, 3, ...), sem sobrescrever os chamados anteriores.

### GET /chamados

```bash
curl -i http://localhost:5000/chamados
```

Resposta (`200 OK`): um array com todos os chamados cadastrados. Quando não há chamados, retorna:

```json
[]
```

### GET /chamados/{id}

```bash
curl -i http://localhost:5000/chamados/1
```

- Se o chamado existir: `200 OK` com os dados do chamado.
- Se não existir: `404 Not Found` com:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

### PUT /chamados/{id}

Atualiza os campos editáveis `titulo`, `descricao`, `solicitante`, `status` e `prioridade`. O `id` é preservado, e nenhum outro chamado é alterado.

```bash
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão (urgente)",
    "descricao": "A impressora do laboratório continua fora da rede.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
  }'
```

- Se o chamado existir: `200 OK` com o chamado atualizado.
- Se não existir: `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.

### DELETE /chamados/{id}

```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```

- Se o chamado existir: `204 No Content`, sem corpo na resposta.
- Se não existir: `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.

## Testes

O roteiro de testes manuais do CRUD, executado pela Swagger UI, está registrado em [`TESTES.md`](TESTES.md). As capturas de tela estão em [`docs/testes/`](docs/testes/).
