# Questao 03 Soma dos elementos

# Crie uma lista com 8 números inteiros. 
# Calcule e exiba a soma de todos os elementos sem utilizar a
# função sum().

lista_de_numeros = [ 55 , 6, 7 , 21010, 35 , 40 , 5 , 10 ]

total = 0

for numeros in lista_de_numeros:
    total = total + numeros
print(f"soma dos elementos: {total} ")