numero_secreto =42
chute_str = input("digite seu numero")
chute = int(chute_str)
print("voce digitou",chute)
if(numero_secreto == chute):
    print("voce acertou")
else:
    print("voce errou")
    print(" Fim do jogo")