from banco_de_dados.conexao import conectar, fechar_conexao


# ================= CLIENTES =================
def listar_clientes():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM tbl_clientes")
    dados = cursor.fetchall()

    print("\n===== CLIENTES =====")

    for cliente in dados:
        print(
            f"ID: {cliente[0]} | "
            f"Nome: {cliente[1]} | "
            f"Telefone: {cliente[2]} | "
            f"CPF: {cliente[3]} | "
            f"Email: {cliente[4]}"
        )

    cursor.close()
    fechar_conexao(conexao)


def adicionar_cliente():
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    cpf = input("CPF: ")
    email = input("Email: ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    INSERT INTO tbl_clientes
    (nome_cliente, telefone_cliente, cpf_cliente, email_cliente)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(sql, (nome, telefone, cpf, email))
    conexao.commit()

    print("Cliente adicionado!")

    cursor.close()
    fechar_conexao(conexao)


def editar_cliente():
    id_cliente = input("ID do cliente: ")

    novo_nome = input("Novo nome: ")
    novo_telefone = input("Novo telefone: ")
    novo_cpf = input("Novo CPF: ")
    novo_email = input("Novo email: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        UPDATE tbl_clientes
        SET
            nome_cliente=%s,
            telefone_cliente=%s,
            cpf_cliente=%s,
            email_cliente=%s
        WHERE id_cliente=%s
        """,
        (novo_nome, novo_telefone, novo_cpf, novo_email, id_cliente)
    )

    conexao.commit()
    print("Cliente atualizado!")

    cursor.close()
    fechar_conexao(conexao)


def excluir_cliente():
    id_cliente = input("ID do cliente: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM tbl_alugueis WHERE fk_cliente=%s",
        (id_cliente,)
    )
    cursor.execute(
        "DELETE FROM tbl_clientes WHERE id_cliente=%s",
        (id_cliente,)
    )

    conexao.commit()
    print("Cliente excluído!")

    cursor.close()
    fechar_conexao(conexao)


# ================= EQUIPAMENTOS =================
def listar_equipamentos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM tbl_equipamentos")
    dados = cursor.fetchall()

    print("\n===== EQUIPAMENTOS =====")

    for e in dados:
        print(
            f"ID: {e[0]} | "
            f"Categoria: {e[1]} | "
            f"Tipo: {e[2]} | "
            f"Nome: {e[3]} | "
            f"Processador: {e[5]} | "
            f"RAM: {e[6]} | "
            f"GPU: {e[7]} | "
            f"Diária: R${e[8]} | "
            f"Total: {e[9]} | "
            f"Disponíveis: {e[10]} | "
            f"Status: {e[11]}"
        )

    cursor.close()
    fechar_conexao(conexao)


def adicionar_equipamento():
    categoria = input("Categoria (ex: Notebook, Desktop, Servidor): ")
    tipo = input("Tipo (ex: Alta Performance, Workstation): ")
    nome = input("Nome do equipamento: ")
    descricao = input("Descrição: ")
    processador = input("Processador: ")
    ram = input("RAM: ")
    gpu = input("GPU: ")
    diaria = input("Valor da diária: ")
    quantidade_total = input("Quantidade total: ")
    quantidade_disponivel = input("Quantidade disponível: ")
    status = input("Status (ex: Disponível): ")
    imagem = input("Nome da imagem (ex: foto.jpg): ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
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
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (
        categoria, tipo, nome, descricao,
        processador, ram, gpu, diaria,
        quantidade_total, quantidade_disponivel,
        status, imagem
    ))

    conexao.commit()
    print("Equipamento adicionado!")

    cursor.close()
    fechar_conexao(conexao)


def editar_equipamento():
    id_equipamento = input("ID do equipamento: ")

    categoria = input("Nova categoria: ")
    tipo = input("Novo tipo: ")
    nome = input("Novo nome: ")
    descricao = input("Nova descrição: ")
    processador = input("Novo processador: ")
    ram = input("Nova RAM: ")
    gpu = input("Nova GPU: ")
    diaria = input("Novo valor da diária: ")
    quantidade_total = input("Nova quantidade total: ")
    quantidade_disponivel = input("Nova quantidade disponível: ")
    status = input("Novo status: ")
    imagem = input("Nova imagem: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        UPDATE tbl_equipamentos
        SET
            categoria_equipamento=%s,
            tipo_equipamento=%s,
            nome_equipamento=%s,
            descricao_equipamento=%s,
            processador_equipamento=%s,
            ram_equipamento=%s,
            gpu_equipamento=%s,
            valor_diaria_equipamento=%s,
            quantidade_total=%s,
            quantidade_disponivel=%s,
            status_equipamento=%s,
            imagem_equipamento=%s
        WHERE id_equipamento=%s
        """,
        (
            categoria, tipo, nome, descricao,
            processador, ram, gpu, diaria,
            quantidade_total, quantidade_disponivel,
            status, imagem, id_equipamento
        )
    )

    conexao.commit()
    print("Equipamento atualizado!")

    cursor.close()
    fechar_conexao(conexao)


def excluir_equipamento():
    id_equipamento = input("ID do equipamento: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM tbl_manutencoes WHERE fk_equipamento=%s",
        (id_equipamento,)
    )
    cursor.execute(
        "DELETE FROM tbl_alugueis WHERE fk_equipamento=%s",
        (id_equipamento,)
    )
    cursor.execute(
        "DELETE FROM tbl_equipamentos WHERE id_equipamento=%s",
        (id_equipamento,)
    )

    conexao.commit()
    print("Equipamento excluído!")

    cursor.close()
    fechar_conexao(conexao)


# ================= ALUGUÉIS =================
def listar_alugueis():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT
            tbl_alugueis.id_aluguel,
            tbl_clientes.nome_cliente,
            tbl_equipamentos.nome_equipamento,
            tbl_alugueis.quantidade_alugada,
            tbl_alugueis.data_aluguel,
            tbl_alugueis.data_devolucao,
            tbl_alugueis.status_aluguel
        FROM tbl_alugueis

        INNER JOIN tbl_clientes
        ON tbl_alugueis.fk_cliente = tbl_clientes.id_cliente

        INNER JOIN tbl_equipamentos
        ON tbl_alugueis.fk_equipamento = tbl_equipamentos.id_equipamento
        """
    )

    dados = cursor.fetchall()

    print("\n===== ALUGUÉIS =====")

    for aluguel in dados:
        print(
            f"\nID: {aluguel[0]} | "
            f"Cliente: {aluguel[1]} | "
            f"Equipamento: {aluguel[2]} | "
            f"Quantidade: {aluguel[3]} | "
            f"Data aluguel: {aluguel[4]} | "
            f"Data devolução: {aluguel[5]} | "
            f"Status: {aluguel[6]}"
        )

    cursor.close()
    fechar_conexao(conexao)


def adicionar_aluguel():
    data_aluguel = input("Data aluguel (AAAA-MM-DD HH:MM:SS): ")
    data_devolucao = input("Data devolução (AAAA-MM-DD HH:MM:SS): ")
    quantidade = input("Quantidade alugada: ")
    status = input("Status (ex: Em andamento): ")
    fk_cliente = input("ID do cliente: ")
    fk_equipamento = input("ID do equipamento: ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    INSERT INTO tbl_alugueis
    (
        data_aluguel,
        data_devolucao,
        quantidade_alugada,
        status_aluguel,
        fk_cliente,
        fk_equipamento
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (
        data_aluguel, data_devolucao,
        quantidade, status,
        fk_cliente, fk_equipamento
    ))

    conexao.commit()
    print("Aluguel adicionado!")

    cursor.close()
    fechar_conexao(conexao)


def editar_aluguel():
    id_aluguel = input("ID do aluguel: ")

    nova_data_aluguel = input("Nova data aluguel (AAAA-MM-DD HH:MM:SS): ")
    nova_data_devolucao = input("Nova data devolução (AAAA-MM-DD HH:MM:SS): ")
    nova_quantidade = input("Nova quantidade alugada: ")
    novo_status = input("Novo status: ")
    novo_fk_cliente = input("Novo ID do cliente: ")
    novo_fk_equipamento = input("Novo ID do equipamento: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        UPDATE tbl_alugueis
        SET
            data_aluguel=%s,
            data_devolucao=%s,
            quantidade_alugada=%s,
            status_aluguel=%s,
            fk_cliente=%s,
            fk_equipamento=%s
        WHERE id_aluguel=%s
        """,
        (
            nova_data_aluguel, nova_data_devolucao,
            nova_quantidade, novo_status,
            novo_fk_cliente, novo_fk_equipamento,
            id_aluguel
        )
    )

    conexao.commit()
    print("Aluguel atualizado!")

    cursor.close()
    fechar_conexao(conexao)


