# Questao 18 Frequência dos elementos

# Dada uma lista de números inteiros, informe quantas vezes cada valor aparece. 
# Exemplo: para [2, 3, 2, 5, 3, 2], a saída deve indicar que 2 aparece 3 vezes, 3 aparece 2 vezes e 5 aparece 1 vez.

numeros = [2, 3, 2, 5, 3, 2]

contados = []

for numero in numeros:
    if numero not in contados:
        quantidade = numeros.count(numero)
        print(f"{numero} aparece {quantidade} vezes")
        contados.append(numero)