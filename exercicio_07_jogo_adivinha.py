# Passo 1: Cria uma lista de strings.
# Uma lista é definida por colchetes [], com os itens separados por vírgulas.
lista_compras = ["Maçãs", "Bananas", "Leite", "Pão", "Ovos"]

print("--- Minha Lista de Compras ---")

# Passo 2: Cria um laço 'for' para percorrer a lista.
# A cada volta, a variável 'item' vai receber o valor de um dos elementos da lista_compras.
# Na primeira volta, item = "Maçãs". Na segunda, item = "Bananas", e assim por diante.
for item in lista_compras:
    # Passo 3: Imprime o item atual.
    print(f"- {item}")