# questao 20 Problema real — Análise de vendas

# Uma empresa registrou as vendas de uma semana na lista vendas = [1250, 980, 1430, 2100, 1750, 890, 1620]. 
# Desenvolva um programa que calcule o total vendido, a média diária, a maior e a menor venda, 
# quantos dias ficaram acima da média e o percentual de dias acima da média.

vendas = [1250, 980, 1430, 2100, 1750, 890, 1620]

if vendas:
    # Total
    total = sum(vendas)

    # Média
    media = total / len(vendas)

    # Maior e menor
    maior = max(vendas)
    menor = min(vendas)

    # Dias acima da média
    dias_acima = 0

    for venda in vendas:
        if venda > media:
            dias_acima += 1

    # Percentual
    percentual = (dias_acima / len(vendas)) * 100

    print(f"Total vendido: R$ {total:.2f}")
    print(f"Média diária: R$ {media:.2f}")
    print(f"Maior venda: R$ {maior:.2f}")
    print(f"Menor venda: R$ {menor:.2f}")
    print(f"Dias acima da média: {dias_acima}")
    print(f"Percentual de dias acima da média: {percentual:.2f}%")

else:
    print("Não existem vendas registradas.")