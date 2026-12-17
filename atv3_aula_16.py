for i in range (1, 4):
    print(f"\nPessoa {i}")
    multa = float(input("Digite o valor da multa: "))
    calculo = multa + (multa * 0.05)
    print(f"O valor {i}: R$ {calculo}")
