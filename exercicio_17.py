# Questao 17 Segundo maior valor

# Dada uma lista de números inteiros, encontre o segundo maior valor distinto sem utilizar sort().
# Considere que a lista possui pelo menos dois valores distintos.

numeros = [10, 10, 5, 20, 15]

maior = numeros[0]
segundo_maior = None

for numero in numeros[1:]:

    if numero > maior:
        segundo_maior = maior
        maior = numero

    elif numero != maior:
        if segundo_maior is None or numero > segundo_maior:
            segundo_maior = numero

print(f"Maior: {maior}")
print(f"Segundo maior: {segundo_maior}")