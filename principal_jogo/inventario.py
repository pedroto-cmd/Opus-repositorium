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

pegar_objeto(4)
