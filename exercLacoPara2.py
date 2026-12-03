#04 - exercLacoPara2.py
# Enunciado

#Crie um algoritmo que leia o nome e a nota de 5 alunos. Ao final, exiba:

# Nome e nota de cada aluno.
# A média da turma.
# Quantos alunos tiveram nota maior ou igual a 7.

print("Programa de média de notas dos alunos")
print("-"*30)
nomes = []
notas = []
for i in range (5):
    nome = input(f"Digite o nome do  {i+1} º aluno: ")
    nota = float(input("Digite a nota desse aluno: "))
    print("-"*30)
    nomes.append(nome)
    notas.append(nota)

mediaTurma = sum(notas) / len(notas)




