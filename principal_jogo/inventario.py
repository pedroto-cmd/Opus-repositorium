import csv
from objetos import objetosl

#csv inventário

def salvar_item(id):
    with open("inventario.csv", mode="a", newline="", encoding="utf-8") as salvarinv:
        escritor = csv.writer(salvarinv)
        escritor.writerow([objetosl[id]["nome"]])

#para o inventário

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
    with open("inventario.csv", mode="r", newline="", encoding="utf-8") as exibirinve:
        escritor = csv.reader(exibirinve)
        print("")
        print("Inventário:")
        print("")
        for linha in escritor:
            print(linha[0])
        print("")

exibir_inv()
