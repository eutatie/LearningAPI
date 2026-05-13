import database

def menu():
    print("\n--- LearningAPI: Task Manager ---")
    print("1. Adicionar Tarefa")
    print("2. Listar Tarefas")
    print("3. Sair")
    print("4. Deletar Tarefa")
    return input("Escolha uma opção: ")

def adicionar_tarefa():
    titulo = input("Digite o nome da tarefa: ")
    
    conexao = database.criar_conexao()
    cursor = conexao.cursor()
    
    # Usamos '?' para evitar ataques de SQL Injection (Boa prática de Engenharia!)
    cursor.execute("INSERT INTO tarefas (titulo) VALUES (?)", (titulo,))
    
    conexao.commit()
    conexao.close()
    print(f"Tarefa '{titulo}' adicionada com sucesso!")
def listar_tarefas():
    conexao = database.criar_conexao()
    cursor = conexao.cursor()
    
    # Selecionamos todos os campos da tabela tarefas
    cursor.execute("SELECT id, titulo, status FROM tarefas")
    tarefas = cursor.fetchall()
    
    conexao.close()

    if not tarefas:
        print("\nNenhuma tarefa encontrada.")
    else:
        print("\n--- Lista de Tarefas ---")
        for tarefa in tarefas:
            # tarefa[0] é o ID, tarefa[1] o Título, tarefa[2] o Status
            print(f"[{tarefa[0]}] {tarefa[1]} - Status: {tarefa[2]}")
def main():
    # Garante que o banco exista antes de começar
    database.inicializar_banco()
    
    while True:
        opcao = menu()
        
        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            print("Encerrando... Até logo!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()