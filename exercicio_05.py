# Questao 05 Maior e menor valor

# Crie uma lista de números inteiros 
# e determine o maior e o menor elemento sem utilizar max() ou min().

lista_de_inteiros = [ 55 , 6, 700 , 21 , 35 , 40 , 3 , 10 ]

maior = lista_de_inteiros[0]
menor = lista_de_inteiros[0]

for valores in lista_de_inteiros:
    if valores < menor:
        menor = valores
    if valores > maior:
        maior = valores

print(f"maior valor encontrado: {maior}")
print(f"menor valor encontrado: {menor}")