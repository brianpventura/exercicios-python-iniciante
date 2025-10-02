# Passo 1: Definindo a função.
# 'def' é a palavra-chave para definir uma função.
# 'verificar_situacao' é o nome que demos à função.
# '(nota1, nota2)' são os parâmetros: os dados que a função precisa para trabalhar.
def verificar_situacao(nota1, nota2):
    """
    Esta função calcula a média de duas notas e retorna a situação do aluno.
    """
    # Passo 2: Calcula a média.
    media = (nota1 + nota2) / 2

    # Passo 3: Verifica a situação.
    if media >= 7.0:
        situacao = "Aprovado! Parabéns!"
    elif media >= 5.0:
        situacao = "Recuperação. Estude um pouco mais!"
    else:
        situacao = "Reprovado."

    # Passo 4: Retorna o valor calculado.
    # O 'return' envia o valor da variável 'situacao' para fora da função.
    return situacao

# --- Programa Principal ---

# Passo 5: Pede as notas ao usuário.
primeira_nota = float(input("Digite a primeira nota: "))
segunda_nota = float(input("Digite a segunda nota: "))

# Passo 6: Chama a função.
# Passamos as notas do usuário como argumentos para a função.
# O valor que a função retorna é guardado na variável 'resultado_final'.
resultado_final = verificar_situacao(primeira_nota, segunda_nota)

# Passo 7: Exibe o resultado.
print(f"\nSituação: {resultado_final}")