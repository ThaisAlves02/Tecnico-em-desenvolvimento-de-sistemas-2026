# Questão 5 — Nível 3 (Valor Padrão)
# Uma loja quer aplicar descontos variados em seus produtos.
# Quando nenhum desconto for informado, usar 10% automaticamente.
#
# O que fazer:
# 1. Função aplicar_desconto(preco, desconto=10).
# 2. Calcular valor_desconto = preco * desconto / 100
#    preço_final = preco - valor_desconto
# 3. Exibir valores formatados com duas casas decimais.
# 4. Chamadas:
#    - aplicar_desconto(200.00) → desconto padrão 10%
#    - aplicar_desconto(200.00, 5) → desconto 5%
#    - aplicar_desconto(200.00, desconto=20) → desconto 20%