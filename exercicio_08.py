# questao 08 Posição de um elemento

# Considere nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]. Solicite um nome ao usuário e
# informe a posição em que ele aparece. Caso não exista, informe que o nome não foi encontrado.

nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]

get_name = input("informe um nome: ").lower()

get_name = get_name.capitalize()

if get_name in nomes:
    posicao = nomes.index(get_name)
    print(f"o nome {get_name} foi encontrado na posicao: {posicao}")
else:
    print(f"o nome {get_name} informado, não foi encontrado")