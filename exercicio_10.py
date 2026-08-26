# questao 10 Ordenação

# Considere numeros = [18, 5, 12, 3, 20, 7, 9]. Exiba a lista original, depois a lista em ordem crescente e
# finalmente em ordem decrescente. Utilize sort() ou sorted() e explique, em comentário no código, a
# diferença entre eles.

numeros = [18, 5, 12, 3, 20, 7, 9]

print(f"lista original: {numeros}")

print("*"*80)

# .sort() é um metodo proprio das listas em python , que modifica apenas a lista em si.
# nesse caso retorna a lista ordenada em ordem crescente
numeros.sort() 
print(f"lista modificada com sort: {numeros}")

# ao passo que sorted() é uma função interna de python que nesse caso constrói uma nova lista ordenada à partir de um iterável.
# Aqui a função interna também retorna uma lista ordenada em ordem crescente
sorted(numeros) 
print(f"lista modificada com sorted: {numeros}")

print("*"*80)

# tanto o metodo .sort() recebe um parametro nomeado booleano .sort(reverse=True) que permite reverter a lista
# Em ordem decrescente 
numeros.sort(reverse=True) 
print(f"lista modificada com sort e parametro reverse: {numeros}")

# a função interna sorted() também recebe um parametro nomeado booleano sorted(reverse=True) que também permite reverter a lista
# Em ordem decrescente
sorted(numeros,reverse=True)
print(f"lista modificada com sorted e parametro reverse: {numeros}")