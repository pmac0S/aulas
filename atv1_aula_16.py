# atividade 1 da aula 16
# não entendi muito bem
def numeros_selecionados(lista, limite_superior, limite_inferior):
    numeros = []
    for numero in lista:
        if limite_inferior <= numero <= limite_superior:
            numeros.append(numero)
    return numeros

numeros = []
for i in range(10):
    numeros.append(int(input("Digite um número inteiro: ")))

limite_inferior = int(input("Digite o limite inferior: "))
limite_superior = int(input("Digite o limite superior: "))

print(numeros_selecionados(numeros, limite_superior, limite_inferior))
