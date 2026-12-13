import objetos
import inventario
import investigação

sim = ["sim", "s"]
nao = ["nao", "não", "n"]


def interagir():

    local = ["sofa", "relogio", "parede", "mesa_janta", "baixo_mesa" "gaveta", "cama", "guarda-roupa", "em baixo da cama"]

    sair = False

    # VERIFICAR INVENTÁRIO

    while sair == False:
        if len(inventario.itens) == 0:
            print("Você não possui itens para utilizar.")
            return

        print("\n========== INVENTÁRIO ==========")

        for id_objeto in inventario.itens:
            print(f"{id_objeto} - {objetos.objets[id_objeto]['nome']}")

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

        for id_objeto in [1, 2, 3, 4]:
            objeto = objetos.objets[id_objeto]

# if objeto local == local atual
            if objeto["local"] == local:
                print(f"{id_objeto} - {objeto['nome']}")
                alvos.append(id_objeto)

        if len(alvos) == 0:
            print("Não há nenhum objeto para utilizar itens aqui.")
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

        #do quadro jovem
        if id_item == 5 and id_alvo == 1:
            objetos.objets[1]["dilacerado"] = True

            resultado = "Você utilizou o boneco no quadro do jovem. A pintura foi dilacerada!"

        #do quadro velho
        elif id_item == 6 and id_alvo == 2:
            objetos.objets[2]["queimado"] = True

            resultado = "Você utilizou o isqueiro no quadro do velho. A pintura foi queimada!"

        #do quadro do diabo
        elif id_item == 4 and id_alvo == 3:
            objetos.objets[3]["exorcizado"] = True

            resultado = "Você apontou o crucifixo para o quadro do diabo. A pintura foi exorcizada."

        #do sofa
        elif id_item == 8 and id_alvo == 7:
            objetos.objets[7]["sofa aberto"] = True
            objetos.objets[12]["oculto"] = False

            resultado = "Você cortou o sofá da sala da tesoura, eis que ele  se abriu!"

        #de abrir a gaveta com a chave
        elif id_item == 12 and id_alvo == 13:
            resultado = "Você tentou abrir a gaveta, mas a chave SE QUEBROU dentro da gaveta. Vai ter que achar outra forma de abrir."

        #abrir gaveta com acido
        elif id_item == 15 and id_alvo == 13:
            objetos.objets[6]["oculto"] = False
            objetos.objets[21]["oculto"] = False

            resultado = "você tacou o ácido na tranca e ela derreteu! Agora pode ver a gaveta."

        #furar os olhos do cubo maldito:
        elif id_item == 19 and id_alvo == 22:
            objetos.objets[22]["destruido"] = True
            objetos.objets[4]["oculto"] = False

        
        

    sair = input("deseja parar de interagir? S/N? ").lower().strip()

    while sair not in sim and sair not in nao:
        sair = input("deseja parar de interagir? S/N? ").lower().strip()

    if sair in sim:
        sair = True

    else:
        sair = False

            



        # CONSUMIR ITEM

        print("\n" + resultado)
        inventario.itens.remove(id_item)

        objetos.objets[id_item]["coletavel"] = False
        print(f"Você perdeu o item: {objetos.objets[id_item]['nome']}!")
