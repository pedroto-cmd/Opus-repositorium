#gerenciamento e loops do game
import time
sim = ["sim", "s"]
nao = ["nao", "não", "n"]


def recomecar():
    time.sleep(1)
    print("deseja recomeçar do zero?")

    resposta = input("s/n? ").lower().strip()

    while resposta not in sim and resposta not in nao:
        resposta = input("Digite sim (s) ou não (n): ").lower().strip()

    if resposta in nao:
        print("JOGO ENCERRADO. OBRIGADO POR JOGAR!")
        return False
    return True


def mostrar_menu():
    print("\n========== MENU ==========")
    print("[1] Investigar sala")
    print("[2] Utilizar um item")
    print("[3] Mudar de cômodo")
    print("[4] Ver inventário")
    print("[5] Ver progresso")
    print("[6] Sair da exploração")
    print("[7] Interagir com o quadro...")
    print("=-" * 30)


def menu():
    mostrar_menu()
    opcoes = ["1", "2", "3", "4", "5", "6", "7"]
    resposta = input("O QUE DESEJA FAZER? ").lower().strip()

    while resposta not in opcoes:
        print("Opção inválida.")
        mostrar_menu()
        resposta = input("O QUE DESEJA FAZER? ").lower().strip()
    return resposta