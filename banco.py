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

def titulo_repetido(conexao, titulo):
    #Verifica se a vaga que vai ser salva não possui o mesmo titulo
    cursor = conexao.execute("SELECT 1 FROM vagas WHERE titulo = ? LIMIT 1", (titulo,))
    return cursor.fetchone() is not None

def salvar_vaga(ficha):
    conexao = conectar()
    if titulo_repetido(conexao, ficha.get("titulo")):
        conexao.close()
        return False
    cursor = conexao.execute(
        """
        INSERT OR IGNORE INTO vagas (fonte, id_externo, titulo, link, nivel)
        VALUES (?, ?, ?, ?, ?) 
        """,
        #Cada ? é uma vaga preenchida -  Os valores vão em uma tupla separado do comando principal
        (
            ficha["fonte"],
            str(ficha["id_externo"]),
            ficha.get("titulo"),
            ficha.get("link"),
            ficha.get("nivel"),
        ),
    )
    conexao.commit()
    foi_salva = cursor.rowcount == 1
    conexao.close()
    return foi_salva

def buscar_vagas_novas():
    conexao = conectar()
    conexao.row_factory = sqlite3.Row
    cursor = conexao.execute(
        "SELECT id, titulo, link, nivel FROM vagas WHERE enviada = 0"
    )
    #Traz todas linhas(vagas) de uma vez, vira um dicionário simples
    vagas = [dict(linha) for linha in cursor.fetchall()] 
    conexao.close()
    return vagas

def marcar_como_enviada(id_vaga):
    conexao = conectar()

    #Recebe o comando e o ID vem separado 
    conexao.execute(
        "UPDATE vagas SET enviada = 1 WHERE id = ?",
        (id_vaga,),
    )
    conexao.commit()
    conexao.close()    

def marcar_como_barrada(id_vaga):
    #enviada = 2 significa que o link já foi verificado e está fora da lista
    conexao = conectar()
    conexao.execute("UPDATE vagas SET enviada = 2 WHERE id = ?", (id_vaga),)
    conexao.commit()
    conexao.close()