# Registro dos Testes — Persistência com SQLite (Semana 04)

**Estudante:** Sheila Matias Barroso

## Ambiente e procedimento

- Data da execução: 11/12/2026.
- Banco novo: a pasta `instance/` foi removida antes do início e o banco foi criado com `uv run flask --app app init-db`.
- API iniciada com `uv run flask --app app run --host=0.0.0.0 --port=5000`.
- As requisições foram feitas por um cliente HTTP (script Python com `urllib`), enviando JSON com `Content-Type: application/json`.
- **Reiniciar a API** significa encerrar o processo do servidor, confirmar que a porta 5000 deixou de responder e iniciá-lo novamente com o mesmo comando. Os dados só podem vir do arquivo `instance/chamados.sqlite`.
- Os IDs usados foram os retornados pela API, sem pressupor a numeração: chamado A = **1**, chamado B = **2**, chamado C = **3**, ID inexistente = **1002**.

## Resumo

| Passo | Teste | Requisição | Esperado | Status observado | Resultado |
|---|---|---|---|---|---|
| 1 | Rota inicial | `GET /` | 200 e mensagem de funcionamento | 200 | ✅ Sucesso |
| 1 | Listar com o banco vazio | `GET /chamados` | 200 e `[]` | 200 | ✅ Sucesso |
| 2 | Cadastrar chamado A | `POST /chamados` | 201, `id` gerado pelo banco e `status` = `aberto` | 201 | ✅ Sucesso |
| 2 | Cadastrar chamado B | `POST /chamados` | 201, `id` diferente do chamado A e `status` = `aberto` | 201 | ✅ Sucesso |
| 2 | Listar os chamados | `GET /chamados` | 200 e array com A e B | 200 | ✅ Sucesso |
| 3 | Consultar chamado A (id 1) após reiniciar | `GET /chamados/1` | 200 e os mesmos dados retornados no cadastro | 200 | ✅ Sucesso |
| 3 | Listar após reiniciar | `GET /chamados` | 200 e array com A e B | 200 | ✅ Sucesso |
| 4 | Atualizar chamado A (id 1) | `PUT /chamados/1` | 200, mesmo `id` (1) e todos os campos atualizados | 200 | ✅ Sucesso |
| 4 | Consultar chamado B (id 2) | `GET /chamados/2` | 200 e chamado B sem alterações | 200 | ✅ Sucesso |
| 5 | Consultar chamado A (id 1) após reiniciar | `GET /chamados/1` | 200 e os dados atualizados | 200 | ✅ Sucesso |
| 5 | Consultar chamado B (id 2) após reiniciar | `GET /chamados/2` | 200 e chamado B sem alterações | 200 | ✅ Sucesso |
| 6 | Listar após nova inicialização do banco | `GET /chamados` | 200 e array com A (atualizado) e B, sem perda de dados | 200 | ✅ Sucesso |
| 7 | Excluir chamado A (id 1) | `DELETE /chamados/1` | 204, sem corpo | 204 | ✅ Sucesso |
| 7 | Consultar chamado B (id 2) | `GET /chamados/2` | 200 e chamado B sem alterações | 200 | ✅ Sucesso |
| 8 | Consultar chamado A (id 1) após reiniciar | `GET /chamados/1` | 404 e `{"mensagem": "Chamado não encontrado"}` | 404 | ✅ Sucesso |
| 8 | Listar após reiniciar | `GET /chamados` | 200 e array apenas com B | 200 | ✅ Sucesso |
| 9 | Consultar ID inexistente (1002) | `GET /chamados/1002` | 404 e `{"mensagem": "Chamado não encontrado"}` | 404 | ✅ Sucesso |
| 9 | Atualizar ID inexistente (1002) | `PUT /chamados/1002` | 404 e `{"mensagem": "Chamado não encontrado"}`, sem criar registro | 404 | ✅ Sucesso |
| 9 | Excluir ID inexistente (1002) | `DELETE /chamados/1002` | 404 e `{"mensagem": "Chamado não encontrado"}` | 404 | ✅ Sucesso |
| 9 | Atualizar o chamado já excluído (id 1) | `PUT /chamados/1` | 404: atualizar um chamado já excluído não o recria | 404 | ✅ Sucesso |
| 9 | Listar para conferir que nada mudou | `GET /chamados` | 200 e array apenas com B, sem alterações | 200 | ✅ Sucesso |
| 10 | Cadastrar sem o campo `prioridade` | `POST /chamados` | 400 e mensagem indicando o campo ausente | 400 | ✅ Sucesso |
| 10 | Cadastrar com `titulo` vazio | `POST /chamados` | 400 e mensagem indicando o campo inválido | 400 | ✅ Sucesso |
| 10 | Atualizar chamado B (id 2) sem o campo `status` | `PUT /chamados/2` | 400 e mensagem indicando o campo ausente | 400 | ✅ Sucesso |
| 10 | Listar para conferir que nenhuma requisição inválida alterou o banco | `GET /chamados` | 200 e array apenas com B, sem alterações | 200 | ✅ Sucesso |
| 11 | Cadastrar chamado C | `POST /chamados` | 201 e `id` novo, sem reutilizar o ID excluído | 201 | ✅ Sucesso |
| 11 | Listar após reiniciar | `GET /chamados` | 200 e array com B e C | 200 | ✅ Sucesso |

