# Atividade 2 da aula 17
nomes = []
sobrenomes = []
idades = []

quantidade = int(input("Digite a quantidade de pessoas: "))

for i in range(quantidade):
    nome = input(f"Digite o {i+1}º nome: ")
    sobrenome = input(f"Digite o {i+1}º sobrenome: ")
    idade = int(input(f"Digite a idade da {i+1}ª pessoa: "))

    while idade < 0:
        print("Idade inválida.")
        idade = int(input("Digite novamente a idade: "))

    nomes.append(nome)
    sobrenomes.append(sobrenome)
    idades.append(idade)

arquivo = open("nomes.txt", "w", encoding="utf-8")

arquivo.write(f"Há {quantidade} pessoas cadastradas.\n")

for i in range(quantidade):
    arquivo.write(f"Nome: {nomes[i]} {sobrenomes[i]} Idade: {idades[i]}\n")

arquivo.close()

arquivo = open("nomes.txt", "r", encoding="utf-8")

print(arquivo.read())

arquivo.close()
