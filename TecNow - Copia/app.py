import os
from flask import Flask, request, jsonify, send_from_directory
from banco_de_dados.conexao import conectar, fechar_conexao

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join('static', 'img')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==================================================
# PÁGINAS
# ==================================================

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/painel')
def painel():
    return send_from_directory('.', 'painel.html')


# ==================================================
# UPLOAD DE IMAGEM
# ==================================================

@app.route('/api/upload-imagem', methods=['POST'])
def upload_imagem():
    if 'imagem' not in request.files:
        return jsonify({"sucesso": False, "mensagem": "Nenhum arquivo enviado."}), 400

    arquivo = request.files['imagem']

    if arquivo.filename == '':
        return jsonify({"sucesso": False, "mensagem": "Arquivo sem nome."}), 400

    filename = arquivo.filename
    caminho = os.path.join(UPLOAD_FOLDER, filename)
    arquivo.save(caminho)

    return jsonify({
        "sucesso": True,
        "imagem": f"/static/img/{filename}"
    })


# ==================================================
# CATÁLOGO (site público)
# ==================================================

@app.route('/api/catalogo')
def catalogo():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT
                id_equipamento, categoria_equipamento, tipo_equipamento,
                nome_equipamento, descricao_equipamento, processador_equipamento,
                ram_equipamento, gpu_equipamento, valor_diaria_equipamento,
                quantidade_total, quantidade_disponivel, status_equipamento,
                imagem_equipamento
            FROM tbl_equipamentos
            WHERE status_equipamento = 'Disponível'
        """)
        return jsonify(cursor.fetchall())
    finally:
        cursor.close()
        fechar_conexao(conexao)


# ==================================================
# CADASTRO / ALUGUEL (site público)
# ==================================================

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome          = request.form.get('nome')
    cpf           = request.form.get('cpf')
    telefone      = request.form.get('telefone')
    email         = request.form.get('email')
    endereco      = request.form.get('endereco')
    equipamento_id= request.form.get('equipamentoId')
    quantidade    = request.form.get('quantidade')
    data_aluguel  = request.form.get('dataAluguel')
    data_devolucao= request.form.get('dataDevolucao')

    if not equipamento_id:
        return jsonify({"sucesso": False, "mensagem": "Selecione um equipamento."}), 400

    equipamento_id = int(equipamento_id)
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    try:
        cursor.execute("SELECT id_cliente FROM tbl_clientes WHERE cpf_cliente = %s", (cpf,))
        cliente = cursor.fetchone()

        if cliente:
            id_cliente = cliente['id_cliente']
            cursor.execute("""
                UPDATE tbl_clientes
                SET nome_cliente=%s, telefone_cliente=%s, email_cliente=%s, endereco_cliente=%s
                WHERE id_cliente=%s
            """, (nome, telefone, email, endereco, id_cliente))
        else:
            cursor.execute("""
                INSERT INTO tbl_clientes (nome_cliente, telefone_cliente, cpf_cliente, email_cliente, endereco_cliente)
                VALUES (%s,%s,%s,%s,%s)
            """, (nome, telefone, cpf, email, endereco))
            id_cliente = cursor.lastrowid

        conexao.commit()

        cursor.execute("""
            SELECT id_equipamento, quantidade_disponivel
            FROM tbl_equipamentos WHERE id_equipamento = %s
        """, (equipamento_id,))
        equipamento = cursor.fetchone()

        if not equipamento:
            return jsonify({"sucesso": False, "mensagem": "Equipamento não encontrado."}), 404

        qtd_disp = equipamento['quantidade_disponivel']
        if int(quantidade) <= 0:
            return jsonify({"sucesso": False, "mensagem": "Quantidade inválida."}), 400
        if int(quantidade) > qtd_disp:
            return jsonify({"sucesso": False, "mensagem": "Quantidade indisponível."}), 400

        cursor.execute("""
            INSERT INTO tbl_alugueis (data_aluguel, data_devolucao, quantidade_alugada, status_aluguel, fk_cliente, fk_equipamento)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (data_aluguel, data_devolucao, quantidade, 'Em andamento', id_cliente, equipamento_id))

        nova_qtd = qtd_disp - int(quantidade)
        cursor.execute("""
            UPDATE tbl_equipamentos SET quantidade_disponivel=%s, status_equipamento=%s
            WHERE id_equipamento=%s
        """, (nova_qtd, 'Disponível' if nova_qtd > 0 else 'Indisponível', equipamento_id))

        conexao.commit()
        return jsonify({"sucesso": True, "mensagem": "Locação realizada com sucesso."})

    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


