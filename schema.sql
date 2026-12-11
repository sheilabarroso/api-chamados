-- Schema do banco de dados da API de chamados.
-- "IF NOT EXISTS" permite executar a inicialização mais de uma vez:
-- cria a tabela em um banco novo e NÃO apaga os registros de um banco já inicializado.

CREATE TABLE IF NOT EXISTS chamados (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo      TEXT    NOT NULL,
    descricao   TEXT    NOT NULL,
    solicitante TEXT    NOT NULL,
    prioridade  TEXT    NOT NULL,
    status      TEXT    NOT NULL DEFAULT 'aberto'
);
