# Exemplo de escrita de arquivo
arquivo = open("exemplo.txt", "a")
for i in range (5):
    nome = input("Digite o seu nome: ")
    arquivo.write(nome + "\n")
arquivo.close()
