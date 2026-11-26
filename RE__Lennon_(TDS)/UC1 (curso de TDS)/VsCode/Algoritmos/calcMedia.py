print("### Calculadora de média de notas ###")
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media = (n1+n2+n3)/3

if media >= 7:
    print(f"Você está aprovado com a média:{media:.2f}")
elif 6> media <7:
    print(f"Você está de recuperação com a média:{media:.2f}")
else:
    print(f"Você está reprovado com a média:{media:.2f}")

    

