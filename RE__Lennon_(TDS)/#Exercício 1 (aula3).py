#Exercício 1 
#Crie um programa que peça ao usuário para digitar dois números e compare-os utilizando 
#os operadores >, <, >=, <=, ==, !=. Imprima o resultado de cada comparação de forma clara 
#e explicativa.

numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

if numero1 > numero2:
    print(f"{numero1} é maior que {numero2}")
elif numero1 == numero2:
    print(f"{numero1} é igual a {numero2}")
elif numero1 < numero2:
    print(f"O número {numero1} é menor que {numero2}")
elif numero1 >= numero2:
    print(f"O número {numero1} é maior ou igual que {numero2}")
elif numero1 <= numero2:
    print(f"O número {numero1} é menor ou igual que {numero2}")
elif numero1 != numero2:
    print(f"O número {numero1} é diferente de {numero2}")



          
        
          