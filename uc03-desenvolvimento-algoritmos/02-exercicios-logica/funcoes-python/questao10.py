# Questão 10
# Código com erro:
# contador = 0
# def incrementar():
#     contador += 1
# incrementar()
# print(contador)
#
# Perguntas:
# a) Erro: UnboundLocalError → variável local usada sem inicialização.
# b) Correção sem global:
#    def incrementar(valor):
#        return valor + 1
#    contador = 0
#    contador = incrementar(contador)
#    contador = incrementar(contador)
#    contador = incrementar(contador)
#    print(contador)  # → 3