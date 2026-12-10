def cadastrar_aluno(turma):
    matricula = input("Matrícula: ")

    for aluno in turma:
        if aluno["matricula"] == matricula:
            print("[ERRO] Já existe um aluno com essa matrícula.")
            return

    nome = input("Nome: ")
    idade = int(input("Idade: "))
    curso = input("Curso (sigla): ").upper()
    modulo = int(input("Módulo (1 a 8): "))
    materia = input("Matéria preferida: ")

    aluno = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "curso": curso,
        "modulo": modulo,
        "materia": materia
    }

    turma.append(aluno)
    print("[OK] Aluno cadastrado com sucesso!")


def consultar_aluno(turma):
    matricula = input("Digite a matrícula do aluno: ")

    for aluno in turma:
        if aluno["matricula"] == matricula:
            print("\n--- Dados do aluno ---")
            exibir_aluno(aluno)
            return

    print("[ERRO] Aluno não encontrado.")


def atualizar_aluno(turma):
    matricula = input("Digite a matrícula do aluno: ")

    for aluno in turma:
        if aluno["matricula"] == matricula:
            print("[AVISO] Digite os novos dados do aluno.")

            aluno["nome"] = input("Novo nome: ")
            aluno["idade"] = int(input("Nova idade: "))
            aluno["curso"] = input("Novo curso (sigla): ").upper()
            aluno["modulo"] = int(input("Novo módulo (1 a 8): "))
            aluno["materia"] = input("Nova matéria preferida: ")

            print("[OK] Dados atualizados com sucesso!")
            return

    print("[ERRO] Aluno não encontrado.")


def excluir_aluno(turma):
    matricula = input("Digite a matrícula do aluno: ")

    for aluno in turma:
        if aluno["matricula"] == matricula:
            turma.remove(aluno)
            print("[OK] Aluno excluído com sucesso!")
            return

    print("[ERRO] Aluno não encontrado.")


def exibir_aluno(aluno):
    print(f"Matrícula: {aluno['matricula']}")
    print(f"Nome: {aluno['nome']}")
    print(f"Idade: {aluno['idade']} anos")
    print(f"Curso: {aluno['curso']}")
    print(f"Módulo: {aluno['modulo']}")
    print(f"Matéria preferida: {aluno['materia']}")


def listar_alunos(turma):
    if not turma:
        print("[AVISO] A turma está vazia.")
        return

    print("\nOrdenar por:")
    print("1 - Nome")
    print("2 - Idade")
    print("3 - Módulo")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        alunos_ordenados = sorted(
            turma, key=lambda aluno: aluno["nome"].lower()
        )
    elif opcao == "2":
        alunos_ordenados = sorted(
            turma, key=lambda aluno: aluno["idade"]
        )
    elif opcao == "3":
        alunos_ordenados = sorted(
            turma, key=lambda aluno: aluno["modulo"]
        )
    else:
        print("[ERRO] Opção de ordenação inválida.")
        return

    print("\n--- Lista de alunos ---")
    for aluno in alunos_ordenados:
        print("-" * 30)
        exibir_aluno(aluno)

    print("-" * 30)
    print(f"[OK] Total de alunos: {len(turma)}")


def resumir_turma(turma):
    if not turma:
        print("[AVISO] Não há alunos para resumir.")
        return

    media_idade = sum(
        aluno["idade"] for aluno in turma
    ) / len(turma)

    mais_novo = min(turma, key=lambda aluno: aluno["idade"])
    mais_velho = max(turma, key=lambda aluno: aluno["idade"])

    print("\n--- Resumo da turma ---")
    print(f"Quantidade de alunos: {len(turma)}")
    print(f"Média de idade: {media_idade:.2f} anos")

    print(
        f"Aluno mais novo: {mais_novo['nome']} "
        f"({mais_novo['idade']} anos)"
    )

    print(
        f"Aluno mais velho: {mais_velho['nome']} "
        f"({mais_velho['idade']} anos)"
    )

    print("\nQuantidade de alunos por módulo:")

    for modulo in range(1, 9):
        quantidade = sum(
            1 for aluno in turma
            if aluno["modulo"] == modulo
        )
        print(f"Módulo {modulo}: {quantidade} aluno(s)")

    print("[OK] Resumo gerado com sucesso!")


def exibir_menu():
    print("\n========== MENU DA TURMA ==========")
    print("1 - Cadastrar aluno")
    print("2 - Consultar aluno")
    print("3 - Atualizar aluno")
    print("4 - Excluir aluno")
    print("5 - Listar alunos")
    print("6 - Resumir turma")
    print("0 - Sair")
    print("===================================")


def main():
    turma = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno(turma)
        elif opcao == "2":
            consultar_aluno(turma)
        elif opcao == "3":
            atualizar_aluno(turma)
        elif opcao == "4":
            excluir_aluno(turma)
        elif opcao == "5":
            listar_alunos(turma)
        elif opcao == "6":
            resumir_turma(turma)
        elif opcao == "0":
            print("[OK] Programa encerrado.")
            break
        else:
            print("[ERRO] Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()