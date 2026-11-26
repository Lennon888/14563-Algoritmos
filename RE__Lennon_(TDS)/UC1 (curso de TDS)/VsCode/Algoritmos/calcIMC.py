print("### Calculadora de IMC ###")
nome = input("Digite o seu nome: ")
altura = float(input("Digite a sua altura: "))
peso = float(input("Digite o seu peso: "))
imc=peso/(altura**2)
#print(f"{nome}, seu IMC é de: ", round(imc,2)) outra maneira de escrever

if imc<18.5:
    resultado ="abaixo do peso"
elif imc<24.9:
    resultado="peso ideal"
elif imc<29.9:
    resultado="sobrepeso"
elif imc<34.9:
    resultado="obesidade grau I"
elif imc<39.9:
    resultado="obesidade grau II"
else:
    resultado="obesidade grau III"

print(f"{nome}, seu IMC é de: {imc:.2f} e você está com: {resultado}")
