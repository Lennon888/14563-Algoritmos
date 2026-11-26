#Exercício 0:
#Crie um programa que remova todas as ocorrências de um caractere específico da string 
#digitada pelo usuário. Solicite ao usuário para digitar o caractere a ser removido.

texto_entrada = input("Digite uma frase ou uma palavra: ")
letra_para_substituir = input("Digite a letra que gostaria de substituir: ")
novo_texto = texto_entrada.replace(letra_para_substituir, " ")
print(f"'a frase/palavra digitada pelo usuário: {texto_entrada}' \napós substituir '{letra_para_substituir}' por '':\nfrase/palavra atualizada: {novo_texto}")