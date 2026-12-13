import objetos
from pathlib import Path
import csv

invpasta = Path(__file__).parent.parent / "dados"
invarquivo = invpasta / "inventario.csv"

sim = ["sim", "s"]
nao = ["nao", "não", "n"]

itens = []
itenscsv = []

def mostrar_inventario():
    print("\n========== INVENTÁRIO ==========")

    if len(itens) == 0:
        print("Seu inventário está vazio.")

    else:
        for id_objeto in itens:
            print(f"{id_objeto} - {objetos.objetos[id_objeto]['nome']}")

    print("=" * 33)

    print()
    
    S = input("sair do inventário: ENTER. ")
    return S

   

def pegar_objeto(id_objeto, local):

    sair = False
    while sair == False:

        objet = objetos.objets()

        if id_objeto not in objetos.objetos:
            print("Esse objeto não existe.")
            return

        if objet[id_objeto]["oculto"] == True:
            return print("esse objeto não existe pae")

        if objet[id_objeto]["oculto"] == False:
        
            objeto = objetos.objets[id_objeto]

            if objeto["local"] != local:
                print("Esse objeto não pertence a esta sala.")
                return

            if id_objeto in itens:
                print("Você já possui esse objeto.")
                return

            if objeto["coletavel"] == False:
                print("Você não pode coletar esse objeto.")
                return

            itens.append(id_objeto)
            objeto["coletavel"] = False
            print(f"Você coletou: {objeto['nome']}!")

        para = input("Parar de pegar objetos do local sim ou não, jovem? ")
        while para not in sim and para not in nao: 
            para = input("para de pegar objetos do local s/n? ")

        if para in sim:
            sair == False
        else: 
            sair == True

    with open (invarquivo, "a", newline="", encoding="utf-8") as arqinv:
        escritor = csv.writer(arqinv)
        escritor.writerow([id_objeto])


def limpar_inventario():
    itens.clear()


def ler_invcsv():

    with open (invarquivo, "r", newline="", encoding="utf-8") as arqinv:
        escritor = csv.reader(arqinv)
        for l in arqinv:
            itenscsv.append(l[0])
            print(itenscsv)

ler_invcsv()

