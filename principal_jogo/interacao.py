import objetos
import inventario
import salas
import interface

sim = ["sim", "s"]
nao = ["nao", "não", "n"]

# objetos em que dá para usar itens -> chave que diz se já foi resolvido
alvos_possiveis = {
    1: "dilacerado",    # quadro do jovem
    2: "queimado",      # quadro do velho
    3: "exorcizado",    # quadro do diabo
    7: "sofa aberto",   # sofá
    13: "aberta",       # gaveta
    22: "destruido"     # cubo maldito
}


def interagir(sala_atual, local):
    # sala_atual = número da sala (0 a 3)
    # local = lugar onde o jogador está (ex: "sofa"). Se vier "" (menu principal), vale a sala inteira.
    objetoo = objetos.objetos
    nome_sala = salas.salas[sala_atual]

    sair = False

    # VERIFICAR INVENTÁRIO

    while sair == False:
        if len(inventario.itens) == 0:
            interface.outputs.put(("escrever_txt", "Você não possui itens para utilizar."))
            return

        # OBJETOS DO CÔMODO que aceitam itens e ainda não foram resolvidos

        alvos = []

        for id_objeto in alvos_possiveis:
            objeto = objetoo[id_objeto]

            if objeto["sala"] == nome_sala and inventario.objeto_visivel(id_objeto) == True:
                if local == "" or objeto["local"] == local:
                    if objeto[alvos_possiveis[id_objeto]] == False:
                        alvos.append(id_objeto)

        if len(alvos) == 0:
            interface.outputs.put(("escrever_txt", "Não há nenhum objeto para utilizar itens aqui."))
            return

        interface.outputs.put(("escrever_txt", "\n========== INVENTÁRIO =========="))

        for id_objeto in inventario.itens:
            interface.outputs.put(("escrever_txt", f"{id_objeto} - {objetoo[id_objeto]['nome']}"))
        interface.outputs.put(("escrever_txt", "0 - Cancelar"))

        escolha = input("Qual item deseja utilizar? ").strip()

        if escolha == "0":
            return

        if not escolha.isdigit():
            interface.outputs.put(("escrever_txt", "Digite um número válido."))
            continue

        id_item = int(escolha)

        if id_item not in inventario.itens:
            interface.outputs.put(("escrever_txt", "Você não possui esse item."))
            continue


        # ESCOLHER OBJETO DO CÔMODO

        interface.outputs.put(("escrever_txt", "\n========== OBJETOS DO LOCAL =========="))

        for id_objeto in alvos:
            interface.outputs.put(("escrever_txt", f"{id_objeto} - {objetoo[id_objeto]['nome']}"))
        interface.outputs.put(("escrever_txt", "0 - Cancelar"))

        escolha = interface.InterfaceOpus.chamar_input_output(inputs, outputs, "Em qual objeto deseja utilizar o item? ").strip()

        if escolha == "0":
            return

        if not escolha.isdigit():
            interface.outputs.put(("escrever_txt", "Digite um número válido."))
            continue

        id_alvo = int(escolha)

        if id_alvo not in alvos:
            interface.outputs.put(("escrever_txt", "Esse objeto não está aqui."))
            continue


        # VERIFICAR INTERAÇÃO

        resultado = ""

        #do quadro jovem
        if id_item == 5 and id_alvo == 1:
            objetoo[1]["dilacerado"] = True

            resultado = "Você utilizou o boneco no quadro do jovem. A pintura foi dilacerada!\nVoce tranca o boneco e no quarto, voce tranca a porta, um estrondo insurdecedor é ouvido, quase como se demonios do inferno lutassem para saber quem é o pior, ao abrir o quarto, o boneco esta destruido, rasgasdo ao meio, porem a tinta do jovem esta espalahda pelo quarto, a tinta apresenta uma cor semelhante a sangue."

        #do quadro velho
        elif id_item == 6 and id_alvo == 2:
            objetoo[2]["queimado"] = True

            resultado = "Você utilizou o isqueiro no quadro do velho. A pintura foi queimada!"

        #do quadro do diabo
        elif id_item == 4 and id_alvo == 3:
            objetoo[3]["exorcizado"] = True

            resultado = "Você apontou o crucifixo para o quadro do diabo. A cruz sagrada perfura o quadro, o diabo se contorce e se desmancha em sua frente, como se ele nunca tivesse sido verdadeiramente sangue nem carne, voce destruiu o quadro do diabo."

        #do sofa
        elif id_item == 8 and id_alvo == 7:
            objetoo[7]["sofa aberto"] = True
            objetoo[12]["oculto"] = False

            resultado = "Você cortou o sofá com a tesoura, eis que ele se abriu! Tem uma chave lá dentro."

        #de abrir a gaveta com a chave
        elif id_item == 12 and id_alvo == 13:
            resultado = "Você tentou abrir a gaveta, mas a chave SE QUEBROU dentro da gaveta. Vai ter que achar outra forma de abrir."

        #abrir gaveta com acido
        elif id_item == 15 and id_alvo == 13:
            objetoo[13]["aberta"] = True
            objetoo[6]["oculto"] = False
            objetoo[21]["oculto"] = False

            resultado = "Você tacou o ácido na tranca e ela derreteu! Agora dá para ver o que tem dentro da gaveta."

        #furar os olhos do cubo maldito:
        elif id_item == 19 and id_alvo == 22:
            objetoo[22]["destruido"] = True
            objetoo[22]["oculto"] = True
            objetoo[22]["so_com_oculos"] = False
            objetoo[4]["oculto"] = False

            resultado = "Você fura os olhos do cubo, um por um. Ele se desfaz em pó e libera o crucifixo!"


        # CONSUMIR ITEM
        # (se a combinação não existe, resultado continua "" e nada acontece: o item NÃO é gasto)

        if resultado == "":
            interface.outputs.put(("escrever_txt", "\nNada acontece..."))

        else:
            interface.outputs.put(("escrever_txt", "\n" + resultado))
            interface.outputs.put(("escrever_txt", f"Você perdeu o item: {objetoo[id_item]['nome']}!"))
            inventario.remover_item(id_item)

        if len(inventario.itens) == 0:
            return

        parar = input("deseja parar de interagir? S/N? ").lower().strip()

        while parar not in sim and parar not in nao:
            parar = input("deseja parar de interagir? S/N? ").lower().strip()

        if parar in sim:
            sair = True