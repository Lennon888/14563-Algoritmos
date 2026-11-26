#Exercício 10
#Crie um programa que peça ao usuário para digitar uma frase contendo uma palavra 
#maiúscula, converta essa palavra para minúsculas e exiba o resultado. 

texto_entrada = input("Digite uma frase e que tenha ao menos uma palavra maiúscula: ")
texto_minusculo = texto_entrada.lower()
print(f"'{texto_entrada}' em minúsculo: {texto_minusculo}")