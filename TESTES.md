# Registro dos Testes Manuais do CRUD

**Estudante:** Sheila Matias Barroso

## Ambiente e procedimento

- Data da execução: 11/12/2026.
- Servidor iniciado do zero, sem chamados em memória, com:
  `uv run flask --app app run --host=0.0.0.0 --port=5000`.
- Testes executados pela **Swagger UI** em `http://localhost:5000/apidocs/`. Em cada operação: **Try it out**, preenchimento do `id` e/ou do corpo JSON e **Execute**.
- O código não foi editado durante a sequência.
- IDs usados conforme retornados pelo cadastro: primeiro chamado = **1**, segundo chamado = **2**. ID inexistente usado no passo 10: **1002**.
- As capturas de tela de cada execução estão em [`docs/testes/`](docs/testes/).

## Resumo

| Passo | Teste | Operação | Esperado | Observado | Resultado |
|---|---|---|---|---|---|
| 1 | Listar sem registros | `GET /chamados` | 200 e array vazio (`[]`). | 200 | ✅ Sucesso |
| 2 | Cadastrar primeiro chamado | `POST /chamados` | 201, chamado criado com `id` gerado e `status` igual a `aberto`. | 201 | ✅ Sucesso |
| 2 | Cadastrar segundo chamado | `POST /chamados` | 201, chamado criado com `id` diferente do primeiro e `status` igual a `aberto`. | 201 | ✅ Sucesso |
| 3 | Listar os chamados | `GET /chamados` | 200 e array com os dois chamados cadastrados. | 200 | ✅ Sucesso |
| 4 | Consultar primeiro chamado | `GET /chamados/{id} (id=1)` | 200 e os dados do primeiro chamado (`id` 1). | 200 | ✅ Sucesso |
| 4 | Consultar segundo chamado | `GET /chamados/{id} (id=2)` | 200 e os dados do segundo chamado (`id` 2). | 200 | ✅ Sucesso |
| 5 | Atualizar o primeiro chamado | `PUT /chamados/{id} (id=1)` | 200, mesmo `id` (1) e campos atualizados conforme o JSON enviado. | 200 | ✅ Sucesso |
| 6 | Consultar primeiro chamado (atualizado) | `GET /chamados/{id} (id=1)` | 200 e o primeiro chamado (`id` 1) com os dados atualizados. | 200 | ✅ Sucesso |
| 6 | Consultar segundo chamado (preservado) | `GET /chamados/{id} (id=2)` | 200 e o segundo chamado (`id` 2) sem alterações. | 200 | ✅ Sucesso |
| 7 | Excluir o primeiro chamado | `DELETE /chamados/{id} (id=1)` | 204, sem corpo na resposta. | 204 | ✅ Sucesso |
| 8 | Consultar o chamado excluído | `GET /chamados/{id} (id=1)` | 404 e `{"mensagem": "Chamado não encontrado"}`. | 404 | ✅ Sucesso |
| 9 | Listar novamente | `GET /chamados` | 200 e array contendo apenas o segundo chamado (`id` 2). | 200 | ✅ Sucesso |
| 10 | Atualizar ID inexistente | `PUT /chamados/{id} (id=1002)` | 404 e `{"mensagem": "Chamado não encontrado"}`, sem criar chamado. | 404 | ✅ Sucesso |
| 10 | Excluir ID inexistente | `DELETE /chamados/{id} (id=1002)` | 404 e `{"mensagem": "Chamado não encontrado"}`, sem excluir nada. | 404 | ✅ Sucesso |
| 10 | Listar para conferir que nada mudou | `GET /chamados` | 200 e array ainda contendo apenas o segundo chamado (`id` 2), sem alterações. | 200 | ✅ Sucesso |

**Total:** 15 de 15 execuções com sucesso.

## Detalhamento por passo

### Passo 1

#### Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** 200 e array vazio (`[]`).
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo01_00.png`](docs/testes/passo01_00.png)

**Resposta observada:**

```json
[]
```

### Passo 2

#### Cadastrar primeiro chamado

- **Operação executada:** `POST /chamados`
- **Resultado esperado:** 201, chamado criado com `id` gerado e `status` igual a `aberto`.
- **Status observado:** `201`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo02_01.png`](docs/testes/passo02_01.png)

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

**Resposta observada:**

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

#### Cadastrar segundo chamado

- **Operação executada:** `POST /chamados`
- **Resultado esperado:** 201, chamado criado com `id` diferente do primeiro e `status` igual a `aberto`.
- **Status observado:** `201`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo02_02.png`](docs/testes/passo02_02.png)

**JSON enviado:**

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta"
}
```

**Resposta observada:**

```json
{
  "id": 2,
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta",
  "status": "aberto"
}
```

### Passo 3