# ==================================================
# LOGIN — painel admin
# ==================================================

@app.route('/api/login', methods=['POST'])
def login():
    dados = request.get_json()
    email = dados.get('email')
    senha = dados.get('senha')

    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT id_admin, nome_admin FROM tbl_admins
            WHERE email_admin = %s AND senha_admin = %s
        """, (email, senha))
        admin = cursor.fetchone()
        if admin:
            return jsonify({"sucesso": True, "nome": admin['nome_admin']})
        else:
            return jsonify({"sucesso": False, "mensagem": "E-mail ou senha inválidos."}), 401
    finally:
        cursor.close()
        fechar_conexao(conexao)


# ==================================================
# CLIENTES — painel admin
# ==================================================

@app.route('/api/clientes', methods=['GET', 'POST'])
def clientes():
    if request.method == 'GET':
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM tbl_clientes ORDER BY id_cliente DESC")
            return jsonify(cursor.fetchall())
        finally:
            cursor.close()
            fechar_conexao(conexao)

    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("""
            INSERT INTO tbl_clientes (nome_cliente, telefone_cliente, cpf_cliente, email_cliente, endereco_cliente)
            VALUES (%s,%s,%s,%s,%s)
        """, (
            dados.get('nome_cliente'), dados.get('telefone_cliente'),
            dados.get('cpf_cliente'),  dados.get('email_cliente'),
            dados.get('endereco_cliente', '')
        ))
        conexao.commit()
        return jsonify({"sucesso": True, "id_cliente": cursor.lastrowid})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


@app.route('/api/clientes/<int:id_cliente>', methods=['PUT'])
def editar_cliente(id_cliente):
    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("""
            UPDATE tbl_clientes
            SET nome_cliente=%s, telefone_cliente=%s, cpf_cliente=%s, email_cliente=%s, endereco_cliente=%s
            WHERE id_cliente=%s
        """, (
            dados.get('nome_cliente'), dados.get('telefone_cliente'),
            dados.get('cpf_cliente'),  dados.get('email_cliente'),
            dados.get('endereco_cliente', ''), id_cliente
        ))
        conexao.commit()
        return jsonify({"sucesso": True})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


@app.route('/api/clientes/<int:id_cliente>', methods=['DELETE'])
def deletar_cliente(id_cliente):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("DELETE FROM tbl_alugueis WHERE fk_cliente = %s", (id_cliente,))
        cursor.execute("DELETE FROM tbl_clientes WHERE id_cliente = %s", (id_cliente,))
        conexao.commit()
        return jsonify({"sucesso": True})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


# ==================================================
# EQUIPAMENTOS — painel admin
# ==================================================

@app.route('/api/equipamentos', methods=['GET', 'POST'])
def equipamentos():
    if request.method == 'GET':
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM tbl_equipamentos ORDER BY id_equipamento DESC")
            return jsonify(cursor.fetchall())
        finally:
            cursor.close()
            fechar_conexao(conexao)

    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        qtd = int(dados.get('quantidade_disponivel', 1))
        cursor.execute("""
            INSERT INTO tbl_equipamentos
            (categoria_equipamento, tipo_equipamento, nome_equipamento, descricao_equipamento,
             processador_equipamento, ram_equipamento, gpu_equipamento, valor_diaria_equipamento,
             quantidade_total, quantidade_disponivel, status_equipamento, imagem_equipamento)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (
            dados.get('categoria_equipamento', 'Notebook'),
            dados.get('tipo_equipamento', ''),
            dados.get('nome_equipamento'),
            dados.get('descricao_equipamento', ''),
            dados.get('processador_equipamento', ''),
            dados.get('ram_equipamento', ''),
            dados.get('gpu_equipamento', ''),
            float(dados.get('valor_diaria_equipamento', 0)),
            qtd, qtd,
            'Disponível' if qtd > 0 else 'Indisponível',
            dados.get('imagem_equipamento', 'default.jpg')
        ))
        conexao.commit()
        return jsonify({"sucesso": True, "id_equipamento": cursor.lastrowid})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


