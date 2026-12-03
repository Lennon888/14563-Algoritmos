print("-"*36)
print("Exercicios de Laços de Repetição")
print("-"*36)

print("- Laço While/Enquanto -")
print("\nPrograma de par ou impar\n")

n = int(input("Digite um número inteiro: "))

while n%2:
    print("\nEsse número é ainda impar! Digite par para encerrar o programa\n")
    n = int(input("Digite um número inteiro: "))

print("\nPrograma encerrado!\n")