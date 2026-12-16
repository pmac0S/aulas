# Atividade da aula 15 (resolução)
def perda_peso(peso_inicial, peso_atual):
    diferenca = peso_inicial - peso_atual
    if diferenca <= 0:
        print("Não houve perda de peso")
    else:
        percentual = (diferenca / peso_inicial) * 100
        print(f"A perda de peso foi: {percentual:.2f}%")
peso_inicial = float(input("Peso inicial (kg): "))
peso_atual = float(input("Peso atual (kg): "))
perda_peso(peso_inicial, peso_atual)
