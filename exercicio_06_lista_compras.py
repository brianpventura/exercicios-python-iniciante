# Passo 1: Solicita um número e o converte para inteiro (int).
numero_tabuada = int(input("Qual tabuada você quer ver? Digite um número: "))

print(f"\n--- Tabuada do {numero_tabuada} ---")

# Passo 2: Cria um laço de repetição com 'for'.
# A função range(1, 11) gera uma sequência de números que começa no 1 e vai ATÉ o 10 (o 11 não é incluído).
# A cada volta do laço, a variável 'multiplicador' assume o próximo valor da sequência (1, 2, 3, ..., 10).
for multiplicador in range(1, 11):
    # Passo 3: Calcula o resultado e o exibe.
    resultado = numero_tabuada * multiplicador
    print(f"{numero_tabuada} x {multiplicador} = {resultado}")