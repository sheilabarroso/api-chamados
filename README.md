# API de Chamados de Suporte

## Estudante

**Nome completo:** Sheila Matias Barroso

## Objetivo do projeto

Criar a estrutura inicial de uma API de chamados de suporte utilizando Python e Flask, com o ambiente e as dependências gerenciados pelo `uv`. Nesta primeira etapa, a API possui apenas a rota inicial `GET /`, que confirma que a aplicação está em funcionamento.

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

A aplicação ficará disponível na porta `5000`. No GitHub Codespaces, a porta aparece na aba **Portas (Ports)** e pode ser aberta no navegador.

## Acessando a rota inicial

Com a aplicação em execução, acesse `http://localhost:5000/` no navegador ou, em outro terminal, execute:

```bash
curl -i http://localhost:5000/
```

Resposta esperada:

- Status: `200 OK`
- Cabeçalho: `Content-Type: application/json`
- Corpo:

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```
