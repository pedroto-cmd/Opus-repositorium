#gerenciamento e loops do game
inicio = True
import progresso
sim = ["sim", "s"]
nao = ["nao", "não", "n"]
import time

inicio = True
def recomecar():
    time.sleep(1)
    print("deseja recomeçar do zero?")
    
    recomecar = input("s/n? ").lower().strip()

    while recomecar not in sim and recomecar not in nao:
        recomecar = input("Digite sim (s) ou não (n): ").lower().strip()

    if recomecar in nao:
        print("JOGO ENCERRADO. OBRIGADO POR JOGAR!")
        return False
    elif recomecar in sim:
        return True


def menu():
    print("\n========== MENU ==========")
    print("[1] Investigar sala")
    print("[2] Utilizar um item")
    print("[3] Mudar de cômodo")
    print("[4] Ver inventário")
    print("[5] Ver progresso")
    print("[6] Sair da exploração")
    print("[7] Interagir com o quadro...")
    print("=-" * 30)
    opcoes = ["1", "2", "3", "4", "5", "6", "7"]
    resposta = input("O QUE DESEJA FAZER? ").lower().strip()

    while resposta not in opcoes:
        print("Opção inválida.")
        print("[1] Investigar sala")
        print("[2] Utilizar um item")
        print("[3] Mudar de cômodo")
        print("[4] Ver inventário")
        print("[5] Ver progresso")
        print("[6] Sair da exploração")
        print("[7] Interagir com o quadro")
        print("=-" * 30)

        resposta = input("O QUE DESEJA FAZER? ").lower().strip()
    return resposta
