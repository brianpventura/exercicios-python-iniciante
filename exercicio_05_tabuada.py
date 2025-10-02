# Passo 1: Pede ao usuário para digitar uma frase.
frase = input("Digite uma frase qualquer: ")

# Passo 2: Calcula o número de caracteres na string.
# A função len() (de "length", comprimento em inglês) retorna o tamanho de um objeto.
# Quando aplicada a uma string, ela conta todos os caracteres, incluindo letras, números, símbolos e espaços.
quantidade_caracteres = len(frase)

# Passo 3: Exibe o resultado para o usuário.
print(f"\nA sua frase tem {quantidade_caracteres} caracteres.")