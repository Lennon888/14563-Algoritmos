print("-"*36)
print("Exercicio de Laços de Repetição")
print("-"*36)

print("\nLaço For/Para\n")

nomes = []
for i in range (3):
    nome = input(f"Digite o {i+1} º nome: ")
    nomes.append(nome)

print(f"Nomes digitados pelo usuário: {nomes}")

