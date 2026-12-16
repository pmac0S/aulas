# atividade 1 da aula 18
sushi = []
churrasco = []
for i in range(10):
    votacao = int(input("Digite 1-Sushi ou 2-Churrasco: "))
    if votacao == 1:
        sushi.append(1)
    elif votacao == 2:
        churrasco.append(1)

if len(sushi) > len(churrasco):
    print(f"Sushi venceu com {len(sushi)} votos")
elif len(churrasco) > len(sushi):
    print(f"Churrasco venceu com {len(churrasco)} votos.")
else:
    print("Empate.")
comida = open("sushi.txt", "w")
comida.write(f"Sushi: {len(sushi)} votos\n Churrasco: {len(churrasco)} votos")
comida.close()
