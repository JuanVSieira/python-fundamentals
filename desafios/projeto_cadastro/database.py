import sqlite3

def criar_tabela():
    conexao = sqlite3.connect('pessoas.db')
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
    conexao = sqlite3.connect('pessoas.db')
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO pessoas (nome, idade)
        VALUES (?, ?)
    """, (nome, idade))

    conexao.commit()
    conexao.close()
