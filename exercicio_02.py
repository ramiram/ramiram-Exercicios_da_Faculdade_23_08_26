# Questao 02 Percorrendo uma lista

# Considere a lista numeros = [7, 12, 5, 18, 3, 20]. 
# Percorra a lista e exiba cada elemento em uma linha.
# Depois, exiba somente os valores maiores que 10.

numeros = [7, 12, 5, 18, 3, 20]

print("**** mostrando a lista em cada linha ****")

for numero in numeros: 
    print(f"{numero}")

print("**** mostrando os valores da lista maiores que dez ****")

for maior_que_dez in numeros:
    if maior_que_dez > 10:
        print(f"{maior_que_dez}")