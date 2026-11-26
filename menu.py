# Criar menu de sistema que só encerra a aplicação quando o usuário escolher 

print("-" *26)
print("| .: Menu de Sistema :. |")
print("-" *26)

while (True): #Faz primeiro e testa depois
    print("1 - Cadastrar") 
    print("2 - Editar") 
    print("3 - Deletar") 
    print("4 - Exibir") 
    print("9 - Sair") 
    
    try: # tratamento de erro/exceção
        op_menu = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Erro: opção inválida! Tente novamente!")
        continue 
    
    match op_menu: #em piseudocodigo seria o escolha
        case 1:
            print("Iniciar Cadastro")
        case 2:
            print("Iniciar Edição")
        case 3:
            print("Deletar Cadastro")
        case 4:
            print("Listar Cadastro")

    if op_menu == 9:
        print("\nApp encerrada pelo usuário!\n")
        break

        
    
        