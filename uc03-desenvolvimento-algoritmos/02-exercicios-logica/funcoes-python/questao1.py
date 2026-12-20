## Nível 1 — Declaração e Chamada

# Questão 1

# Você vai criar uma função que exibe um cabeçalho formatado no terminal — útil para organizar a saída de qualquer sistema.

# O que fazer:

#1. Declare uma função chamada cabecalho que receba um parâmetro chamado `titulo`.
#2. Dentro da função, exiba:
   #- Uma linha com 40 caracteres
   #- O título recebido centralizado (use o método `.center(40)`)
   #- Outra linha com 40 caracteres
#3. Fora da função, chame cabecalho três vezes com os títulos `"CADASTRO DE CLIENTES"`, `"RELATÓRIO DE VENDAS"` e `"CONFIGURAÇÕES"`.

# Saída esperada para cabecalho ("CADASTRO DE CLIENTES"):

#----------------------------------------
          #CADASTRO DE CLIENTES
#----------------------------------------

# ============= SOLUÇÃO =============
def cabecalho (titulo):
    print(f"""
----------------------------------------
{titulo.center(40)}
----------------------------------------
""")
    # espaco = int((40-len(titulo))/2)
    # print("-"*40)
    # print(f"{" "*espaco}{titulo}{" "*espaco}")
    # print("-"*40)
    
cabecalho("CADASTRO DE CLIENTES")
cabecalho("RELATÓRIO DE VENDAS")
cabecalho("CONFIGURAÇÕES")