#AULA 19 - tratamento de erro

#tratamento de erro - LÓGICO: relacionados a logica do programador
num1 = input()
num2 = input()
resp = num1 / num2

#tratamento de erro - AMBIENTE:  relacionados ao ambiente de execução
file_name = input("file name: ")
file = open(file_name)
print(file.read())

#o tratamento de erro serve para nãoi encerrar um prgrama mesmo com algum erro, seja do programador ou do usuário. Ele serve para manter o código funcionando.

#erro de idade:
try:
    idade = int(input("Digite a sua idade: "))
    print(f"idade:{idade}")
except ValueError:
    print("Por favor, digite um número válido.")

# tratamento de erro:
# except ValueError, erro de valores
# except NameError, erro de nomes
# except ZeroDivisionError, divisão por zero
# except FileNotFoundError, arquivo não encontrado
