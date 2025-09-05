alunos = []

def registrar_log(msg: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")

def cadastrar_aluno():
    nome = input("Digite o nome do aluno: ")
    email = input("Digite o e-mail do aluno: ")
    curso = input("Digite a sigla do curso: ")
    matricula = input("Digite a matricula: ")

    aluno = {
        "nome": nome,
        "email": email,
        "curso": curso,
        "matricula": matricula
    }
    alunos.append(aluno)
    print("O Aluno foi cadastrado com sucesso! ")

    registrar_log(f"Aluno cadastrado: {aluno} ")

def listar_alunos():
    if not alunos:
        print("Não existe nenhum aluno cadastrado no sistema! ")
        return
    else:
        for i, aluno in enumerate(alunos, start=1):
            print(f"{i}. Nome: {aluno['nome']}, Email: {aluno['email']}, Curso: {aluno['curso']}, Matrícula: {aluno['matricula']}")
def atualizar_aluno():
    listar_alunos()
    if not alunos:
        return
    try:
        ind = int(input("\nDigite o Número do aluno que deseja atualizar: ")) -1
        if 0 <= ind < len(alunos):
            print("Deixe em branco caso não tenha nenhum aluno para atualizar")
            new_nome = input("Novo nome: ")
            new_email = input("Novo email: ")
            new_curso = input("Novo curso: ")
            new_matricula = input("Nova matricula: ")

            if new_nome:
                alunos[ind]["nome"] = new_nome
            if new_email:
                alunos[ind]["email"] = new_email
            if new_curso:
                alunos[ind]["curso"] = new_curso
            if new_matricula:
                alunos[ind]["matricula"] = new_matricula

            print("Aluno atualizado com sucesso! ")
            registrar_log(f"Aluno Atualizado: {alunos[ind]}")

        else:
            print("Numero invalido! ")

    except ValueError:
        print("Entrada invalida! ")



def remover_aluno():
    listar_alunos()
    if not alunos:
        return
    try:
        ind = int(input("\nDigite o numero do aluno que deseja remover: ")) - 1
        if 0 <= ind < len(alunos):
            removido = alunos.pop(ind)
            print(f"Aluno {removido['nome']} removido com sucesso! ")
            registrar_log(f"Aluno Removido: {alunos}")

        else:
            print("Numero invalido! ")
    except ValueError:
        print("Entrada invalida! ")

LOG_FILE = "logs.txt"

