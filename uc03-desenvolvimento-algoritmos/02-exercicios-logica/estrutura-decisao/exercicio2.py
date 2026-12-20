# Controle de acesso por altura

# Crie um programa que pede a altura de uma pessoa (em metros).
# O programa deve verificar se a pessoa pode entrar em uma atração:


# Exemplos:
# Altura > 1.40 -> Exibir: "Entrada Liberada"
# Altura <= 1.40 -> Exibir: "Entrada Negada"

# ========== SOLUÇÃO ==========
altura = float(input("Digite a sua altura: "))

if altura > 1.40:
    print("Entrada Liberada")
elif altura <= 1.40:
    print("Entrada Negada")
else:
    print("Digite um valor válido")