# Lista principal que vai armazenar todas as transações (uma lista de dicionários).
transacoes = []

def mostrar_menu():
    """Exibe o menu de opções para o usuário."""
    print("\n--- Gerenciador de Finanças Pessoais ---")
    print("1. Adicionar Receita")
    print("2. Adicionar Despesa")
    print("3. Ver Resumo Financeiro")
    print("4. Sair")
    print("---------------------------------------")

def adicionar_receita(lista_transacoes):
    """Adiciona uma nova receita à lista de transações."""
    print("\n-- Adicionar Receita --")
    descricao = input("Descrição da receita (ex: Salário): ")
    try:
        valor = float(input("Valor da receita: R$ "))
        if valor <= 0:
            print("Erro: O valor deve ser positivo.")
            return # Encerra a função se o valor for inválido

        nova_transacao = {
            "tipo": "Receita",
            "descricao": descricao,
            "valor": valor
        }
        lista_transacoes.append(nova_transacao)
        print(f"Receita '{descricao}' no valor de R$ {valor:.2f} adicionada com sucesso!")
    except ValueError:
        print("Erro: Valor inválido. Por favor, digite um número.")

def adicionar_despesa(lista_transacoes):
    """Adiciona uma nova despesa à lista de transações."""
    print("\n-- Adicionar Despesa --")
    descricao = input("Descrição da despesa (ex: Aluguel): ")
    try:
        valor = float(input("Valor da despesa: R$ "))
        if valor <= 0:
            print("Erro: O valor deve ser positivo.")
            return # Encerra a função se o valor for inválido

        nova_transacao = {
            "tipo": "Despesa",
            "descricao": descricao,
            "valor": valor
        }
        lista_transacoes.append(nova_transacao)
        print(f"Despesa '{descricao}' no valor de R$ {valor:.2f} adicionada com sucesso!")
    except ValueError:
        print("Erro: Valor inválido. Por favor, digite um número.")

def mostrar_resumo(lista_transacoes):
    """Calcula e exibe o resumo financeiro."""
    print("\n--- Resumo Financeiro ---")
    if not lista_transacoes:
        print("Nenhuma transação registrada ainda.")
        return

    total_receitas = 0.0
    total_despesas = 0.0

    print("\nDetalhes das Transações:")
    # Laço FOR para percorrer cada dicionário na lista de transações
    for transacao in lista_transacoes:
        if transacao["tipo"] == "Receita":
            total_receitas += transacao["valor"]
            print(f"[+] {transacao['descricao']}: R$ {transacao['valor']:.2f}")
        elif transacao["tipo"] == "Despesa":
            total_despesas += transacao["valor"]
            print(f"[-] {transacao['descricao']}: R$ {transacao['valor']:.2f}")

    saldo_final = total_receitas - total_despesas

    print("\n--- Totais ---")
    print(f"Total de Receitas: R$ {total_receitas:.2f}")
    print(f"Total de Despesas: R$ {total_despesas:.2f}")
    print("----------------")
    print(f"Saldo Final: R$ {saldo_final:.2f}")

# --- Laço Principal do Programa ---
while True:
    mostrar_menu()
    escolha = input("Escolha uma opção (1-4): ")

    if escolha == '1':
        adicionar_receita(transacoes)
    elif escolha == '2':
        adicionar_despesa(transacoes)
    elif escolha == '3':
        mostrar_resumo(transacoes)
    elif escolha == '4':
        print("Obrigado por usar o Gerenciador Financeiro. Até logo!")
        break # Encerra o laço while e o programa
    else:
        print("Opção inválida. Por favor, escolha uma opção de 1 a 4.")