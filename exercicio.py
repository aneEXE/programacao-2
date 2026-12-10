def criar(lista):
    nome = input("Digite o nome do aluno: ")
    lista.append(nome)
    print("Aluno cadastrado com sucesso!")


def listar(lista, titulo="Alunos"):
    print("\n---", titulo, "---")
    for i in range(len(lista)):
        print(i, "-", lista[i])


def buscar(lista):
    nome = input("Digite o nome que deseja buscar: ")

    if nome in lista:
        return lista.index(nome)
    else:
        return -1


def atualizar(lista):
    i = int(input("Digite o índice do aluno: "))

    if 0 <= i < len(lista):
        novo = input("Digite o novo nome: ")
        lista[i] = novo
        print("Aluno atualizado com sucesso!")
    else:
        print("Índice inválido!")


def excluir(lista):
    i = int(input("Digite o índice do aluno que deseja excluir: "))

    if 0 <= i < len(lista):
        lista.pop(i)
        print("Aluno excluído com sucesso!")
    else:
        print("Índice inválido!")


def menu(lista):
    while True:
        print("\n===== MENU ALUNOS =====")
        print("1 - Criar")
        print("2 - Listar")
        print("3 - Buscar")
        print("4 - Atualizar")
        print("5 - Excluir")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            criar(lista)

        elif opcao == "2":
            listar(lista)

        elif opcao == "3":
            i = buscar(lista)

            if i != -1:
                print("Aluno encontrado no índice:", i)
            else:
                print("Aluno não encontrado!")

        elif opcao == "4":
            atualizar(lista)

        elif opcao == "5":
            excluir(lista)

        elif opcao == "0":
            print("Programa encerrado!")
            break

        else:
            print("Opção inválida!")


alunos = ["Ana", "Bruno", "Carlos"]
