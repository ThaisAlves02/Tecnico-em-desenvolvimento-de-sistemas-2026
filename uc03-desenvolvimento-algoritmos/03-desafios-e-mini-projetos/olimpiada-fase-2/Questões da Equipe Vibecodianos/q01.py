# Equipe resolutora: Dígito 0100
# Integrantes: Ryan, Thais, Pedro, Jorge
#
# Questão: Simulador de Emprestimo bancario
# Equipe autora: VibeCodianos


valor_do_banco = float(input("Digite o valor da casa para financiar: "))
salario = float(input("Digite seu salário: "))
tempo = int(input("Digite quanto tempo de financiamento (em meses): "))

valor_mes = valor_do_banco/tempo

maximo = salario*0.3

if valor_mes > maximo:
    print(f"Emprestimo negado, pois o valor mensal para pagamento é maior que seu salário.")
    print(f"""
    Salário: {salario}
    Valor máximo para financiar: {maximo}
    
    Parcela durante {tempo} meses: {valor_mes}""")
else:
    print(f"Emprestimo aprovado!")
    print(f"""
    Salário: {salario}
    Valor máximo para financiar: {maximo}
    
    Parcela durante {tempo} meses: {valor_mes}""")