#Exercício 8
#Crie um programa que peça ao usuário que digite 4 notas de uma disciplina. Calcule e exiba a 
#média das notas.

print("### Calculadora de média de notas ###")
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))
n4 = float(input("Digite a quarta nota: "))

media = (n1+n2+n3+n4)/4

print(f"A média das notas é: {media:.2f}")