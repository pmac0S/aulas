# atividade 2 da aula 16

# SEM FUNÇÃO:
frase = input("Digite a frase: ")
contagem_palavras = len(frase.split())
print(contagem_palavras)

# COM FUNÇÃO: ERRADO!
def frases(contagem):
    frases = input("Digite a frase: ")
    contagem = len(frases.split())
    print(contagem)

# precisa usar return

# COM FUNÇÃO: CORRETO!
def frases (frase): # frases é só o nome da função, não indica nada, a variável em si esta entre parentese (frase), ela sim é algo a ser usado
    contagem = len(frase.split())
    return contagem
frase = input("Digite a frase: ")
print(frases(frase))

def frases(frase):
    contagem=len(frase.split())
    return contagem
frase = input("Digite a frase: ")
print(frases(frase))
