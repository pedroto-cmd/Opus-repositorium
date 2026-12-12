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
    print("[I] Investigar sala")
    print("[U] Utilizar um item")
    print("[M] Mudar de cômodo")
    print("[E] Ver inventário")
    print("[P] Ver progresso")
    print("[Q] Sair da exploração")

    print("=-" * 30)
    opcoes = ["i", "u", "m", "e", "p", "q"]
    resposta = input("O QUE DESEJA FAZER? ").lower().strip()

    while resposta not in opcoes:
        print("Opção inválida.")
        print("[I] Investigar sala")
        print("[U] Utilizar um item")
        print("[M] Mudar de cômodo")
        print("[E] Ver inventário")
        print("[P] Ver progresso")
        print("[Q] Sair da exploração")
        print("=-" * 30)

        resposta = input("O QUE DESEJA FAZER? ").lower().strip()
    return resposta
