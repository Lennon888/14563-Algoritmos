# Exercício 4  
# Crie um programa que peça ao usuário para digitar duas palavras. O programa deve 
# comparar o comprimento das duas palavras e dizer qual delas tem mais caracteres ou se 
# elas têm o mesmo número de caracteres.

palavra1 = input("Digite a primeira palavra: ").strip()
palavra2 = input("Digite a segunda palavra: ").strip()

if len(palavra1.lower()) > len(palavra2.lower()):
    print(f"{palavra1} tem mais caracteres que {palavra2}")
elif len(palavra1.lower()) == len(palavra2.lower()):
    print(f"{palavra1} tem os mesmos caracteres que {palavra2}")
else:
    print(f"{palavra1} tem menos caracteres que {palavra2}")