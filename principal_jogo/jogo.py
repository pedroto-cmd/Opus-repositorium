#gerenciamento e loops do game
inicio = True
import progresso
sim = ["sim", "s"]
nao = ["nao", "não", "n"]

def perguntar_ver_finais(finais):
    ver_final = input("deseja ver seus finais desbloqueados? s/n? ").lower().strip()
    if ver_final in sim:
        progresso.ver_finais(finais)


def recomecar():
    recomecar = input("deseja recomeçar do zero? s/n? ").lower().strip()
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
        return False
    else:
        return True


