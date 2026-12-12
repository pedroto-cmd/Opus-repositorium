import objetos
from pathlib import Path
import csv

invpasta = Path(__file__).parent.parent / "dados"
invarquivo = invpasta / "inventario.csv"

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

   

def pegar_objeto(id_objeto, sala_atual):
    if id_objeto not in objetos.objetos:
        print("Esse objeto não existe.")
        return

    objeto = objetos.objetos[id_objeto]

    if objeto["sala"] != sala_atual:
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

