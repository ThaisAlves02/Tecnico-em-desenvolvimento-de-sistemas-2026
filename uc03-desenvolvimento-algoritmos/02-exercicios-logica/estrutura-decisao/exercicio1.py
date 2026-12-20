# Par ou ímpar

# Crie um programa que pede um número inteiro ao usuário.
# O programa deve verificar se o número é Par ou Ímpar e exibir uma mensagem informando o resultado.

# Dica: Use o operador % (módulo) para verificar o resto da divisão por 2.

# Exemplos de saída esperada:
# Entrada: 4 -> Saída: "O número 4 é Par"
# Entrada: 7 -> Saída: "O número 7 é Ímpar"

# ========== SOLUÇÃO ==========
num = int(input("Digite um número inteiro: "))

if num % 2 == 0:
    print(f"Este número {num} é par")
else:
    print(f"Este número {num} é ímpar")