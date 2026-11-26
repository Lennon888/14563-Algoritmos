# Exercício 3  
# Crie um programa que peça ao usuário para digitar um número e uma palavra (string). 
# Compare o número com a string utilizando os operadores == e !=. Converta o número para 
# uma string antes da comparação.

palavra = input("Digite a palavra: ")
num = int(input("Digite um número para comparar com uma palavra: "))
numToString = str(num)

if (numToString == palavra):
    print("Num e palavra são iguais!")
else:
    print("São diferentes")
