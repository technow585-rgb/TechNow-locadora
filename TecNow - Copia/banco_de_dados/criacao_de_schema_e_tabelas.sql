CREATE DATABASE locadora_pc;
USE locadora_pc;

-- ================= CLIENTES =================
CREATE TABLE tbl_clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nome_cliente VARCHAR(100) NOT NULL,
    telefone_cliente VARCHAR(13) NOT NULL,
    cpf_cliente VARCHAR(14) NOT NULL,
    email_cliente VARCHAR(100) NOT NULL,
    endereco_cliente VARCHAR(200) NOT NULL
);

-- ================= EQUIPAMENTOS =================
CREATE TABLE tbl_equipamentos (
    id_equipamento INT AUTO_INCREMENT PRIMARY KEY,
    categoria_equipamento VARCHAR(50) NOT NULL,
    tipo_equipamento VARCHAR(50) NOT NULL,
    nome_equipamento VARCHAR(100) NOT NULL,
    descricao_equipamento TEXT NOT NULL,
    processador_equipamento VARCHAR(100) NOT NULL,
    ram_equipamento VARCHAR(50) NOT NULL,
    gpu_equipamento VARCHAR(100) NOT NULL,
    valor_diaria_equipamento DECIMAL(10,2) NOT NULL,
    quantidade_total INT NOT NULL,
    quantidade_disponivel INT NOT NULL,
    status_equipamento VARCHAR(50) NOT NULL,
    imagem_equipamento VARCHAR(255) NOT NULL
);

-- ================= ALUGUÉIS =================
CREATE TABLE tbl_alugueis (
    id_aluguel INT AUTO_INCREMENT PRIMARY KEY,
    data_aluguel DATETIME,
    data_devolucao DATETIME,
    quantidade_alugada INT NOT NULL,
    status_aluguel VARCHAR(50),
    fk_cliente INT,
    fk_equipamento INT
);

-- ================= MANUTENÇÕES =================
CREATE TABLE tbl_manutencoes (
    id_manutencao INT AUTO_INCREMENT PRIMARY KEY,
    descricao_manutencao VARCHAR(200),
    fk_equipamento INT
);

-- ================= FOREIGN KEYS =================
ALTER TABLE tbl_alugueis
ADD CONSTRAINT fk_cliente_aluguel
FOREIGN KEY (fk_cliente)
REFERENCES tbl_clientes(id_cliente);

ALTER TABLE tbl_alugueis
ADD CONSTRAINT fk_equipamento_aluguel
FOREIGN KEY (fk_equipamento)
REFERENCES tbl_equipamentos(id_equipamento);

ALTER TABLE tbl_manutencoes
ADD CONSTRAINT fk_equipamento_manutencao
FOREIGN KEY (fk_equipamento)
REFERENCES tbl_equipamentos(id_equipamento);