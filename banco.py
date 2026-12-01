import sqlite3

NOME_DO_BANCO = "vagas.db"

def conectar():
    #Abre o arquivo do banco, caso não existir o SQLite cria
    return sqlite3.connect(NOME_DO_BANCO)

def criar_tabela():
    conexao = conectar()
    conexao.execute("""
    CREATE TABLE IF NOT EXISTS vagas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fonte TEXT NOT NULL,
        id_externo TEXT NOT NULL,
        titulo TEXT,
        link TEXT,
        nivel TEXT,
        tipo TEXT DEFAULT 'vaga',
        pais TEXT,
        enviada INTEGER DEFAULT 0,
        UNIQUE (fonte, id_externo)
        )
    """)
    conexao.commit() #Confirma a mudança
    conexao.close() #Fecha
