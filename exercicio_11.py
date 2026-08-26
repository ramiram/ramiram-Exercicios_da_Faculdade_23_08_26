# Questao 11 Fatiamento

# Considere valores = [10, 20, 30, 40, 50, 60, 70, 80]. Utilizando slicing, 
# exiba: os quatro primeiros elementos; os três últimos; 
# os elementos das posições 2 a 5; e a lista invertida

valores = [10, 20, 30, 40, 50, 60, 70, 80]

print(f"quatros primeiros elementos: {valores[:4]}")
print(f"os três ultimos elementos: {valores[-3:]}")
print(f"os elementos das posicoes 2 a 5: {valores[2:6]}")
print(f"e a lista invertida: {valores[::-1]}")