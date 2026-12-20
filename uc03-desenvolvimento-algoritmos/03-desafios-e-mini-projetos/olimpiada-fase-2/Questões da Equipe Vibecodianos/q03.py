# Equipe resolutora: Dígito 0100
# Integrantes: Ryan, Thais, Pedro, Jorge
#
# Questão: Simulador de um Pagamento
# Equipe autora: VibeCodianos


conta = float(input("Digite o valor de sua conta para pagar: "))

while True:
    print("""Escolha a opção de pagamento:
    1. À vista dinheiro com 10% de desconto.
    2. À vista no cartão com 5% de desconto.
    3. Até 2 parcelas no cartão sem desconto.
    4. 3 parcelas ou mais com 20% de juros do total da compra.
          
    0. Sair""")
    op = input("Digite sua escolha: ")
    if op == "1":
        valor = conta * 0.9
        print(f"""1. À vista dinheiro com 10% de desconto.
    Valor final: {valor}""")

    elif op == "2":
        valor = conta * 0.95
        print(f"""2. À vista no cartão com 5% de desconto.
    Valor final: {valor}""")
        
    elif op == "3":
        valor = conta / 2
        print(f"""3. Até 2 parcelas no cartão sem desconto.
    Valor final: 2 x {valor}""")
        
    elif op == "4":
        valor = conta * 1.2
        print(f"""3 parcelas ou mais com 20% de juros do total da compra.
    Valor final: 3 x {valor}""")
        
    elif op == "0":
        break
    else:
        print("Opção inválida.")