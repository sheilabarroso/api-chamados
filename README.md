# API de Chamados de Suporte

## Estudante

**Nome completo:** Sheila Matias Barroso

## Objetivo do projeto

Desenvolver uma API de chamados de suporte utilizando Python e Flask, com o ambiente e as dependências gerenciados pelo `uv`.

Nesta etapa (semana 02), a API permite **cadastrar**, **listar** e **consultar por identificador** os chamados de suporte. Os dados ficam armazenados **em memória** (em uma lista Python), por isso são perdidos quando o servidor é reiniciado. Esse comportamento é esperado nesta etapa, que não utiliza banco de dados.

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

Esse comando cria o ambiente virtual `.venv` e instala exatamente as versões registradas no `uv.lock`.

## Execução da aplicação

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A aplicação ficará disponível em `http://localhost:5000`. No GitHub Codespaces, a porta `5000` aparece na aba **Portas (Ports)** e pode ser aberta no navegador.

## Endpoints

| Método | Rota             | Descrição                          | Status de sucesso |
|--------|------------------|------------------------------------|-------------------|
| GET    | `/`              | Verifica se a API está funcionando | 200               |
| POST   | `/chamados`      | Cadastra um novo chamado           | 201               |
| GET    | `/chamados`      | Lista todos os chamados            | 200               |
| GET    | `/chamados/{id}` | Consulta um chamado pelo `id`      | 200 (ou 404)      |

Todas as respostas são em JSON (`Content-Type: application/json`).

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
