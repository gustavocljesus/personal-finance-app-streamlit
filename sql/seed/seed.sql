SET NAMES utf8mb4;

INSERT INTO categoria (nome) VALUES
    ('Jogos'),
    ('Transporte'),
    ('Lazer'),
    ('Pet'),
    ('Moradia'),
    ('Assinaturas'),
    ('Alimentação'),
    ('Saúde'),
    ('Educação'),
    ('Vestuário'),
    ('Tecnologia');

INSERT INTO cartao (instituicao, data_fechamento) VALUES
    ('Nubank', 5),
    ('Inter', 10);

INSERT INTO compra (cartao_id, descricao, categoria_id, valor_total, numero_parcelas, data_compra, primeira_fatura) VALUES
    (1, 'Cadeira de escritório',      5,  720.00,  6, '2026-07-20', '2026-08-05'),
    (2, 'Jogo na Steam',              1,  180.00,  3, '2026-08-03', '2026-08-10'),
    (1, 'Ração e petiscos',           4,  240.00,  2, '2026-08-12', '2026-09-05'),
    (2, 'Pneu da moto',               2,  800.00,  4, '2026-09-15', '2026-10-10'),
    (1, 'Cinema e jantar',            3,  120.00,  1, '2026-10-02', '2026-10-05'),
    (1, 'Console',                    1, 3000.00, 10, '2026-10-20', '2026-11-05'),
    (2, 'Vacina e consulta do pet',   4,  300.00,  2, '2026-11-07', '2026-11-10'),
    (2, 'Passagem de ônibus (viagem)',2,  150.00,  1, '2026-11-25', '2026-12-10'),
    (1, 'Presente de aniversário',    3,  450.00,  3, '2026-12-01', '2026-12-05'),
    (2, 'Exames de rotina',           8,  190.00,  1, '2026-08-07', '2026-08-10'),
    (1, 'Fone de ouvido',            11,  360.00,  6, '2026-08-18', '2026-09-05'),
    (2, 'Curso de SQL',               9,  480.00,  4, '2026-08-22', '2026-09-10'),
    (1, 'Mercado do mês',             7,  310.00,  1, '2026-09-02', '2026-09-05'),
    (2, 'Tênis',                     10,  400.00,  5, '2026-09-28', '2026-10-10'),
    (1, 'Consulta odontológica',      8,  250.00,  2, '2026-10-08', '2026-11-05'),
    (2, 'Teclado mecânico',          11,  600.00,  3, '2026-10-14', '2026-11-10'),
    (1, 'Jantar de aniversário',      7,  180.00,  1, '2026-11-12', '2026-12-05'),
    (2, 'Camisa e calça',            10,  270.00,  3, '2026-11-28', '2026-12-10'),
    (1, 'Livros técnicos',            9,  210.00,  2, '2026-12-02', '2026-12-05');

INSERT INTO assinatura (cartao_id, descricao, categoria_id, valor, data_inicio, data_fim) VALUES
    (1, 'Netflix',         6, 44.90, '2026-01-10', NULL),
    (1, 'Spotify',         6, 23.90, '2026-03-15', NULL),
    (2, 'Xbox Game Pass',  1, 49.99, '2026-06-01', '2026-10-31'),
    (2, 'Plano pet',       4, 89.90, '2026-09-01', NULL);

INSERT INTO despesa (descricao, categoria_id, valor, data_pagamento) VALUES
    ('Aluguel',        5, 850.00, '2026-08-05'),
    ('Internet',       5,  99.90, '2026-08-15'),
    ('Combustível',    2, 120.00, '2026-08-20'),
    ('Aluguel',        5, 850.00, '2026-09-05'),
    ('Internet',       5,  99.90, '2026-09-15'),
    ('Combustível',    2, 135.50, '2026-09-18'),
    ('Aluguel',        5, 850.00, '2026-10-05'),
    ('Internet',       5,  99.90, '2026-10-15'),
    ('Combustível',    2, 110.00, '2026-10-19'),
    ('Passeio no parque', 3, 60.00, '2026-10-25'),
    ('Aluguel',        5, 850.00, '2026-11-05'),
    ('Internet',       5,  99.90, '2026-11-15'),
    ('Combustível',    2, 128.00, '2026-11-17'),
    ('Banho e tosa',   4,  70.00, '2026-11-22'),
    ('Aluguel',        5, 850.00, '2026-12-02'),
    ('Internet',       5,  99.90, '2026-12-03'),
    ('Combustível',    2, 118.00, '2026-12-01');

INSERT INTO ativo (nome, tipo) VALUES
    ('Tesouro Selic', 'Renda Fixa'),
    ('CDB Inter',     'Renda Fixa'),
    ('IVVB11',        'ETF');

INSERT INTO movimentacao_investimento (ativo_id, tipo, valor, data) VALUES
    (1, 'aporte', 300.00, '2026-08-06'),
    (2, 'aporte', 200.00, '2026-08-10'),
    (1, 'aporte', 300.00, '2026-09-06'),
    (3, 'aporte', 150.00, '2026-09-08'),
    (1, 'aporte', 300.00, '2026-10-06'),
    (2, 'aporte', 200.00, '2026-10-10'),
    (1, 'aporte', 300.00, '2026-11-06'),
    (3, 'aporte', 150.00, '2026-11-08'),
    (2, 'resgate', 100.00, '2026-11-20'),
    (1, 'aporte', 300.00, '2026-12-02');

INSERT INTO renda (valor, data) VALUES
    (2200.00, '2026-08-05'),
    (2200.00, '2026-09-05'),
    (2200.00, '2026-10-05'),
    (2350.00, '2026-11-05'),
    (2200.00, '2026-12-01');