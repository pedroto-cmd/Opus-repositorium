import interacao
import objetos
import inventario
import investigacao
from time import sleep

def unir_itens():

    objetoo = objetos.objetos
    itens = inventario.itens

    if objetoo [24] in itens:

        id1 = input("digite o ID do primeiro item: ")
        id2 = input("digite o ID do segundo item: ")

        if id1 == id2:
            return print("Não, você não pode duplicar um item ou seja lá o que for. Tolo.")

        if id1 not in itens or id2 not in itens:
            return print("Você não possui esses itens.")

        if objetoo[30] not in itens:

            if id1 in [4, 5, 6] and id2 in [4, 5, 6]:
                itens.append(objetoo[30])
                objetoo[30]["componentes"] = [id1, id2]

                itens.remove(id1)
                itens.remove(id2)

        else:
            if 4 not in objetoo[30]["componentes"]:
                idk = 4

            elif 5 not in objetoo[30]["componentes"]:
                idk = 5

            elif 6 not in objetoo[30]["componentes"]:
                idk = 6

            #desbloqueia o item absoluto
            if id1 in [30, idk] and id2 in [30, idk]:
                itens.append(objetoo[27])

                itens.remove(30)
                itens.remove(idk)


#aparecer "você desbloqueou o glitch"

def finalsecreto():

    sleep(0.5)
    print("=-" *50)
    print(" \n E eis que você junta os três itens do além, e da benção")

    sleep(1)
    print("e o Arcanjo Miguel intercede, e lhe dá a Benção do Arcanjo, com poder suficiente para enfretar todo o tártaro.")

    sleep(0.5)
    print("\n" + "-" * 50)

    sleep(2)
    print(" \n E então, você desce ao tártaro, e vai enfrentar o demônio que amaldiçoou sua família!")
    print("\n \n")

    sleep(0.5)
    print("=-" * 50)

    sleep(1)
    print("-diabo: HEHEHEH, vamos nos enfrentar em joguinhos.")
    sleep(0.7)
    print("-você: vou te exorcizar, demônio maldito!")

    print("=-" * 50)
    print("->->->->-> JOGO 1 - DADOS <-<-<-<-<-")

    








finalsecreto()