# Questao 04 Média de uma lista

# Considere notas = [7.5, 8.0, 6.0, 9.5, 5.5]. 
# Calcule a média manualmente, percorrendo a lista. Ao final,
# informe a média com duas casas decimais.

notas = [7.5, 8.0, 6.0, 9.5, 5.5]

soma_se_elementos = 0
quantidade_dos_elementos = 0

for nota in notas:
    soma_se_elementos = soma_se_elementos + nota
    quantidade_dos_elementos = quantidade_dos_elementos + 1

media = soma_se_elementos / quantidade_dos_elementos

print(f"media final: {media:.2f}")