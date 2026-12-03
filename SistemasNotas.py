#Sistema de notas escolares com menu, cadastro e edição, deleção e listar.

print("-" * 37)
print("|  .: Sistema de Notas Escolares :. |")
print("-" * 37)

alunos = []
alunos.append("THOR")
alunos.append("HULK")
alunos.append("WOLVERINE")

# Funções
def cadastrar():
    aluno = input("Digite o nome do aluno: ") 
    alunos.append(aluno.upper()) #append add no vetor alunos e upper() força que todas as letras fiquem maiúsculas

def listar():
    if len(alunos) == 0: #Se a lista estiver vazia, mostrar a mensagem
        print("Nenhum aluno cadastrado!")
        return
    else:
        for i in range(len(alunos)):
            print(f"{i+1}º - {alunos[i]}")

def ordenar():
    if len(alunos) == 0: #Se a lista estiver vazia, mostrar a mensagem
        print("Nenhum aluno cadastrado!")
        return
    else:
        alunosOrder = alunos.copy()
        alunosOrder.sort() #ordena valores do vetor
        for i in range(len(alunosOrder)):
            print(f"{i+1}º - {alunosOrder[i]}")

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
        listar() #chama/invoca o método listar()
        indice = int(input("Digite o núm. do aluno: "))
        print(f"Sua escolha foi {alunos[indice-1]}")
        confirma = int(input("Deseja realmente atualizar o aluno? \n1-sim\n2-não\nDigite a opção: "))
        if confirma == 1:
            aluno = input("Digite o nome do aluno: ")
            alunos[indice-1] = aluno.upper()
        else:
            print("Atualização cancelada!")
        
while (True): #Faz primeiro e testa depois
    print("Menu")
    print("1 - Cadastrar")
    print("2 - Editar")
    print("3 - Deletar")
    print("4 - Exibir")
    print("9 - Sair")
    try:# tratamento de erro/exceção
        op_menu = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Erro: opção inválida! Tente novamente!")
        continue
    #Verifica opções do menu
    if op_menu > 4 and op_menu < 9 or op_menu > 9 or op_menu < 1:
        print("Erro: opção de menu inválida! Tente novamente!")
        continue

    match op_menu: #em piseudocodigo seria o escolha
        case 1:
            print("Iniciar Cadastro")
            cadastrar()
        case 2:
            print("Iniciar Edição")
            editar()
        case 3:
            print("Deletar Cadastro")
            deletar()
        case 4:
            print("Listar Cadastro")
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


        

    #     def editar():
    # if len(alunos) == 0:
    #     print("Nenhum aluno cadastrado!")
    #     return

    # listar()

    # try:
    #     posicao = int(input("Digite o número do aluno que deseja editar: ")) - 1

    #     if posicao < 0 or posicao >= len(alunos):
    #         print("Aluno não encontrado!")
    #         return

    #     novo_nome = input("Digite o novo nome: ")
    #     alunos[posicao] = novo_nome.upper()

    #     print("Aluno editado com sucesso!")

    # except ValueError:
    #     print("Digite apenas números!")