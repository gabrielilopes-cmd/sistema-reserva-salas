# Menu principal (CLI)
import espacos
import relatorios
import reservas
import utilizadores


def mostrar(linhas):
    if len(linhas) == 0:
        print("  (sem dados)")
    for linha in linhas:
        print(" ", linha)


def menu_utilizadores():
    print("1-Listar 2-Criar 3-Atualizar 4-Remover")
    op = input("Opção: ")
    if op == "1":
        mostrar([f"#{u['id']} {u['nome']} ({u['email']})" for u in utilizadores.listar()])
    elif op == "2":
        utilizadores.criar(input("Nome: "), input("Email: "))
    elif op == "3":
        utilizadores.atualizar(int(input("Id: ")), input("Nome: "), input("Email: "))
    elif op == "4":
        utilizadores.remover(int(input("Id: ")))
    else:
        print("Opção inválida.")


def menu_espacos():
    print("1-Listar 2-Criar 3-Atualizar 4-Remover")
    op = input("Opção: ")
    if op == "1":
        mostrar([f"#{e['id']} {e['nome']} (capacidade {e['capacidade']})" for e in espacos.listar()])
    elif op == "2":
        espacos.criar(input("Nome: "), int(input("Capacidade: ")))
    elif op == "3":
        espacos.atualizar(int(input("Id: ")), input("Nome: "), int(input("Capacidade: ")))
    elif op == "4":
        espacos.remover(int(input("Id: ")))
    else:
        print("Opção inválida.")


def menu_reservas():
    print("1-Listar 2-Criar 3-Alterar horário 4-Cancelar")
    op = input("Opção: ")
    if op == "1":
        mostrar(relatorios.lista_de_reservas())
    elif op == "2":
        reservas.criar(int(input("Id utilizador: ")), int(input("Id espaço: ")),
                       input("Data (AAAA-MM-DD): "), input("Início (HH:MM): "), input("Fim (HH:MM): "))
    elif op == "3":
        reservas.atualizar(int(input("Id reserva: ")),
                           input("Data (AAAA-MM-DD): "), input("Início (HH:MM): "), input("Fim (HH:MM): "))
    elif op == "4":
        reservas.cancelar(int(input("Id reserva: ")))
    else:
        print("Opção inválida.")


def menu_relatorios():
    print("1-Todas as reservas 2-Por espaço 3-Por utilizador")
    op = input("Opção: ")
    if op == "1":
        mostrar(relatorios.lista_de_reservas())
    elif op == "2":
        mostrar(relatorios.reservas_por_espaco())
    elif op == "3":
        mostrar(relatorios.reservas_por_utilizador())
    else:
        print("Opção inválida.")


def main():
    while True:
        print("\n=== RESERVA DE SALAS ===")
        print("1-Utilizadores 2-Espaços 3-Reservas 4-Relatórios 0-Sair")
        op = input("Opção: ")
        try:
            if op == "1":
                menu_utilizadores()
            elif op == "2":
                menu_espacos()
            elif op == "3":
                menu_reservas()
            elif op == "4":
                menu_relatorios()
            elif op == "0":
                break
            else:
                print("Opção inválida.")
        except ValueError as erro:
            print("Erro:", erro)


main()
