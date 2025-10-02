# Passo 1: Inicializa uma lista vazia.
lista_de_tarefas = []
tarefa = "" # Apenas para inicializar a variável

print("--- Crie sua Lista de Tarefas ---")
print("(Digite 'sair' a qualquer momento para finalizar)")

# Passo 2: Inicia um laço que, a princípio, seria infinito.
while True:
    # Passo 3: Pede uma nova tarefa.
    tarefa = input("Adicione uma tarefa: ")

    # Passo 4: Verifica a condição de parada.
    # O método .lower() converte o texto para minúsculas,
    # assim o usuário pode digitar "sair", "Sair", "SAIR", etc.
    if tarefa.lower() == "sair":
        break # O comando 'break' interrompe o laço 'while' imediatamente.

    # Passo 5: Adiciona a tarefa à lista.
    lista_de_tarefas.append(tarefa)

# Passo 6: Exibe o resultado final.
print("\n--- Suas Tarefas ---")
if lista_de_tarefas: # Verifica se a lista não está vazia
    for t in lista_de_tarefas:
        print(f"- {t}")
else:
    print("Você não adicionou nenhuma tarefa.")