-- =====================================================================
-- MineraBI | Modelo Físico (DDL)
-- Sistema de Gestão e Análise da Produção Mineral Bruta - Brasil (ANM)
-- Dialeto: SQL padrão ANSI / compatível com PostgreSQL e SQLite
-- =====================================================================

CREATE TABLE estado (
    uf_estado       CHAR(2)       PRIMARY KEY,
    nome_estado     VARCHAR(30)   NOT NULL,
    regiao          VARCHAR(20)   NOT NULL
);

CREATE TABLE classe_substancia (
    id_classe       INTEGER       PRIMARY KEY,
    nome_classe     VARCHAR(30)   NOT NULL UNIQUE
);

CREATE TABLE substancia_mineral (
    id_substancia    INTEGER      PRIMARY KEY,
    nome_substancia  VARCHAR(60)  NOT NULL UNIQUE,
    id_classe        INTEGER      NOT NULL,
    CONSTRAINT fk_substancia_classe
        FOREIGN KEY (id_classe) REFERENCES classe_substancia (id_classe)
);

CREATE TABLE unidade_medida (
    id_unidade      INTEGER       PRIMARY KEY,
    sigla           VARCHAR(10)   NOT NULL UNIQUE
);

CREATE TABLE elemento_quimico (
    id_elemento     INTEGER       PRIMARY KEY,
    simbolo         VARCHAR(10)   NOT NULL UNIQUE
);

CREATE TABLE producao_mineral (
    id_producao              INTEGER        PRIMARY KEY,
    ano_base                 INTEGER        NOT NULL,
    uf_estado                CHAR(2)        NOT NULL,
    id_substancia             INTEGER        NOT NULL,
    qtd_producao_rom_t       DECIMAL(18,6)  NOT NULL,
    qtd_contido               DECIMAL(18,6)  NOT NULL,
    id_unidade                INTEGER,
    id_elemento                INTEGER,
    qtd_venda_t               DECIMAL(18,6)  NOT NULL,
    valor_venda_rs            DECIMAL(18,2)  NOT NULL,
    qtd_transformacao_t       DECIMAL(18,6)  NOT NULL,
    valor_transformacao_rs    DECIMAL(18,2)  NOT NULL,
    qtd_transferencia_t       DECIMAL(18,6)  NOT NULL,
    valor_transferencia_rs    DECIMAL(18,2)  NOT NULL,

    CONSTRAINT ck_producao_ano        CHECK (ano_base BETWEEN 2000 AND 2100),
    CONSTRAINT ck_producao_qtds       CHECK (
        qtd_producao_rom_t >= 0 AND qtd_contido >= 0 AND qtd_venda_t >= 0 AND
        valor_venda_rs >= 0 AND qtd_transformacao_t >= 0 AND valor_transformacao_rs >= 0 AND
        qtd_transferencia_t >= 0 AND valor_transferencia_rs >= 0
    ),
    CONSTRAINT fk_producao_estado     FOREIGN KEY (uf_estado)     REFERENCES estado (uf_estado),
    CONSTRAINT fk_producao_substancia FOREIGN KEY (id_substancia)  REFERENCES substancia_mineral (id_substancia),
    CONSTRAINT fk_producao_unidade    FOREIGN KEY (id_unidade)     REFERENCES unidade_medida (id_unidade),
    CONSTRAINT fk_producao_elemento   FOREIGN KEY (id_elemento)    REFERENCES elemento_quimico (id_elemento)
);

-- Índices de apoio às consultas mais frequentes do negócio
CREATE INDEX idx_producao_ano         ON producao_mineral (ano_base);
CREATE INDEX idx_producao_uf          ON producao_mineral (uf_estado);
CREATE INDEX idx_producao_substancia  ON producao_mineral (id_substancia);
CREATE INDEX idx_substancia_classe    ON substancia_mineral (id_classe);
