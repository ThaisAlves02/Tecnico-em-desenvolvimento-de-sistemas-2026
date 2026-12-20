itens  = ["X-Burguer", "X-Salada", "Fritas", "Refrigerante", "Suco", "Sorvete"]
precos = [18.50, 21.00, 9.00, 6.50, 7.00, 8.00]
clientes = []
faturamento = 0

print("🍔 Byte Burguer 🍟")

while True: # Etapa 3 - Loop de atendimento
    print()
    print("=== CARDÁPIO ===")
    for i, item in enumerate(itens): # Etapa 1 - Exibir o cardápio
        print(f"{i + 1}. {item} ........ R$ {precos[i]:.2f}")

    print()

    item_cliente = [] # Etapa 2 - Preparar as estruturas de dados
    valor_pedido = []

    print("-- Bem vindo! Faça seu pedido! --")
    print()
    cliente = input("Digite o nome do cliente: ")
    clientes.append(cliente)
    print()
    while True: # Etapa 4 - Loop de pedidos
        pedido = int(input("Digite o número do pedido (Digite 0 para sair): "))
        if pedido == 0:
            break
        elif pedido >= 1 and pedido <= 6:
            item_cliente.append(itens[pedido-1])
            valor_pedido.append(precos[pedido-1])
        else:
            print("Pedido inválido, digite novamente. ❗")
    
    print()

    print(f">> Pedidos de {cliente}") # Etapa 5 - Resumo do pedido
    for j, p in enumerate(item_cliente):
        print(f"{j+1} - {p} ........... R$ {valor_pedido[j]:.2f}")

    if len(item_cliente) >= 4: # Bônus 2 - Desconto por volume
        print("O cliente recebeu um desconto de 10% no seu pedido! 🎉")
        print(f"Total: R$ {sum(valor_pedido) * 0.9:.2f}")
    else:
        print(f"Total: R$ {sum(valor_pedido):.2f}")
    
    faturamento += sum(valor_pedido)

    print()
    fim = input("Digite 'Fim' para finalizar ou 'Enter' para continuar --> ") # Etapa 6 — Fechar o pedido e passar para o próximo
    if fim.upper() == "FIM":
        break

print()
print("-- Relatório do dia --") # Etapa 7 - Relatório final

print(f"Total de clientes atendidos: {len(clientes)}")

print("Clientes do dia: ")
contador = 1
for c in clientes:
    print(f"{contador} - {c}")
    contador + 1

print(f"Valor mais -caro- do cardápio: R$ {max(precos):.2f}")
print(f"Valor mais -barato- do cardápio: R$ {min(precos):.2f}")

print(f"Faturamento total do dia: R$ {faturamento:.2f}")