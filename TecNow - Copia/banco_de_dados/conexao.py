import mysql.connector
from mysql.connector import Error


def conectar():
    try:
        conexao = mysql.connector.connect(
            host='localhost',
            port=3306,
            user='root',
            password='8082',
            database='locadora_pc'
        )

        if conexao.is_connected():
            print("Conectado ao banco locadora_pc")
            return conexao

    except Error as erro:
        print("Erro ao conectar no MySQL:", erro)
        return None


def fechar_conexao(conexao):
    if conexao and conexao.is_connected():
        conexao.close()
        print("Conexão encerrada")