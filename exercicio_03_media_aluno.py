# Passo 1: Solicita o primeiro número ao usuário.
# A função input() captura o que o usuário digita como texto (string).
# A função float() converte esse texto para um número decimal (ponto flutuante).
numero1 = float(input("Digite o primeiro número: "))

# Passo 2: Solicita o segundo número ao usuário e o converte para float.
numero2 = float(input("Digite o segundo número: "))

# Passo 3: Realiza as operações matemáticas.
soma = numero1 + numero2
subtracao = numero1 - numero2
multiplicacao = numero1 * numero2
# Adicionamos uma verificação para evitar o erro de divisão por zero.
if numero2 != 0:
    divisao = numero1 / numero2
else:
    divisao = "Não é possível dividir por zero!"

# Passo 4: Exibe os resultados na tela.
# Usamos a função print() para mostrar cada resultado.
# O \n é um caractere especial que cria uma quebra de linha, organizando a saída.
print("\n--- Resultados ---")
print(f"Soma: {numero1} + {numero2} = {soma}")
print(f"Subtração: {numero1} - {numero2} = {subtracao}")
print(f"Multiplicação: {numero1} * {numero2} = {multiplicacao}")
print(f"Divisão: {numero1} / {numero2} = {divisao}")