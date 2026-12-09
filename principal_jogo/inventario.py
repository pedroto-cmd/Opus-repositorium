import interacao
import objetos

#para o inventário

inventario = []

def pegar_objeto(id):
    if id in objetos:
        if id not in inventario:
            if id ["coletavel"] == True:
                inventario.append(id[0])