@app.route('/api/equipamentos/<int:id_equipamento>', methods=['PUT'])
def editar_equipamento(id_equipamento):
    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        qtd = int(dados.get('quantidade_disponivel', 0))
        cursor.execute("""
            UPDATE tbl_equipamentos
            SET categoria_equipamento=%s, tipo_equipamento=%s, nome_equipamento=%s,
                descricao_equipamento=%s, processador_equipamento=%s, ram_equipamento=%s,
                gpu_equipamento=%s, valor_diaria_equipamento=%s, quantidade_disponivel=%s,
                status_equipamento=%s, imagem_equipamento=%s
            WHERE id_equipamento=%s
        """, (
            dados.get('categoria_equipamento'), dados.get('tipo_equipamento'),
            dados.get('nome_equipamento'),      dados.get('descricao_equipamento', ''),
            dados.get('processador_equipamento'),dados.get('ram_equipamento'),
            dados.get('gpu_equipamento'),        float(dados.get('valor_diaria_equipamento', 0)),
            qtd, 'Disponível' if qtd > 0 else 'Indisponível',
            dados.get('imagem_equipamento', 'default.jpg'),
            id_equipamento
        ))
        conexao.commit()
        return jsonify({"sucesso": True})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


@app.route('/api/equipamentos/<int:id_equipamento>', methods=['DELETE'])
def deletar_equipamento(id_equipamento):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("DELETE FROM tbl_alugueis WHERE fk_equipamento = %s", (id_equipamento,))
        cursor.execute("DELETE FROM tbl_equipamentos WHERE id_equipamento = %s", (id_equipamento,))
        conexao.commit()
        return jsonify({"sucesso": True})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


# ==================================================
# ALUGUÉIS — painel admin
# ==================================================

@app.route('/api/alugueis', methods=['GET', 'POST'])
def alugueis():
    if request.method == 'GET':
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT a.id_aluguel, a.data_aluguel, a.data_devolucao, a.quantidade_alugada,
                       a.status_aluguel, a.fk_cliente, a.fk_equipamento,
                       c.nome_cliente, c.telefone_cliente, c.email_cliente, c.cpf_cliente,
                       e.nome_equipamento, e.categoria_equipamento, e.valor_diaria_equipamento
                FROM tbl_alugueis a
                INNER JOIN tbl_clientes c ON c.id_cliente = a.fk_cliente
                INNER JOIN tbl_equipamentos e ON e.id_equipamento = a.fk_equipamento
                ORDER BY a.id_aluguel DESC
            """)
            rows = cursor.fetchall()
            for row in rows:
                if row.get('data_aluguel'):   row['data_aluguel']   = str(row['data_aluguel'])
                if row.get('data_devolucao'): row['data_devolucao'] = str(row['data_devolucao'])
            return jsonify(rows)
        finally:
            cursor.close()
            fechar_conexao(conexao)

    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        fk_equipamento = int(dados.get('fk_equipamento'))
        quantidade     = int(dados.get('quantidade_alugada', 1))

        cursor.execute("SELECT quantidade_disponivel FROM tbl_equipamentos WHERE id_equipamento = %s", (fk_equipamento,))
        eq = cursor.fetchone()
        if not eq:
            return jsonify({"sucesso": False, "mensagem": "Equipamento não encontrado."}), 404
        if quantidade > eq['quantidade_disponivel']:
            return jsonify({"sucesso": False, "mensagem": "Estoque insuficiente."}), 400

        cursor.execute("""
            INSERT INTO tbl_alugueis (data_aluguel, data_devolucao, quantidade_alugada, status_aluguel, fk_cliente, fk_equipamento)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (
            dados.get('data_aluguel'), dados.get('data_devolucao'),
            quantidade, dados.get('status_aluguel', 'Em andamento'),
            int(dados.get('fk_cliente')), fk_equipamento
        ))

        status = dados.get('status_aluguel', 'Em andamento')
        if status in ('Em andamento', 'Pendente', 'Ativo'):
            nova_qtd = eq['quantidade_disponivel'] - quantidade
            cursor.execute("""
                UPDATE tbl_equipamentos SET quantidade_disponivel=%s, status_equipamento=%s
                WHERE id_equipamento=%s
            """, (nova_qtd, 'Disponível' if nova_qtd > 0 else 'Indisponível', fk_equipamento))

        conexao.commit()
        return jsonify({"sucesso": True, "id_aluguel": cursor.lastrowid})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


