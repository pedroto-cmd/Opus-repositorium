#para o inventário
def add_item_inventario(inventario, item):
    if item not in inventario:
        inventario.append(item)
        print(f"{item} adicionado ao inventário.")
    else:
        print(f"{item} já está no inventário.")