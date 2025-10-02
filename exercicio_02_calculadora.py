# Passo 1: Solicita ao usuário que insira o seu nome e armazena na variável 'nome'.
# A função input() é usada para receber dados do usuário via teclado.
# O texto dentro dos parênteses é a mensagem que será exibida para o usuário.
nome = input("Por favor, digite o seu nome: ")

# Passo 2: Exibe a mensagem de boas-vindas personalizada.
# A função print() é usada para mostrar informações na tela.
# Usamos uma "f-string" (formatada) para incluir o valor da variável 'nome' diretamente na mensagem.
print(f"Olá, {nome}! Seja bem-vindo(a) ao mundo do Python!")