#### Listar os chamados

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** 200 e array com os dois chamados cadastrados.
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo03_03.png`](docs/testes/passo03_03.png)

**Resposta observada:**

```json
[
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  },
  {
    "id": 2,
    "titulo": "Computador não liga",
    "descricao": "O computador da recepção não liga após queda de energia.",
    "solicitante": "Bruno",
    "prioridade": "alta",
    "status": "aberto"
  }
]
```

### Passo 4

#### Consultar primeiro chamado

- **Operação executada:** `GET /chamados/{id}` → `GET /chamados/1`
- **Resultado esperado:** 200 e os dados do primeiro chamado (`id` 1).
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo04_04.png`](docs/testes/passo04_04.png)

**Resposta observada:**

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

#### Consultar segundo chamado

- **Operação executada:** `GET /chamados/{id}` → `GET /chamados/2`
- **Resultado esperado:** 200 e os dados do segundo chamado (`id` 2).
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo04_05.png`](docs/testes/passo04_05.png)

**Resposta observada:**

```json
{
  "id": 2,
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta",
  "status": "aberto"
}
```

### Passo 5

#### Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/{id}` → `PUT /chamados/1`
- **Resultado esperado:** 200, mesmo `id` (1) e campos atualizados conforme o JSON enviado.
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo05_06.png`](docs/testes/passo05_06.png)

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "status": "em_andamento",
  "prioridade": "alta"
}
```

**Resposta observada:**

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

### Passo 6

#### Consultar primeiro chamado (atualizado)

- **Operação executada:** `GET /chamados/{id}` → `GET /chamados/1`
- **Resultado esperado:** 200 e o primeiro chamado (`id` 1) com os dados atualizados.
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo06_07.png`](docs/testes/passo06_07.png)

**Resposta observada:**

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

#### Consultar segundo chamado (preservado)

- **Operação executada:** `GET /chamados/{id}` → `GET /chamados/2`
- **Resultado esperado:** 200 e o segundo chamado (`id` 2) sem alterações.
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo06_08.png`](docs/testes/passo06_08.png)

**Resposta observada:**

```json
{
  "id": 2,
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta",
  "status": "aberto"
}
```

### Passo 7

#### Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/{id}` → `DELETE /chamados/1`
- **Resultado esperado:** 204, sem corpo na resposta.
- **Status observado:** `204`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo07_09.png`](docs/testes/passo07_09.png)

**Resposta observada:**

_(sem corpo)_

### Passo 8

#### Consultar o chamado excluído

- **Operação executada:** `GET /chamados/{id}` → `GET /chamados/1`
- **Resultado esperado:** 404 e `{"mensagem": "Chamado não encontrado"}`.
- **Status observado:** `404`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo08_10.png`](docs/testes/passo08_10.png)

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

### Passo 9

#### Listar novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** 200 e array contendo apenas o segundo chamado (`id` 2).
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo09_11.png`](docs/testes/passo09_11.png)

**Resposta observada:**

```json
[
  {
    "id": 2,
    "titulo": "Computador não liga",
    "descricao": "O computador da recepção não liga após queda de energia.",
    "solicitante": "Bruno",
    "prioridade": "alta",
    "status": "aberto"
  }
]
```

### Passo 10

#### Atualizar ID inexistente

- **Operação executada:** `PUT /chamados/{id}` → `PUT /chamados/1002`
- **Resultado esperado:** 404 e `{"mensagem": "Chamado não encontrado"}`, sem criar chamado.
- **Status observado:** `404`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo10_12.png`](docs/testes/passo10_12.png)

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "status": "em_andamento",
  "prioridade": "alta"
}
```

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

#### Excluir ID inexistente

- **Operação executada:** `DELETE /chamados/{id}` → `DELETE /chamados/1002`
- **Resultado esperado:** 404 e `{"mensagem": "Chamado não encontrado"}`, sem excluir nada.
- **Status observado:** `404`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo10_13.png`](docs/testes/passo10_13.png)

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

#### Listar para conferir que nada mudou

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** 200 e array ainda contendo apenas o segundo chamado (`id` 2), sem alterações.
- **Status observado:** `200`
- **Resultado:** ✅ Sucesso
- **Captura de tela:** [`passo10_14.png`](docs/testes/passo10_14.png)

**Resposta observada:**

```json
[
  {
    "id": 2,
    "titulo": "Computador não liga",
    "descricao": "O computador da recepção não liga após queda de energia.",
    "solicitante": "Bruno",
    "prioridade": "alta",
    "status": "aberto"
  }
]
```

## Conclusão

Todos os cenários do roteiro apresentaram o comportamento esperado na primeira execução. Não foram encontradas falhas, portanto não foi necessária nenhuma correção nem nova execução.
