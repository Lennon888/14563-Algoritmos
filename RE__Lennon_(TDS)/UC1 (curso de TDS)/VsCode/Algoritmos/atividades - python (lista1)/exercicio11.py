#Exercício 11
#Crie um programa que peça ao usuário para digitar uma frase contendo uma palavra 
#minúscula, converta essa palavra para maiúscula e exiba o resultado.

texto_entrada = input("Digite uma frase e que tenha ao menos uma palavra minúscula: ")
texto_maiusculo = texto_entrada.upper()
print(f"'{texto_entrada}' em maiúsculo: {texto_maiusculo}")