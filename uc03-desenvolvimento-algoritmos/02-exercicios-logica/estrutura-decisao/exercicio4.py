# Classificação por faixa etária

# Crie um programa que pede a idade de uma pessoa e exibe a faixa etária correspondente:

# 0 - 17 anos -> "Criança"
# 18 - 59 anos -> "Adulto"
# 60+ anos -> "Sênior"
# Valor negativo -> "Alienígena!" (Idade inválida)

# ========== SOLUÇÃO ==========
idade = int(input("Digite a sua idade: "))

if idade > 0 and idade < 17:
    print("Criança")
elif idade >= 18 and idade <= 59:
    print("Adulto")
elif idade > 60:
    print("Sênior")
else:
    print("Alienígena")
