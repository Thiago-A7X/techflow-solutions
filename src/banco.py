# Importa o SQLite
import sqlite3


# Cria o banco de dados e a tabela
def conectar():
    conexao = sqlite3.connect("tarefas.db")

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT NOT NULL,
            concluida INTEGER DEFAULT 0
        )
    """)

    conexao.commit()

    return conexao
