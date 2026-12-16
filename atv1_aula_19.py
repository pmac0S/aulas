#ATIVIDADE DE TRATAMENTO DE ERRO:
import math # biblioteca de matemática

while True:
    try: # tratamento de erro "try" - tenta executar o código
        num = int(input("Digite um número inteiro: ")) # O usuário insere um número inteiro
        if num > 0: # Se o número for maior que zero:
            raiz = math.sqrt(num) # calcula a raiz quadrada do número inserido pelo usuário, com base na biblioteca importada "import math"
            print (f"A raiz do número {num} é: {raiz}")
            break # saída do resultado da raiz, usando um f-string
        else: # caso contrário (o número for negativo)
            print("Por favor digite um número positivo!") # printa pra inserir um número válido (positivo)
    except ValueError: # o tratamento de erro "except ValueError" para caso o usuário escreva o número por extenso ao invés de digitar
        print("Por favor, digite um número válido.") # printa para inserir um número válido

# Aprendeu tratamento de erro (try, except ValueError, biblioteca de matemática (import math), raiz quadrada (math.sqrt)
# Relembrou estrutura de repetição (While True)
