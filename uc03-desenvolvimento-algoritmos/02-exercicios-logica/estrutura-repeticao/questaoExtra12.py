# Questão 24 - Média das notas
# Enunciado: Faça um programa que calcule o mostre a média aritmética de N notas.

somaNotas = 0
qtdNotas = 0

while True:
    nota = float(input("Digite a nota do aluno (0 para sair): "))
    
    if nota == 0:
        break
    
    somaNotas += nota
    qtdNotas += 1 
    media = somaNotas / qtdNotas 
    
print(f"Média: {media}")