CREATE TABLE cartao (
    cartao_id TINYINT UNSIGNED AUTO_INCREMENT,
    instituicao VARCHAR(255) NOT NULL,
    data_fechamento INT NOT NULL,

    CONSTRAINT pk_cartao_id PRIMARY KEY (cartao_id),
    CONSTRAINT ck_cartao_data_fechamento CHECK (data_fechamento BETWEEN 1 AND 31),
    CONSTRAINT uq_cartao_instituicao UNIQUE (instituicao)
);

CREATE TABLE categoria (
    categoria_id TINYINT UNSIGNED AUTO_INCREMENT,
    nome VARCHAR(255) NOT NULL,

    CONSTRAINT pk_categoria_id PRIMARY KEY (categoria_id),
    CONSTRAINT uq_categoria_nome UNIQUE (nome)
);

CREATE TABLE compra (
    compra_id INT UNSIGNED AUTO_INCREMENT,
    cartao_id TINYINT UNSIGNED NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    categoria_id TINYINT UNSIGNED NOT NULL,
    valor_total DECIMAL(10, 2) NOT NULL,
    numero_parcelas INT NOT NULL,
    data_compra DATE NOT NULL,
    primeira_fatura DATE NOT NULL,

    CONSTRAINT pk_compra_id PRIMARY KEY (compra_id),
    CONSTRAINT fk_compra_cartao_id FOREIGN KEY (cartao_id)
        REFERENCES cartao (cartao_id)
            ON DELETE RESTRICT,
    CONSTRAINT fk_compra_categoria_id FOREIGN KEY (categoria_id)
        REFERENCES categoria (categoria_id)
            ON DELETE RESTRICT,
    CONSTRAINT ck_valor_total CHECK (valor_total > 0),
    CONSTRAINT ck_numero_parcelas CHECK (numero_parcelas > 0),
    CONSTRAINT ck_primeira_fatura CHECK (primeira_fatura >= data_compra)
);

CREATE TABLE assinatura (
    assinatura_id TINYINT UNSIGNED AUTO_INCREMENT,
    cartao_id TINYINT UNSIGNED NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    categoria_id TINYINT UNSIGNED NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE NULL,

    CONSTRAINT pk_assinatura_id PRIMARY KEY (assinatura_id),
    CONSTRAINT fk_assinatura_cartao_id FOREIGN KEY (cartao_id)
        REFERENCES cartao (cartao_id)
            ON DELETE RESTRICT,
    CONSTRAINT fk_assinatura_categoria_id FOREIGN KEY (categoria_id)
        REFERENCES categoria (categoria_id)
            ON DELETE RESTRICT,
    CONSTRAINT ck_assinatura_valor CHECK (valor > 0),
    CONSTRAINT ck_assinatura_data_fim CHECK (data_fim IS NULL OR data_fim >= data_inicio)
);

CREATE TABLE despesa (
    despesa_id SMALLINT UNSIGNED AUTO_INCREMENT,
    descricao VARCHAR(255) NOT NULL,
    categoria_id TINYINT UNSIGNED NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    data_pagamento DATE NOT NULL,

    CONSTRAINT pk_despesa_id PRIMARY KEY (despesa_id),
    CONSTRAINT fk_despesa_categoria_id FOREIGN KEY (categoria_id)
        REFERENCES categoria (categoria_id)
            ON DELETE RESTRICT,
    CONSTRAINT ck_despesa_valor CHECK (valor > 0)
);

CREATE TABLE ativo (
    ativo_id SMALLINT UNSIGNED AUTO_INCREMENT,
    nome VARCHAR(255) NOT NULL,
    tipo VARCHAR(50) NOT NULL, 

    CONSTRAINT pk_ativo_id PRIMARY KEY (ativo_id),
    CONSTRAINT uq_ativo_nome UNIQUE (nome)
);

CREATE TABLE movimentacao_investimento (
    movimentacao_id INT UNSIGNED AUTO_INCREMENT,
    ativo_id SMALLINT UNSIGNED NOT NULL,
    tipo ENUM('aporte', 'resgate') NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    data DATE NOT NULL,

    CONSTRAINT pk_movimentacao_id PRIMARY KEY (movimentacao_id),
    CONSTRAINT fk_movimentacao_ativo_id FOREIGN KEY (ativo_id)
        REFERENCES ativo (ativo_id)
            ON DELETE RESTRICT,
    CONSTRAINT ck_movimentacao_valor CHECK (valor > 0)
);

CREATE TABLE renda (
    renda_id INT UNSIGNED AUTO_INCREMENT,
    valor DECIMAL(10, 2) NOT NULL,
    data DATE NOT NULL,

    CONSTRAINT pk_renda_id PRIMARY KEY (renda_id),
    CONSTRAINT ck_renda_valor CHECK (valor > 0)
); 