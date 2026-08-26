# Questao 09 Inserção e remoção

# Crie uma lista inicialmente vazia. Leia 5 números e utilize append() para inseri-los. 
# Depois, solicite um número ao usuário e remova sua primeira ocorrência, caso exista. 
# Exiba a lista antes e depois da remoção

import sys

minha_lista = []

iterador = 0
passos = 5

while iterador < passos:
    numeros_a_inserir = int(input(f"digite o {iterador+1}º numero: "))
    minha_lista.append(numeros_a_inserir)
    iterador = iterador + 1

print(f"\nvalores na lista antes de remover um valor: {minha_lista}")

valor_a_ser_removido = int(input("digite um numero pra remover da lista: "))

if valor_a_ser_removido in minha_lista:
    minha_lista.remove(valor_a_ser_removido)
else:
    print("erro valor nao existe na lista")
    sys.exit(0)

print(f"lista apos remocao do item: {minha_lista}")