# atividade 2 da aula 16
frase = input("Digite a frase: ")
numero = len(frase)
print(f"A frase possui {numero} de caractere.")

numero = len(frase.replace(" ", "")) # .replace é usado para não contar espaços. Você deve usar .replace(" ", "")
print(f"A frase possui {numero} de caractere sem contar os espaços.")

# .replace(" ", "")
# o .replace(" ", "") substitui os espaços por um string vazia, ou seja, ele remove os espaços da frase.

ola = "ola mundo"
mundo = len(ola.replace(" ", ""))
print(mundo)
