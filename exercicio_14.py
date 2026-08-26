# Questao 14 Compreensão de listas

# Considere numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]. 
# Crie, utilizando compreensão de listas: 
# uma lista com os quadrados; 
# uma lista somente com os pares; 
# e uma lista contendo apenas os números maiores que 5.

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(f"lista original de numeros: {numeros}")

quadrados_da_lista = [quadrados ** 2 for quadrados in numeros]
print(f"compreensao de listas (quadrados da lista): {quadrados_da_lista}")

pares_da_lista = [pares for pares in numeros if pares % 2 == 0]
print(f"compreensao de listas (apenas numeros pares): {pares_da_lista}")

maior_que_cinco = [ maior_que_cinco for maior_que_cinco in numeros if maior_que_cinco > 5]
print(f"compreensao de listas (numeros maiores que cinco): {maior_que_cinco}")