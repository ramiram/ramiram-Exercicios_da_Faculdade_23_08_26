# Questao 19 Problema real — Controle de estoque

# Uma pequena loja possui os produtos ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"] 
# e as respectivas quantidades [12, 25, 4, 3, 8]. 
# Desenvolva um programa que permita consultar um produto, alterar sua quantidade e listar os produtos com estoque inferior a 5 unidades. 
# Ao final, informe qual produto possui a maior quantidade em estoque.

produtos = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"]
quantidades = [12, 25, 4, 3, 8]

while True:
    print("\n--- MENU ---")
    print("1 - Consultar produto")
    print("2 - Alterar quantidade")
    print("3 - Listar estoque inferior a 5")
    print("4 - Mostrar produto com maior estoque")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":

        produto = input("Digite o nome do produto: ").strip()

        encontrado = False

        for i in range(len(produtos)):
            if produtos[i].lower() == produto.lower():
                print(f"{produtos[i]}: {quantidades[i]} unidades")
                encontrado = True
                break

        if not encontrado:
            print("Produto não encontrado.")

    elif opcao == "2":

        produto = input("Digite o nome do produto: ").strip()

        encontrado = False

        for i in range(len(produtos)):
            if produtos[i].lower() == produto.lower():

                entrada = input("Digite a nova quantidade: ").strip()

                if entrada.isdigit():
                    quantidades[i] = int(entrada)

                    print(
                        f"Estoque de {produtos[i]} "
                        f"alterado para {quantidades[i]} unidades."
                    )
                else:
                    print("Quantidade inválida.")

                encontrado = True
                break

        if not encontrado:
            print("Produto não encontrado.")

    elif opcao == "3":

        print("\n--- ESTOQUE INFERIOR A 5 ---")

        encontrou = False

        for i in range(len(produtos)):
            if quantidades[i] < 5:
                print(f"{produtos[i]}: {quantidades[i]} unidades")
                encontrou = True

        if not encontrou:
            print("Nenhum produto possui estoque inferior a 5.")

    elif opcao == "4":

        maior = quantidades[0]
        indice_maior = 0

        for i in range(1, len(quantidades)):
            if quantidades[i] > maior:
                maior = quantidades[i]
                indice_maior = i

        print(
            f"\nMaior estoque: {produtos[indice_maior]} "
            f"com {maior} unidades."
        )

    elif opcao == "5":

        print("Programa encerrado.")
        break
    
    else:
        print("Opção inválida.")