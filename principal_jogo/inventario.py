import csv
from objetos import objetosl
from pathlib import Path

arquivodeinventario = Path(__file__).resolve().parent.parent / "dados"
arquivo_inv = arquivodeinventario / "inventario.csv"

def salvar_item(id):
    with arquivo_inv.open(mode="a", newline="", encoding="utf-8") as salvarinv:
        escritor = csv.writer(salvarinv)
        escritor.writerow([objetosl[id]["nome"]])

inventario = []

def pegar_objeto(id):
    if id in objetosl:
        if objetosl[id]["nome"] not in inventario:
            if objetosl[id]["coletavel"] == True:
                if objetosl[id]["disponivel"] == True:
                    inventario.append(objetosl[id]["nome"])
                    salvar_item(id)

#pegar_objeto(4)
#pegar_objeto(6)

def exibir_inv():
    with arquivo_inv.open(mode="r", newline="", encoding="utf-8") as exibirinve:
        escritor = csv.reader(exibirinve)
        print("")
        print("Inventário:")
        print("")
        for linha in escritor:
            print(linha[0])
        print("")


def interagir_quadro():
    print("")
    exibir_inv()
    iten_utilizado = input("item utilizado: ")