# Exercício 7  
# Crie um programa que compare duas palavras em relação à sua ordem lexicográfica e 
# informe se a primeira palavra é maior ou menor que a segunda. 

palavra1 = input("Digite a 1ª palavra: ").strip()
palavra2 = input("Digite a 2ª palavra: ").strip()

if len(palavra1.lower()) > len(palavra2.lower()):
    print(f"A palavra {palavra1} é maior que a segunda")
else:
    print(f"A palavra {palavra1} é menor que a segunda")