print("-"*36)
print("Programa de adivinhar a senha")
print("-"*36)
while True:
    senha = (input("Digite sua senha: "))
    if senha != "SenacTech":
        print("\nSenha incorreta! Tente Novamente!\n")
        continue
    else:
        print("\n Você acertou a senha! Parabéns")
        break