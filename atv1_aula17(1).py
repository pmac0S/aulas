arquivo = open("canil.txt", "a")
nome = []
raca = []
for i in range (5):
    nom = input(f"Digite o {i+1} nome: ")
    nome.append(nom)
    rac = input(f"Digite a {i+1} raça: ")
    raca.append(rac)
    arquivo.writelines(f"nome: {nom} === raça: {rac}\n")
arquivo.close()
