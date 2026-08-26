# Questao 13 Valores acima da média

# Leia 10 números reais e armazene-os em uma lista. Calcule a média 
# e depois exiba somente os valores que ficaram acima da média.

notas_alunos = []

contador = 0
passos = 10

while contador < passos:
    notas = float(input(f"digite sua {contador+1}ª nota: "))
    notas_alunos.append(notas)
    contador = contador + 1

media_das_notas = sum(notas_alunos) / len(notas_alunos)

print("*"*80)

for nota in notas_alunos:
    if nota > media_das_notas:
        print(f"notas acima da média: {nota}") 