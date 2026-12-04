#Sistema de notas escolares com menu, cadastro e edição, deleção e listar.

print("-" * 37)
print("|  .: Sistema de Notas Escolares :. |")
print("-" * 37)

alunos = []
alunos.append("THOR")
alunos.append("HULK")
alunos.append("WOLVERINE")

notasAlunos = []
notasAlunos.append([7,8,9]) #Notas do Thor
notasAlunos.append([6,8,7]) #Notas do Hulk 
notasAlunos.append([5,9,9]) #Notas do Wolverine

# Funções
def cadastrar():
    aluno = input("Digite o nome do aluno: ")
    if aluno.isalpha():
        alunos.append(aluno.upper()) #append add no vetor alunos e upper() força que todas as letras fiquem maiúsculas
        notas = []
        for i in range (3):
            nota = float(input(f"Digite a {i+1}ª nota"))
            notas.append(nota) #add nota
        notasAlunos.append(notas) #add notas do aluno a lista de notas geral de todos os alunos

    else:
        print("Era esperado um nome!")

def listar():
    if len(alunos) == 0: #Se a lista estiver vazia, mostrar a mensagem
        print("Nenhum aluno cadastrado!")
        return
    else:
        for i in range(len(alunos)):
            print(f"{i+1}º - {alunos[i]}")
            
            for j in range(3):
                print(f"{j+1}ª nota: {notasAlunos[i][j]}") 
            media = sum(notasAlunos[i]) / 3
            print(f"Sua média foi: {media:.2f}")
            if media >= 7:
                print("Situação: Aprovado")
            else:
                print("Situação: Reprovado")

        
                

def ordenar():
    if len(alunos) == 0: #Se a lista estiver vazia, mostrar a mensagem
        print("Nenhum aluno cadastrado!")
        return
    else:
        alunosOrder = alunos.copy()
        alunosOrder.sort() #ordena valores do vetor
        for i in range(len(alunosOrder)):
            print(f"\n{i+1}º - {alunosOrder[i]}")

def deletar():
    if len(alunos) == 0: #Se a lista estiver vazia, mostrar a mensagem
        print("Nenhum aluno cadastrado!")
        return
    else:
        listar() #chama/invoca o método listar()
        indice = int(input("Digite o núm. do aluno: "))
        print(f"Sua escolha foi {alunos[indice-1]}")
        confirma = int(input("Deseja realmente deletar o aluno? \n1-sim\n2-não\nDigite a opção: "))
        if confirma == 1:
            alunos.remove(alunos[indice-1])
        else:
            print("Exclusão cancelada!")

             
def editar():
    if len(alunos) == 0: #Se a lista estiver vazia, mostrar a mensagem
        print("Nenhum aluno cadastrado!")
        return
    else:
        while (True):
            listar() #chama/invoca o método listar()
            try:
                indice = int(input("Digite o núm. do aluno: "))
            except ValueError:
                print("\nErro: Opção inválida! Tente novamente")
                return

            if indice < 1 or indice > len(alunos):
                print("\nOpção inválida! Tente novamente")
                return
            
            print(f"\nSua escolha foi {alunos[indice-1]}")
            confirma = int(input("Deseja realmente editar o aluno? \n1-sim\n2-não\nDigite a opção: "))
            
            if confirma == 1:
                aluno = input("Digite o nome do aluno: ")
                alunos[indice-1] = aluno.upper()
                break
            else:
                print("Exclusão cancelada!")
                break
                   
while (True): #Faz primeiro e testa depois
    print("\nMenu")
    print("1 - Cadastrar")
    print("2 - Editar")
    print("3 - Deletar")
    print("4 - Exibir")
    print("9 - Sair")
    try:# tratamento de erro/exceção
        op_menu = int(input("Digite a opção desejada: "))
    except ValueError:
        print("\nErro: opção inválida! Tente novamente!")
        continue
    #Verifica opções do menu
    if op_menu > 4 and op_menu < 9 or op_menu > 9 or op_menu < 1:
        print("\nErro: opção de menu inválida! Tente novamente!")
        continue

    match op_menu: #em piseudocodigo seria o escolha
        case 1:
            print("\nIniciar Cadastro")
            cadastrar()
        case 2:
            print("\nIniciar Edição")
            editar()
        case 3:
            print("\nDeletar Cadastro")
            deletar()
        case 4:
            print("\nListar Cadastro")
            opLista = int(input("1 para listar\n2 para listar ordenar crescente\nDigite aqui: "))
            if opLista == 1:
                listar()
            elif opLista == 2:
                ordenar()
            else:
                print("Opção inválida!")       

            


    if op_menu != 9: #teste de repetição do while
        continue
    else:
        print("\nApp encerrada pelo usuário!\n")
        break
