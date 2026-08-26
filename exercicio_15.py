# Questao 15

# Crie duas listas: uma com 5 nomes de alunos e outra com suas respectivas notas. 
# Percorra as listas simultaneamente e exiba o nome_aluno, a nota e a situação de cada aluno, 
# considerando aprovação com nota maior ou igual a 6.

alunos = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]
notas = [5.5, 7.5, 8.0, 6.0, 9.5]

for nome_aluno, nota_do_aluno in zip(alunos, notas):
    if nota_do_aluno >= 6:
        situacao = "aprovado"
    else:
        situacao = "reprovado"
    print(f"o aluno(a) {nome_aluno} foi {situacao} com a nota {nota_do_aluno}")