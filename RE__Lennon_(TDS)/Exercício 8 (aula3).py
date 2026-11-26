# Exercício 8  
# Crie um programa que peça ao usuário para digitar uma palavra e um número. O programa 
# deve verificar se o número é maior que 10 e, caso seja, imprimir "O número é maior que 
# 10". Caso contrário, deve verificar se a palavra digitada é "Python" e imprimir "Você 
# digitou Python"

palavra = input("Digite uma palavra: ").strip()
num = int(input("Digite um número: "))

if num > 10:
    print(f"O número digitado: {num} é maior que 10")
else:
    if palavra.lower() == "Python":
        print("Você digitou Python")
    