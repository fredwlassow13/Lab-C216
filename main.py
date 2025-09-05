from sistema_faculdade import cadastrar_aluno, listar_alunos, atualizar_aluno, remover_aluno
def menu():
    print("\n===  Sistema Faculdade  ===")
    print("1. Cadastrar Aluno ")
    print("2. Listar Alunos ")
    print("3. Atualizar Aluno ")
    print("4. Remover Aluno ")
    print("5. Sair ")

def main():
    while True:
        menu()
        opcao = input("Escolha a sua opção: ")

        if opcao == '1':
            cadastrar_aluno()
        elif opcao == '2':
            listar_alunos()
        elif opcao == '3':
            atualizar_aluno()
        elif opcao == '4':
            remover_aluno()
        elif opcao == '5':
            print(" Saindo do Sistema Faculdade ... ")
            break
        else:
            print(" Opção invalida, tente novamente!")

if __name__ == "__main__":
    main()

