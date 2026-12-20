# Equipe resolutora: Dígito 0100
# Integrantes: Ryan, Thais, Pedro, Jorge
#
# Questão: Organizar os Rankings
# Equipe autora: Expressos Vermelhos de Monty

qtd = int(input("Digite quantos participantes vocêr quer cadastrar: "))

nomes = []
tempos = []

for i in range(qtd):
    nome = input(f"Digite o nome do {i+1}° participante: ")
    tempo = float(input("Digite quanto tempo ele levou para finalizar a prova (em minutos): "))

    if len(tempos) == 0:
        nomes.append(nome)
        tempos.append(tempo)
    else:
        posicao = len(tempos)
        for i in range(len(tempos)):
            posicao = i
            break

        nomes.insert(posicao, nome)
        tempos.insert(posicao, tempo)

print("=== RANKING FINAL DA COMPETIÇÃO ===")
for i in range(qtd):
    print(f"{i+1}° Lugar: {nomes[i]} - {tempos[i]} minutos")