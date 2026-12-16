# Atividade 2 de tratamento de erro - aula 19
def verificar_primo(numero): # função def
    contador = 0
    for i in range (1, numero +1):
        if numero % i == 0:
            contador = contador + 1
            if contador == 2:
                return "É primo"
            else:
                return "Não é primo"
try:
    numero = int(input("Digite um número inteiro: "))
    print(verificar_primo(numero))
except ValueError:
    print("Por favor, digite um número inteiro válido.")
