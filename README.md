# API de Chamados de Suporte

## Estudante

**Nome completo:** Sheila Matias Barroso

## Objetivo do projeto

API REST para gerenciar chamados de suporte, desenvolvida em Python com Flask. O ambiente e as dependências são gerenciados pelo `uv`.

Nesta etapa (semana 04), todas as operações do CRUD usam um banco de dados **SQLite**: cadastrar, listar, consultar por identificador, atualizar e excluir. Por isso, os chamados **continuam disponíveis depois que a API é reiniciada**. A API é documentada com **Flasgger** (Swagger 2.0).

Cada chamado tem os campos `id`, `titulo`, `descricao`, `solicitante`, `prioridade` e `status`.

## Tecnologias

- Python 3.10 ou superior
- Flask
- SQLite (módulo `sqlite3` da biblioteca padrão do Python)
- Flasgger (documentação Swagger 2.0)
- uv (ambiente virtual e dependências)

## Estrutura do repositório

```
.
├── app.py           # Aplicação Flask: rotas, acesso ao banco e documentação Swagger
├── schema.sql       # Criação da tabela "chamados"
├── pyproject.toml   # Configuração do projeto e dependências
├── uv.lock          # Versões exatas das dependências
├── TESTES.md        # Registro dos testes de persistência
├── README.md
└── .gitignore       # Ignora .venv/, __pycache__/ e instance/
```

O arquivo do banco é criado em `instance/chamados.sqlite`. A pasta `instance/` está no `.gitignore` e não vai para o GitHub, então cada pessoa cria o próprio banco local seguindo os passos abaixo.

## Requisitos

- [uv](https://docs.astral.sh/uv/) instalado. Caso não tenha:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

O `uv` baixa automaticamente uma versão adequada do Python, se necessário.

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/sheilabarroso/api-chamados.git
cd api-chamados
```

### 2. Instalar as dependências

```bash
uv sync --locked
```

Esse comando cria o ambiente virtual `.venv` e instala exatamente as versões registradas no `uv.lock`.

### 3. Inicializar o banco de dados

```bash
uv run flask --app app init-db
```

Saída esperada:

```
Banco de dados inicializado em .../instance/chamados.sqlite
```

O comando cria a pasta `instance/` e a tabela `chamados` definida em `schema.sql`. Ele pode ser executado mais de uma vez sem risco: o `schema.sql` usa `CREATE TABLE IF NOT EXISTS`, então cria a tabela em um banco novo e **não apaga os registros** de um banco já inicializado.

### 4. Iniciar a API

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A API ficará disponível em `http://localhost:5000`. No GitHub Codespaces, a porta `5000` aparece na aba **Portas (Ports)** e pode ser aberta no navegador.

Para encerrar, pressione `Ctrl+C`. Os dados continuam salvos no banco e voltam a aparecer quando a API é iniciada de novo.

## Documentação da API (Swagger)

Com a API em execução, acesse:

| Recurso                            | Endereço                               |
|------------------------------------|----------------------------------------|
| Swagger UI (documentação e testes) | `http://localhost:5000/apidocs/`       |
| Especificação JSON (Swagger 2.0)   | `http://localhost:5000/apispec_1.json` |

Na Swagger UI, abra uma operação, clique em **Try it out**, preencha o `id` e/ou o corpo JSON e clique em **Execute**.

## Endpoints

| Método | Rota             | Descrição                         | Respostas     |
|--------|------------------|-----------------------------------|---------------|
| GET    | `/`              | Verifica se a API está no ar      | 200           |
| POST   | `/chamados`      | Cadastra um chamado               | 201, 400      |
| GET    | `/chamados`      | Lista todos os chamados           | 200           |
| GET    | `/chamados/{id}` | Consulta um chamado pelo `id`     | 200, 404      |
| PUT    | `/chamados/{id}` | Atualiza um chamado pelo `id`     | 200, 400, 404 |
| DELETE | `/chamados/{id}` | Exclui um chamado pelo `id`       | 204, 404      |

- As respostas são em JSON (`Content-Type: application/json`), exceto a exclusão bem-sucedida (`204`), que não tem corpo.
- **404:** `{"mensagem": "Chamado não encontrado"}` quando o `id` não existe.
- **400:** `{"mensagem": "..."}` quando o corpo não é um objeto JSON, falta algum campo obrigatório ou algum campo está vazio.

### Cadastrar — `POST /chamados`

Campos obrigatórios: `titulo`, `descricao`, `solicitante` e `prioridade`. O `id` é gerado pelo banco e o `status` inicial é `aberto`.

Exemplo de JSON para cadastro:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}'
```

Resposta (`201 Created`):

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

> O valor do `id` depende dos registros já existentes no seu banco. Use sempre o `id` retornado pela API.

### Listar — `GET /chamados`

```bash
curl -i http://localhost:5000/chamados
```

Resposta `200 OK` com um array de chamados, ordenado pelo `id`. Quando não há registros, a resposta é `[]`.

### Consultar — `GET /chamados/{id}`

```bash
curl -i http://localhost:5000/chamados/1
```

Resposta `200 OK` com o chamado, ou `404 Not Found` se ele não existir.

### Atualizar — `PUT /chamados/{id}`

Campos obrigatórios: `titulo`, `descricao`, `solicitante`, `prioridade` e `status`. O `id` é preservado e os demais chamados não são alterados.

Exemplo de JSON para atualização:

```json
{
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

```bash
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão (urgente)", "descricao": "A impressora do laboratório continua fora da rede.", "solicitante": "Ana", "prioridade": "alta", "status": "em_andamento"}'
```

Resposta `200 OK` com o chamado atualizado, `404 Not Found` se ele não existir ou `400 Bad Request` se o corpo for inválido.

### Excluir — `DELETE /chamados/{id}`

```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```

Resposta `204 No Content`, sem corpo, ou `404 Not Found` se o chamado não existir.

## Testes

Os testes de persistência estão registrados em [`TESTES.md`](TESTES.md). Eles cobrem cadastro, atualização e exclusão com reinício da API entre os passos, IDs inexistentes, validações e nova inicialização do banco sem perda de dados.

Para começar do zero com um banco vazio, apague a pasta `instance/` e execute `uv run flask --app app init-db` novamente.
