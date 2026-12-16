# Exemplo 2 de manipulação de arquivo da aula 17
nomes_completos = []
for i in range(5):
    nome = input(f"Digite o {i+1}º nome: ")
    sobrenome = input(f"Digite o {i+1}º sobrenome: ")
    nomes_completos.append(f"{nome} {sobrenome}")

arquivo = open("nomes.txt", "w")
arquivo.writelines("\n".join(nomes_completos)+"\n")
arquivo.close()
