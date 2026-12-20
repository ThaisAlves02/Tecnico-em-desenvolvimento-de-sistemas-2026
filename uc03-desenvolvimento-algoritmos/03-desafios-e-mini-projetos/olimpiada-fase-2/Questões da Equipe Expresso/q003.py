# Equipe resolutora: Dígito 0100
# Integrantes: Ryan, Thais, Pedro, Jorge
#
# Questão: Lista de Compras
# Equipe autora: Expressos Vermelhos de Monty


produtos = []

while True:
    nome = input("Digite o nome do produto (0 para encerrar): ")
    qtd = int(input("Digite a quantidade: "))
    if nome == "0":
        break
    else:
        novo = {"nome": nome, "quantidade": qtd}
        produtos.append(novo)

for produto in produtos:
    print(f"{produto["nome"]} - {produto["quantidade"]}")