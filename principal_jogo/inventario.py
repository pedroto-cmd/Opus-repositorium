import csv
import objetos

#csv inventário

def salvar_item(id):
    with open("inventario.csv", mode="w", newline="") as salvarinv:
        escritor = csv.writer
        csv.writer(id)

#para o inventário

inventario = []

def pegar_objeto(id):
    if id in objetos:
        if id not in inventario:
            if id ["coletavel"] == True:
                inventario.append(id[0])
                salvar_item(id)