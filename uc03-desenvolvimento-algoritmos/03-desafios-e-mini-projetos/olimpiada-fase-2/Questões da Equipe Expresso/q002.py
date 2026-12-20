# Equipe resolutora: Dígito 0100
# Integrantes: Ryan, Thais, Pedro, Jorge
#
# Questão: Cadastro de Emprego
# Equipe autora: Expressos Vermelhos de Monty

funcionarios = []

while True:
    print("-- Cafeteria --")

    while True:
        nome = input("Digite o nome do funcionário: ")
        if len(nome) < 3:
            print("Nome curto, digite novamente.")
        else:
            break

    while True:
        idade = int(input("Digite a idade do funcionário: "))
        if idade > 150:
            print("Idade inválida, digite novamente.")
        else:
            break

    while True:
        salario = float(input("Digite o salário do funcioário: "))
        if salario < 0:
            print("Salário inválido, digite novamente.")
        else:
            break

    estado_civil = input("Digite o estado civil do funcionário (C, S, V, D): ")
    sexo = input("Digite o sexo do funcionário: ")

    op = input("Deseja continuar? (S/N): ")
    if op.upper == "S":
        continue
    elif op.upper == "N":

        novo = {
            "nome": nome,
            "idade": idade,
            "salário": salario,
            "estado civil": estado_civil,
            "sexo": sexo
            }
        
        funcionarios.append(novo)

        break


print("Exibindo funcionários:")
for i, func in enumerate(funcionarios):
    print(f"""{i+1}. {func["nome"]}
Idade: {func["idade"]} anos
Salário: R$ {func["salário"]:.2f}
Estado Civil: {func["estado civil"]}
Sexo: {func["sexo"]}""")