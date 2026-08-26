# Questao 06 Contagem de pares e ímpares

# Dada uma lista com 10 números inteiros, conte quantos são pares e quantos são ímpares. 
# Exiba as duas quantidades ao final.

lista_inteiros = [1,2,3,4,5,6,7,8,9,10]

valores_pares = 0
valores_impares = 0

for valores in lista_inteiros:
    if valores % 2 == 0:
        valores_pares = valores_pares + 1
    else:
        valores_impares = valores_impares + 1

print(f"total pares: {valores_pares}")
print(f"total impares: {valores_impares}")