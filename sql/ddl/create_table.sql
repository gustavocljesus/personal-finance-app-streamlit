CREATE TABLE cartao (
    cartao_id TINYINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    instituicao VARCHAR(255) NOT NULL,
    data_fechamento INT NOT NULL
        CHECK (data_fechamento BETWEEN 1 AND 31)
);

CREATE TABLE categoria (
    categoria_id TINYINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL
);

CREATE TABLE compra (
    compra_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    cartao_id TINYINT UNSIGNED NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    categoria_id TINYINT UNSIGNED NOT NULL,
    valor_total DECIMAL(10, 2) NOT NULL,
        CHECK (valor_total > 0),
    numero_parcelas INT NOT NULL,
        CHECK (numero_parcelas > 0),
    data_compra DATE NOT NULL,
        CHECK (primeira_fatura >= data_compra),
    primeira_fatura DATE NOT NULL,

    FOREIGN KEY (cartao_id)
        REFERENCES cartao (cartao_id)
            ON DELETE RESTRICT,
    FOREIGN KEY (categoria_id)
        REFERENCES categoria (categoria_id)
            ON DELETE RESTRICT
);

CREATE TABLE assinatura (
    assinatura_id TINYINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    cartao_id TINYINT UNSIGNED NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    categoria_id TINYINT UNSIGNED NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
        CHECK (valor > 0),
    data_inicio DATE NOT NULL,
    data_fim DATE NULL,

    FOREIGN KEY (cartao_id)
        REFERENCES cartao (cartao_id)
            ON DELETE RESTRICT,
    FOREIGN KEY (categoria_id)
        REFERENCES categoria (categoria_id)
            ON DELETE RESTRICT
);

CREATE TABLE despesa (
    despesa_id SMALLINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    descricao VARCHAR(255) NOT NULL,
    categoria_id TINYINT UNSIGNED NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
        CHECK (valor > 0),
    data_pagamento DATE NOT NULL,

    FOREIGN KEY (categoria_id)
        REFERENCES categoria (categoria_id)
            ON DELETE RESTRICT
);

CREATE TABLE ativo (
    ativo_id SMALLINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    tipo VARCHAR(50) NOT NULL 
);

CREATE TABLE movimentacao_investimento (
    movimentacao_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    ativo_id SMALLINT UNSIGNED NOT NULL,
    tipo ENUM('aporte', 'resgate') NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
        CHECK (valor > 0),
    data DATE NOT NULL,

    FOREIGN KEY (ativo_id)
        REFERENCES ativo (ativo_id)
            ON DELETE RESTRICT
);

CREATE TABLE renda (
    renda_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    valor DECIMAL(10, 2) NOT NULL,
        CHECK (valor > 0),
    data DATE NOT NULL
);