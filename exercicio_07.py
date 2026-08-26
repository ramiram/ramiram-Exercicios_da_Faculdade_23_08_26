# Questao 07 Busca de um elemento

# Leia 8 números e armazene-os em uma lista. Depois, solicite ao usuário um número para pesquisar.
# Informe se ele está ou não na lista. Não utilize index() para realizar a busca.

minha_lista = [ ]

for i in range(1,9):
    numeros = int(input(f"digite o {i}º valor: "))
    minha_lista.append(numeros)

numero = int(input("\ndigite um numero: "))
if numero in minha_lista:
    print("\no numero está na lista")
else:
    print("\no numero nao existe na lista")