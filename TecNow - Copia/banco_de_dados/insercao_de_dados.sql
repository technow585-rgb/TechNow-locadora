USE locadora_pc;

-- ================= CLIENTES =================
INSERT INTO tbl_clientes
(
    nome_cliente,
    telefone_cliente,
    cpf_cliente,
    email_cliente,
    endereco_cliente
)
VALUES
(
    'Italo Freitas',
    '11987654321',
    '12345678910',
    'italo@email.com',
    'Rua das Palmeiras, 123 - São Paulo'
),
(
    'Maria Souza',
    '11991234567',
    '98765432100',
    'maria@email.com',
    'Av. Brasil, 456 - São Paulo'
),
(
    'João Pereira',
    '11999888777',
    '11122233344',
    'joao@email.com',
    'Rua Central, 789 - São Paulo'
);

-- ================= EQUIPAMENTOS =================
INSERT INTO tbl_equipamentos
(
    categoria_equipamento,
    tipo_equipamento,
    nome_equipamento,
    descricao_equipamento,
    processador_equipamento,
    ram_equipamento,
    gpu_equipamento,
    valor_diaria_equipamento,
    quantidade_total,
    quantidade_disponivel,
    status_equipamento,
    imagem_equipamento
)
VALUES

(
    'Notebook',
    'Alta Performance',
    'Razer Blade 16',
    'Notebook gamer de alta performance para jogos e IA',
    'Intel i9-13950HX',
    '32GB',
    'RTX 4080',
    35.00,
    5,
    5,
    'Disponível',
    'razer.jpg'
),

(
    'Desktop',
    'Workstation',
    'Dell Precision 5820',
    'Estação de trabalho para renderização profissional',
    'Intel Xeon W-2245',
    '64GB',
    'RTX A4000',
    50.00,
    3,
    3,
    'Disponível',
    'dell.jpg'
),

(
    'Servidor',
    'Data Center',
    'HP ProLiant DL380',
    'Servidor corporativo para virtualização e armazenamento',
    'Intel Xeon Silver 4210',
    '128GB',
    'Sem GPU',
    80.00,
    2,
    2,
    'Disponível',
    'hp.jpg'
);

-- ================= ALUGUÉIS =================
INSERT INTO tbl_alugueis
(
    data_aluguel,
    data_devolucao,
    quantidade_alugada,
    status_aluguel,
    fk_cliente,
    fk_equipamento
)
VALUES

(
    '2026-05-01 10:00:00',
    '2026-05-05 10:00:00',
    1,
    'Finalizado',
    1,
    1
),

(
    '2026-05-20 10:00:00',
    '2026-05-30 10:00:00',
    2,
    'Em andamento',
    2,
    2
);

-- ================= MANUTENÇÕES =================
INSERT INTO tbl_manutencoes
(
    descricao_manutencao,
    fk_equipamento
)
VALUES

(
    'Troca de pasta térmica',
    1
),

(
    'Upgrade de RAM',
    2
),

(
    'Revisão geral preventiva',
    3
);