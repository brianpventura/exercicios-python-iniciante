# Passo 1: Importa a biblioteca 'random' para podermos usar suas funcionalidades.
import random

# Passo 2: O computador gera um número inteiro aleatório entre 1 e 20 (ambos incluídos).
numero_secreto = random.randint(1, 20)
palpite = 0 # Inicializamos a variável 'palpite' com um valor que não seja o secreto.

print("--- Jogo do Adivinhe o Número ---")
print("Eu pensei em um número entre 1 e 20. Tente adivinhar!")

# Passo 3: O laço 'while' continua enquanto o 'palpite' for diferente (!=) do 'numero_secreto'.
while palpite != numero_secreto:
    # Passo 4: Pede um palpite ao usuário.
    palpite = int(input("Qual o seu palpite? "))

    # Passo 5: Verifica o palpite.
    if palpite < numero_secreto:
        print("Muito baixo! Tente um número maior.")
    elif palpite > numero_secreto:
        print("Muito alto! Tente um número menor.")
    else:
        # Se não for nem menor nem maior, o usuário acertou!
        print(f"\nParabéns! Você acertou! O número era {numero_secreto}.")