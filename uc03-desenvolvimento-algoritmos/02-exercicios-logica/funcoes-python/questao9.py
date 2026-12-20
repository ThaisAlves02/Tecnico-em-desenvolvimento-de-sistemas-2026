# Questão 9 — Nível 5 (Escopo)
# Código:
# x = 10
# def dobrar():
#     x = 20
#     print(x)
# dobrar()
# print(x)
#
# Perguntas:
# a) O que será impresso? → 20 (escopo local), 10 (escopo global).
# b) x = 20 dentro da função NÃO altera o x externo.
# c) Reescreva:
#    def dobrar(num):
#        return num * 2
#    x = 10
#    print(f"O dobro de {x} é {dobrar(x)}")