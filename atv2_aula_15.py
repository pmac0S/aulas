# atividade 2 da aula 15
# calculadora
operacao = input("Deseja realizar uma operação? [S] ou [N]: ").upper()
if operacao == "N":
    print("Programa encerrado")
while operacao == "S":
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))
    print("\n[S] - soma\n[SUB] - subtração\n[M] - multiplicação\n[D] - divisão")
    escolha = input("Digite a operação desejada: ").upper()
    if escolha == "S":
        soma = num1 + num2
        print(f"{num1} + {num2} = {soma}")
    elif escolha == "SUB":
        subtracao = num1 - num2
        print(f"{num1} - {num2} = {subtracao}")
    elif escolha == "M":
        multiplicacao = num1 * num2
        print(f"{num1} * {num2} = {multiplicacao}")
    elif escolha == "D":
        divisao = num1 / num2
        print(f"{num1} / {num2} = {divisao}")
    else:
        print("Opção inválida")

# como fazer essa calcualdora com função?

# atividade 2 da aula 15
# calculadora com funções

def soma(num1, num2):
    return num1 + num2


def subtracao(num1, num2):
    return num1 - num2


def multiplicacao(num1, num2):
    return num1 * num2


def divisao(num1, num2):
    return num1 / num2


operacao = input("Deseja realizar uma operação? [S] ou [N]: ").upper()

while operacao == "S":
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))

    print("\n[S] - soma")
    print("[SUB] - subtração")
    print("[M] - multiplicação")
    print("[D] - divisão")

    escolha = input("Digite a operação desejada: ").upper()

    if escolha == "S":
        print(f"{num1} + {num2} = {soma(num1, num2)}")

    elif escolha == "SUB":
        print(f"{num1} - {num2} = {subtracao(num1, num2)}")

    elif escolha == "M":
        print(f"{num1} * {num2} = {multiplicacao(num1, num2)}")

    elif escolha == "D":
        if num2 == 0:
            print("Não é possível dividir por zero!")
        else:
            print(f"{num1} / {num2} = {divisao(num1, num2)}")

    else:
        print("Opção inválida")

    operacao = input("\nDeseja realizar outra operação? [S] ou [N]: ").upper()

print("Programa encerrado")