def excluir_aluguel():
    id_aluguel = input("ID do aluguel: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM tbl_alugueis WHERE id_aluguel=%s",
        (id_aluguel,)
    )

    conexao.commit()
    print("Aluguel excluído!")

    cursor.close()
    fechar_conexao(conexao)


# ================= MANUTENÇÕES =================
def listar_manutencoes():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT
            tbl_manutencoes.id_manutencao,
            tbl_manutencoes.descricao_manutencao,
            tbl_equipamentos.nome_equipamento
        FROM tbl_manutencoes

        INNER JOIN tbl_equipamentos
        ON tbl_manutencoes.fk_equipamento = tbl_equipamentos.id_equipamento
        """
    )

    dados = cursor.fetchall()

    print("\n===== MANUTENÇÕES =====")

    for manutencao in dados:
        print(
            f"ID: {manutencao[0]} | "
            f"Descrição: {manutencao[1]} | "
            f"Equipamento: {manutencao[2]}"
        )

    cursor.close()
    fechar_conexao(conexao)


def adicionar_manutencao():
    descricao = input("Descrição da manutenção: ")
    fk_equipamento = input("ID do equipamento: ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    INSERT INTO tbl_manutencoes
    (descricao_manutencao, fk_equipamento)
    VALUES (%s, %s)
    """

    cursor.execute(sql, (descricao, fk_equipamento))
    conexao.commit()
    print("Manutenção adicionada!")

    cursor.close()
    fechar_conexao(conexao)


def editar_manutencao():
    id_manutencao = input("ID da manutenção: ")

    nova_descricao = input("Nova descrição: ")
    novo_fk_equipamento = input("Novo ID do equipamento: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        UPDATE tbl_manutencoes
        SET
            descricao_manutencao=%s,
            fk_equipamento=%s
        WHERE id_manutencao=%s
        """,
        (nova_descricao, novo_fk_equipamento, id_manutencao)
    )

    conexao.commit()
    print("Manutenção atualizada!")

    cursor.close()
    fechar_conexao(conexao)


def excluir_manutencao():
    id_manutencao = input("ID da manutenção: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM tbl_manutencoes WHERE id_manutencao=%s",
        (id_manutencao,)
    )

    conexao.commit()
    print("Manutenção excluída!")

    cursor.close()
    fechar_conexao(conexao)