@app.route('/api/alugueis/<int:id_aluguel>', methods=['PUT'])
def editar_aluguel(id_aluguel):
    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT status_aluguel, fk_equipamento, quantidade_alugada FROM tbl_alugueis WHERE id_aluguel=%s
        """, (id_aluguel,))
        atual = cursor.fetchone()
        if not atual:
            return jsonify({"sucesso": False, "mensagem": "Aluguel não encontrado."}), 404

        novo_status    = dados.get('status_aluguel', atual['status_aluguel'])
        status_anterior= atual['status_aluguel']
        fk_eq          = atual['fk_equipamento']
        qtd            = atual['quantidade_alugada']
        ativos         = ('Em andamento', 'Pendente', 'Ativo')

        if status_anterior in ativos and novo_status not in ativos:
            cursor.execute("""
                UPDATE tbl_equipamentos SET quantidade_disponivel = quantidade_disponivel + %s, status_equipamento='Disponível'
                WHERE id_equipamento=%s
            """, (qtd, fk_eq))
        elif status_anterior not in ativos and novo_status in ativos:
            cursor.execute("SELECT quantidade_disponivel FROM tbl_equipamentos WHERE id_equipamento=%s", (fk_eq,))
            eq = cursor.fetchone()
            nova_qtd = max(0, eq['quantidade_disponivel'] - qtd)
            cursor.execute("""
                UPDATE tbl_equipamentos SET quantidade_disponivel=%s, status_equipamento=%s WHERE id_equipamento=%s
            """, (nova_qtd, 'Disponível' if nova_qtd > 0 else 'Indisponível', fk_eq))

        cursor.execute("""
            UPDATE tbl_alugueis
            SET data_aluguel=%s, data_devolucao=%s, status_aluguel=%s, fk_cliente=%s, fk_equipamento=%s
            WHERE id_aluguel=%s
        """, (
            dados.get('data_aluguel'), dados.get('data_devolucao'),
            novo_status, int(dados.get('fk_cliente')),
            int(dados.get('fk_equipamento')), id_aluguel
        ))
        conexao.commit()
        return jsonify({"sucesso": True})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


@app.route('/api/alugueis/<int:id_aluguel>', methods=['DELETE'])
def deletar_aluguel(id_aluguel):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT status_aluguel, fk_equipamento, quantidade_alugada FROM tbl_alugueis WHERE id_aluguel=%s
        """, (id_aluguel,))
        aluguel = cursor.fetchone()
        if aluguel and aluguel['status_aluguel'] in ('Em andamento', 'Pendente', 'Ativo'):
            cursor.execute("""
                UPDATE tbl_equipamentos SET quantidade_disponivel = quantidade_disponivel + %s, status_equipamento='Disponível'
                WHERE id_equipamento=%s
            """, (aluguel['quantidade_alugada'], aluguel['fk_equipamento']))
        cursor.execute("DELETE FROM tbl_alugueis WHERE id_aluguel=%s", (id_aluguel,))
        conexao.commit()
        return jsonify({"sucesso": True})
    except Exception as erro:
        conexao.rollback()
        return jsonify({"sucesso": False, "erro": str(erro)}), 500
    finally:
        cursor.close()
        fechar_conexao(conexao)


# ==================================================
# MANUTENÇÕES
# ==================================================

@app.route('/api/manutencoes')
def manutencoes():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT m.id_manutencao, m.descricao_manutencao,
                   e.id_equipamento, e.nome_equipamento, e.categoria_equipamento
            FROM tbl_manutencoes m
            INNER JOIN tbl_equipamentos e ON e.id_equipamento = m.fk_equipamento
            ORDER BY m.id_manutencao DESC
        """)
        return jsonify(cursor.fetchall())
    finally:
        cursor.close()
        fechar_conexao(conexao)


# ==================================================
# EXECUÇÃO
# ==================================================

if __name__ == '__main__':
    app.run(debug=True)
