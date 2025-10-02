# Passo 1: Solicita as duas notas ao usuário e as converte para float.
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

# Passo 2: Calcula a média das duas notas.
# Os parênteses garantem que a soma seja feita antes da divisão.
media = (nota1 + nota2) / 2

# Exibe a média calculada para o usuário.
print(f"\nA sua média é: {media:.1f}") # O :.1f formata o número para ter apenas 1 casa decimal.

# Passo 3: Utiliza a estrutura condicional if/elif/else para verificar a situação do aluno.

# A primeira verificação: a média é maior ou igual a 7?
if media >= 7.0:
    print("Situação: Aprovado! Parabéns!")

# Se a primeira verificação for falsa, ele testa a segunda: a média é maior ou igual a 5?
# Como ele só chega aqui se a média for MENOR que 7, este bloco cobre as médias de 5.0 a 6.9.
elif media >= 5.0:
    print("Situação: Recuperação. Estude um pouco mais!")

# Se nenhuma das condições anteriores for verdadeira, o programa executa o 'else'.
# Isso significa que a média é menor que 5.
else:
    print("Situação: Reprovado.")