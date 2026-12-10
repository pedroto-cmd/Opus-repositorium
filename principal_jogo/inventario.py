import csv
from objetos import objetosl

#csv inventário

def salvar_item(id):
    with open("inventario.csv", mode="w", newline="") as salvarinv:
        escritor = csv.writer
        csv.writer(id)

#para o inventário

inventario = []

def pegar_objeto(id):
    if id in objetosl:
        if id not in inventario:
            if id [5] == True:
                if id[6] == True:
                    if id[]
                        inventario.append(id[0])
                        salvar_item(id)