brinquedos = {}
for i in range (3):
    nome = input("Digite o nome do produto: ")
    quantidade = int(input("digite a quantidade do produto: "))
    brinquedos[nome] = quantidade # a atribuição do que é cada coisa dentro das chaves
print("\n=== brinquedos cadastrados ===")
for produto, qtd in brinquedos.items(): # .items() vai percorrer a lista, as variaveis produto, qtd significam respectivamente nome e quantidade (quando o usuáro insere os valores)
    print(f"produtos: {produto}")
    print(f"quantidade: {qtd}")
    print("----------------")
