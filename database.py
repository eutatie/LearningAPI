import sqlite3

def criar_conexao():
    """Estabelece uma conexão com o banco de dados SQLite."""
    # O arquivo learning.db será criado automaticamente na primeira execução
    conexao = sqlite3.connect("learning.db")
    return conexao

def inicializar_banco():
    """Cria a tabela de tarefas caso ela ainda não exista."""
    sql = """
    CREATE TABLE IF NOT EXISTS tarefas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        status TEXT DEFAULT 'pendente'
    );
    """
    conexao = criar_conexao()
    cursor = conexao.cursor()
    cursor.execute(sql)
    conexao.commit()
    conexao.close()
    print("Banco de dados inicializado com sucesso!")

if __name__ == "__main__":
    inicializar_banco()