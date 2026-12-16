# Exemplo 2 de manipulação de arquivo da aula 17
nomes_completos = []
for i in range(5):
    nome = input("Digite o seu nome: ")
    sobrenome = input("Digite o seu sobrenome: ")
    nomes_completos.append(f"{nome} {sobrenome}")

arquivo = open("nomes.txt", "w")
arquivo.writlines("\n".join(nomes_completos)+"\n")
arquivo.close()