**Total:** 27 de 27 requisições com o resultado esperado.

### Verificações exigidas pela atividade

| Verificação | Onde foi testada | Resultado |
|---|---|---|
| Cadastrar, reiniciar a API e consultar o registro | Passos 2 e 3 | ✅ Sucesso |
| Atualizar, reiniciar a API e conferir os novos dados | Passos 4 e 5 | ✅ Sucesso |
| Excluir, reiniciar a API e confirmar 404 na consulta | Passos 7 e 8 | ✅ Sucesso |
| Atualizar ou excluir não modifica os demais | Passos 4, 5, 7 e 8 | ✅ Sucesso |
| Consultar, atualizar e excluir IDs inexistentes | Passo 9 | ✅ Sucesso |
| Inicializar o banco de novo não apaga registros | Passo 6 | ✅ Sucesso |
| Validações de entrada (400) sem alterar o banco | Passo 10 | ✅ Sucesso |

## Detalhamento

### Passo 1 — Inicializar um banco novo e iniciar a API

> 🔄 `flask --app app init-db` executado: Banco de dados inicializado em instance/chamados.sqlite

> 🔄 API iniciada (PID 529)

#### Rota inicial

- **Operação:** `GET /`
- **Resultado esperado:** 200 e mensagem de funcionamento
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**Resposta observada:**

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

#### Listar com o banco vazio

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e `[]`
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**Resposta observada:**

```json
[]
```

### Passo 2 — Cadastrar dois chamados

#### Cadastrar chamado A

- **Operação:** `POST /chamados`
- **Resultado esperado:** 201, `id` gerado pelo banco e `status` = `aberto`
- **Status observado:** `201` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

#### Cadastrar chamado B

- **Operação:** `POST /chamados`
- **Resultado esperado:** 201, `id` diferente do chamado A e `status` = `aberto`
- **Status observado:** `201` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

#### Listar os chamados

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e array com A e B
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 3 — Reiniciar a API e consultar o chamado cadastrado

> 🔄 API encerrada (PID 529)

> 🔄 API iniciada (PID 540)

#### Consultar chamado A (id 1) após reiniciar

- **Operação:** `GET /chamados/1`
- **Resultado esperado:** 200 e os mesmos dados retornados no cadastro
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

#### Listar após reiniciar

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e array com A e B
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 4 — Atualizar o chamado A sem modificar o B

#### Atualizar chamado A (id 1)

- **Operação:** `PUT /chamados/1`
- **Resultado esperado:** 200, mesmo `id` (1) e todos os campos atualizados
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "prioridade": "alta",
  "status": "em_andamento"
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

#### Consultar chamado B (id 2)

- **Operação:** `GET /chamados/2`
- **Resultado esperado:** 200 e chamado B sem alterações
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 5 — Reiniciar a API e conferir a atualização

> 🔄 API encerrada (PID 540)

> 🔄 API iniciada (PID 549)

#### Consultar chamado A (id 1) após reiniciar

- **Operação:** `GET /chamados/1`
- **Resultado esperado:** 200 e os dados atualizados
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

#### Consultar chamado B (id 2) após reiniciar

- **Operação:** `GET /chamados/2`
- **Resultado esperado:** 200 e chamado B sem alterações
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 6 — Executar a inicialização do banco novamente (não deve apagar registros)

> 🔄 API encerrada (PID 549)

> 🔄 `flask --app app init-db` executado: Banco de dados inicializado em instance/chamados.sqlite

> 🔄 API iniciada (PID 560)

#### Listar após nova inicialização do banco

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e array com A (atualizado) e B, sem perda de dados
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**Resposta observada:**

