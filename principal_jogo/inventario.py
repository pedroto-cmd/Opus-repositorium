#para o inventário
inventario= []

def add_item_inventario(inventario, id_item):
    if id_item not in inventario:
        inventario.append(id_item)
        print(f"Item {id_item} adicionado ao inventário.")




#vai criar a função que pega o id do item 1 e do item 2. verifica se está em regras_interacoes, se sim, interage e destroi o item. else: nada acontece.
def interacoes(id_item, item_alvo, objetos):
    if id_item not in inventario:
        print(f"Você não possui este item no inventário.")
        return False
        
    if (id_item, item_alvo) in regras_interacao:
        resultado = regras_interacao[(id_item, item_alvo)]["resultado"]
        print(resultado)
        inventario.remove(id_item)
        return True  
    else: 
        return False 
    

