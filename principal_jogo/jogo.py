#gerenciamento e loops do game
def ler_doc ():
    with open("requirements.txt", "r") as arq:
        conteudo = arq.read
        partes = conteudo.split("§§§")
        return partes
import time

inicio = True
def recomecar_():
    time.sleep(1)
    print("deseja recomeçar do zero?")
    
    recomecar = input("s/n? ").lower().strip()

    while recomecar not in sim and recomecar not in nao:
        recomecar = input("Digite sim (s) ou não (n): ").lower().strip()

    if recomecar in nao:
        print("JOGO ENCERRADO. OBRIGADO POR JOGAR!")
        inicio = False
        return inicio

    else:

        print("certo! vamos recomeçar.")

recomecar()

