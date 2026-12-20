# Equipe resolutora: Dígito 0100
# Integrantes: Ryan, Thais, Pedro, Jorge
#
# Questão: Simulador de Alistamento Militar
# Equipe autora: VibeCodianos


nome = input("Digite seu nome: ")
ano = int(input("Digite o ano que você nasceu: "))

idade = 2026 - ano

if idade >= 18:
    print(f"""Você já pode se alistar!
    Idade: {idade}""")
else:
    print(f"""Você não pode se alistar!
    Idade: {idade}""")