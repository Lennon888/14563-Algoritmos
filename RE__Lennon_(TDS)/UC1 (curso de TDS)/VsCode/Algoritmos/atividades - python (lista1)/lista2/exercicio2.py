#Exercício 2:
#Solicite ao usuário para digitar dois valores e use o operador condicional < para mostrar 
#qual é o menor valor.

n1 = int(input("Digite um valor numérico: "))
n2 = int(input("Digite outro valor numérico: "))

if n1<n2:
    print(f"O número {n1} é menor que {n2}.")
else:
    print(f"O número {n2} é menor que {n1}.")