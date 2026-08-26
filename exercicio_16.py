# Questao 16 Lista de listas

# Crie uma matriz 3x3 utilizando listas de listas. 
# Exiba todos os elementos, a soma de todos os valores 
# e a soma de cada linha

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma_total = 0

# Exibir todos os elementos
print("Matriz:")

for linha in matriz:
    print(linha)

# Soma de todos os valores
for linha in matriz:
    for valor in linha:
        soma_total = soma_total + valor

print(f"\nSoma de todos os valores: {soma_total}")

# Soma de cada linha
print("\nSoma de cada linha:")

for i, linha in enumerate(matriz):
    soma_linha = 0

    for valor in linha:
        soma_linha = soma_linha + valor

    print(f"Linha {i + 1}: {soma_linha}")