```json
[
  {
    "id": 1,
    "titulo": "Impressora sem conexão (urgente)",
    "descricao": "A impressora do laboratório continua fora da rede após reinício.",
    "solicitante": "Ana Souza",
    "prioridade": "alta",
    "status": "em_andamento"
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

### Passo 7 — Excluir o chamado A sem modificar o B

#### Excluir chamado A (id 1)

- **Operação:** `DELETE /chamados/1`
- **Resultado esperado:** 204, sem corpo
- **Status observado:** `204` (Content-Type: `—`)
- **Resultado:** ✅ Sucesso

**Resposta observada:**

_(sem corpo)_

#### Consultar chamado B (id 2)

- **Operação:** `GET /chamados/2`
- **Resultado esperado:** 200 e chamado B sem alterações
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 8 — Reiniciar a API e confirmar a exclusão

> 🔄 API encerrada (PID 560)

> 🔄 API iniciada (PID 568)

#### Consultar chamado A (id 1) após reiniciar

- **Operação:** `GET /chamados/1`
- **Resultado esperado:** 404 e `{"mensagem": "Chamado não encontrado"}`
- **Status observado:** `404` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

#### Listar após reiniciar

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e array apenas com B
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 9 — Operações com ID inexistente

#### Consultar ID inexistente (1002)

- **Operação:** `GET /chamados/1002`
- **Resultado esperado:** 404 e `{"mensagem": "Chamado não encontrado"}`
- **Status observado:** `404` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

#### Atualizar ID inexistente (1002)

- **Operação:** `PUT /chamados/1002`
- **Resultado esperado:** 404 e `{"mensagem": "Chamado não encontrado"}`, sem criar registro
- **Status observado:** `404` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

#### Excluir ID inexistente (1002)

- **Operação:** `DELETE /chamados/1002`
- **Resultado esperado:** 404 e `{"mensagem": "Chamado não encontrado"}`
- **Status observado:** `404` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

#### Atualizar o chamado já excluído (id 1)

- **Operação:** `PUT /chamados/1`
- **Resultado esperado:** 404: atualizar um chamado já excluído não o recria
- **Status observado:** `404` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

**Resposta observada:**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

#### Listar para conferir que nada mudou

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e array apenas com B, sem alterações
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 10 — Validações de entrada

#### Cadastrar sem o campo `prioridade`

- **Operação:** `POST /chamados`
- **Resultado esperado:** 400 e mensagem indicando o campo ausente
- **Status observado:** `400` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana"
}
```

**Resposta observada:**

```json
{
  "mensagem": "Campos obrigatórios ausentes: prioridade."
}
```

#### Cadastrar com `titulo` vazio

- **Operação:** `POST /chamados`
- **Resultado esperado:** 400 e mensagem indicando o campo inválido
- **Status observado:** `400` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**JSON enviado:**

```json
{
  "titulo": "   ",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

**Resposta observada:**

```json
{
  "mensagem": "Campos devem ser textos não vazios: titulo."
}
```

#### Atualizar chamado B (id 2) sem o campo `status`

- **Operação:** `PUT /chamados/2`
- **Resultado esperado:** 400 e mensagem indicando o campo ausente
- **Status observado:** `400` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão (urgente)",
  "descricao": "A impressora do laboratório continua fora da rede após reinício.",
  "solicitante": "Ana Souza",
  "prioridade": "alta"
}
```

**Resposta observada:**

```json
{
  "mensagem": "Campos obrigatórios ausentes: status."
}
```

#### Listar para conferir que nenhuma requisição inválida alterou o banco

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e array apenas com B, sem alterações
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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

### Passo 11 — Novo cadastro após exclusão

#### Cadastrar chamado C

- **Operação:** `POST /chamados`
- **Resultado esperado:** 201 e `id` novo, sem reutilizar o ID excluído
- **Status observado:** `201` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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
  "id": 3,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

> 🔄 API encerrada (PID 568)

> 🔄 API iniciada (PID 585)

#### Listar após reiniciar

- **Operação:** `GET /chamados`
- **Resultado esperado:** 200 e array com B e C
- **Status observado:** `200` (Content-Type: `application/json`)
- **Resultado:** ✅ Sucesso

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
  },
  {
    "id": 3,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  }
]
```

> 🔄 API encerrada (PID 585)

## Conclusão

Todas as operações usaram o banco SQLite e mantiveram os dados após cada reinício da API. O cadastro, a atualização e a exclusão foram persistidos, os demais registros não foram afetados, e IDs inexistentes retornaram 404 com mensagem JSON. Executar a inicialização do banco novamente não apagou registros. Não foram encontradas falhas, portanto não foi necessária nenhuma correção nem nova execução.

> O registro dos testes da semana 03 (CRUD em memória pela Swagger UI) continua disponível na tag `semana-03` do repositório.
