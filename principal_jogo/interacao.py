import objetos
import inventario


def interagir(sala_atual):

    # VERIFICAR INVENTÁRIO

    if len(inventario.itens) == 0:
        print("Você não possui itens para utilizar.")
        return

    print("\n========== INVENTÁRIO ==========")

    for id_objeto in inventario.itens:
        print(f"{id_objeto} - {objetos.objetos[id_objeto]['nome']}")

    escolha = input("Qual item deseja utilizar? ").strip()

    if not escolha.isdigit():
        print("Digite um número válido.")
        return

    id_item = int(escolha)

    if id_item not in inventario.itens:
        print("Você não possui esse item.")
        return


    # ESCOLHER OBJETO DO CÔMODO

    print("\n========== OBJETOS DO CÔMODO ==========")

    alvos = []

    for id_objeto in [1, 2, 3]:

        objeto = objetos.objetos[id_objeto]

        if objeto["sala"] == sala_atual:

            print(f"{id_objeto} - {objeto['nome']}")
            alvos.append(id_objeto)

    if len(alvos) == 0:
        print("Não há quadros neste cômodo.")
        return

    escolha = input("Em qual objeto deseja utilizar o item? ").strip()

    if not escolha.isdigit():
        print("Digite um número válido.")
        return

    id_alvo = int(escolha)

    if id_alvo not in alvos:
        print("Esse objeto não está neste cômodo.")
        return


    # VERIFICAR INTERAÇÃO

    if id_item == 5 and id_alvo == 1:

        if objetos.objetos[1]["dilacerado"] == False:

            objetos.objetos[1]["dilacerado"] = True

            resultado = "Você utilizou o boneco no quadro do jovem. A pintura foi dilacerada!"

        else:
            print("Esse quadro já foi dilacerado.")
            return


    elif id_item == 6 and id_alvo == 2:

        if objetos.objetos[2]["queimado"] == False:

            objetos.objetos[2]["queimado"] = True

            resultado = "Você utilizou o isqueiro no quadro do velho. A pintura foi queimada!"

        else:
            print("Esse quadro já foi queimado.")
            return


    elif id_item == 4 and id_alvo == 3:

        if objetos.objetos[3]["exorcizado"] == False:

            objetos.objetos[3]["exorcizado"] = True

            resultado = "Você apontou o crucifixo para o quadro do diabo. A pintura foi exorcizada!"

        else:
            print("Esse quadro já foi exorcizado.")
            return


    else:

        print("Você não conseguiu utilizar esse item nesse objeto.")
        return


    # CONSUMIR ITEM

    print("\n" + resultado)

    inventario.itens.remove(id_item)

    objetos.objetos[id_item]["coletavel"] = False

    print(f"Você perdeu o item: {objetos.objetos[id_item]['nome']}!")
