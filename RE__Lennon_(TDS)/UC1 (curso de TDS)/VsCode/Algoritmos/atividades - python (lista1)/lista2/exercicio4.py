#Exercício 4:
#Solicite ao usuário para digitar dois valores e use o operador condicional <= para verificar 
#se o primeiro número é menor ou igual ao segundo. Caso afirmativo, imprima uma 
#mensagem indicando isso

n1 = int(input("Digite o primeiro valor: "))
n2 = int(input("Digite o segundo valor: "))

if n1<=n2:
    print(f"O {n1} é menor ou igual ao {n2}")
else:
    print(f"O {n1} não é menor ou igual ao {n2}")