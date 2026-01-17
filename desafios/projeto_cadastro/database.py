import sqlite3

def conectar():
    return sqlite3.connect('pessoas.db')

def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pessoas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()

def inserir_pessoa(nome, idade):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO pessoas (nome, idade)
        VALUES (?, ?)
    """, (nome, idade))

    conexao.commit()
    conexao.close()

def listar_pessoas_db():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT nome, idade FROM pessoas")
    dados = cursor.fetchall()

    conexao.close()
    return dados
