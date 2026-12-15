import objetos
import salas
import inventario
import interacao
import progresso
import time

sim = ["s", "sim", "si"]
nao = ["n", "nao", "não"]

def ler_documento(sala_atual, id_documento):
    # mostra o nome e o texto de um documento e conta em "Documentos lidos"
    objetoo = objetos.objetos

    time.sleep(0.5)
    print()
    print(objetoo[id_documento]["nome"])
    print()
    time.sleep(1)

    if objetoo[id_documento]["descricao"] == "":
        print("(a escrita está ilegível...)")
    else:
        print(objetoo[id_documento]["descricao"])

    progresso.documentos_progresso(progresso.matriz_progresso, sala_atual, id_documento)
    print()


def investigar(sala_atual):
    # Devolve o número da sala onde o jogador ficou: a mesma (voltar ao menu)
    objetoo = objetos.objetos

    # Todos os locais do jogo, por cômodo (o nome tem que ser igual ao campo "local" do objetos.py).
    # Obs.: o nome é "locais" porque abaixo a variável "local" guarda UM texto de cada vez.
    locais = [
        "sofa", "relogio", "parede", "mesa_estudio", "parede_estudio", "gaveta", "quadrodiabo" "mesa_janta", "baixo_mesa", "quadrovelho", "cama", "baixo_cama", "quadrojovem",
    ]

    r = False

    if sala_atual == 0:

        while True:
            # menu da sala
            print("1 - investigar sofá")
            print("2 - investigar relógio")
            print("3 - investigar estante")
            print("4 - ver inventário")
            print("5 - mudar de cômodo")
            print("6 - voltar ao menu")

            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4", "5", "6"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "6":
                return

            if i == "5":
                nova_sala = salas.comodos(sala_atual)
                if nova_sala != sala_atual:
                    return nova_sala

            if i == "4":
                inventario.mostrar_inventario()

            if i == "1":
                r = True
                local = "sofa"

                while r == True:
                    print(objetoo[7]["nome"])
                    time.sleep(0.5)

                    # descricao diferenca
                    if objetoo[7]["sofa aberto"] == True:
                        print("O sofá está cortado, com o enchimento para fora.")
                    else:
                        print(objetoo[7]["descricao"])
                    time.sleep(0.5)

                    #"menu" do sofa
                    if objetoo[12]["oculto"] == False and objetoo[12]["coletavel"] == True:
                        print("eitchaaa tem uma chaveee")

                    else:
                        print("não tem nada para pegar 😢")

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - parece que tem um jornal aqui! Deseja ler?")
                    print("4 - pegar item")
                    print("5 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4", "5"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "5":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        ler_documento(sala_atual, 9)

                    elif ka == "4":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "2":
                r = True
                local = "relogio"

                while r == True:
                    print(objetoo[10]["nome"])
                    time.sleep(0.5)
                    print(objetoo[10]["descricao"])
                    time.sleep(0.5)

                    #menu do relogio

                    if objetoo[5]["oculto"] == False:
                        print("A porta do relógio está aberta.")

                        if objetoo[5]["coletavel"] == True:
                            print("Tem um boneco de pano dentro do relógio!")

                    print("1 - voltar")
                    print("2 - usar item")
                    if objetoo[5]["oculto"] == False:
                        print("3 - acertar a hora do relógio (o relógio já está aberto)")
                    else:
                        print("3 - acertar a hora do relógio")
                    print("4 - pegar item")
                    print("5 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4", "5"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "5":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        if objetoo[5]["oculto"] == False:
                            print("Você já abriu o relógio.")

                        else:
                            hora = input("Que horas você coloca no relógio? (ex: 12:00) ")
                            hora = hora.replace(":", "").replace("h", "").replace(" ", "")


                            if hora == "2359" or hora == "1159":
                                objetoo[5]["oculto"] = False

                                time.sleep(0.5)
                                print("Voce coloca a hora exata, a hora do nascimento do seu pai.")
                                print("A porta do relogio se abre, mostrando um boneco de pano de um marinheiro, e uma carta;")

                                print('')
                                r = input("ler carta? s/n").strip

                                while r not in sim and r not in nao:
                                    r = input("digitre sim (s) ou não (n) para ler a carta.")

                                if r in sim:
                                    print(objetoo[29]["nome"])
                                    print(objetoo[29]["descricao"])

                            else:
                                print("Os ponteiros giram, mas nada acontece... não deve ser essa a hora certa. talvez uma bula tenha uma dica sobre o horário.")

                    elif ka == "4":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "3":
                r = True
                local = "parede"

                while r == True:
                    print("Nossa, que parede estranha... mas o que você esperava? afinal, é so uma parede...")
                    time.sleep(0.5)
                    print("Ao mesmo tempo, parece que há algo vivo dentro da parede... chega a me dar calafrios.")
                    time.sleep(0.5)

                    #menu da parede

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("4 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "4":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)


#===========================divisao===========================#


    if sala_atual == 1:

        while True:
            # menu da sala
            print("1 - investigar a mesa do estúdio (atêlie)")
            print("2 - investigar a parede do estudio")
            print("3 - investigar a gaveta")
            print("4 - investigar... o quadro do diabo.")
            print("5 - ver inventário")
            print("7 - mudar de cômodo")
            print("6 - voltar ao menu")
            
            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4", "5", "6", "7"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "7":
                return 

            if i == "6":
                nova_sala = salas.comodos(sala_atual)
                if nova_sala != sala_atual:
                    return nova_sala

            if i == "5":
                inventario.mostrar_inventario()
                

            if i == "1":
                r = True
                local = "mesa_estudio"

                while r == True:
                    print("Ao olhar, você se surpreende com os desenhos. Parecem bonitos, mas ao mesmo tempo, até mesmo malignos.")
                    time.sleep(0.5)

                    
                    if 21 in inventario.itens and objetoo[22]["destruido"] == False:
                        print("Agora você pode ver, O crucifixo está em cima da mesa! Porém... Está selado por um cubo amaldiçoado. Este cubo tem olhos, como olhos humanos que foram arrancados e colocados no cubo, mas eles se mexem... Observam tudo. SÓ É POSSÍVEL PEGAR O CRUCIFIXO SE FECHAR TODOS OS OLHOS DO CUBO.  ")

                    if objetoo[22]["destruido"] == True and objetoo[4]["coletavel"] == True:
                        print("O cubo se foi. O crucifixo está em cima da mesa!")

                    if objetoo[22]["destruido"] == True and objetoo[4]["coletavel"] == False:
                        print("O cubo se desfez e o crucifixo já não está mais aqui.")

                    time.sleep(0.5)

                    #"menu" da mesa do estudio

                    print("1 - sair")

                    if 21 in inventario.itens and objetoo[22]["destruido"] == False:
                        print("2 - usar item contra o Cubo Maldito")

                    else:
                        print("2 - usar item")

                    print("3 - Ler a carta da mesa?")
                    print("4 - pegar item")
                    print("5 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4", "5"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "5":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        ler_documento(sala_atual, 20)

                    elif ka == "4":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "2":
                r = True
                local = "parede_estudio"

                while r == True:
                    print("Uma parede com uma pequena fresta em cima.")
                    time.sleep(0.5)

                    #menu da parede

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("4 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "4":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "3":
                r = True
                local = "gaveta"

                while r == True:
                    if objetoo[13]["aberta"] == True:
                        print("A gaveta está aberta, a tranca derretida.")

                        if objetoo[6]["oculto"] == False and objetoo[6]["coletavel"] == True:
                            print("Dentro da gaveta tem um isqueiro.")
                        if objetoo[21]["oculto"] == False and objetoo[21]["coletavel"] == True:
                            print("Dentro da gaveta tem um par de óculos estranhos.")

                    elif objetoo[13]["chave quebrada"] == True:
                        print(objetoo[13]["nome"])
                        print("A chave quebrou dentro da fechadura. Precisa de outro jeito de abrir.")

                    else:
                        print(objetoo[13]["nome"])

                    time.sleep(0.5)

                    #menu da gaveta

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("4 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "4":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "4":
                r = True
                local = "quadrodiabo"

                while r == True:
                    if objetoo[3]["exorcizado"] == True:
                        print("Restos do quadro do diabo")
                        time.sleep(0.5)
                        print("Só restam manchas de tinta escura no lugar onde a criatura se desmanchou.")
                    else:
                        print(objetoo[3]["nome"])
                        time.sleep(0.5)
                        print(objetoo[3]["descricao"])
                    time.sleep(0.5)

                    #menu do quadro

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "3":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)


#===========================divisao===========================#


    if sala_atual == 2:

        while True:
            # menu da sala
            print("1 - investigar a mesa de jantar")
            print("2 - investigar em baixo da mesa de jantar")
            print("3 - investigar o quadro")
            print("4 - ver inventário")
            print("5 - mudar de cômodo")
            print("6 - voltar ao menu")
            
            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4", "5", "6"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "6":
                return 

            if i == "5":
                nova_sala = salas.comodos(sala_atual)
                if nova_sala != sala_atual:
                    return nova_sala

            if i == "4":
                inventario.mostrar_inventario()
                

            if i == "1":
                r = True
                local = "mesa_janta"

                while r == True:
                    print(objetoo[16]["nome"])
                    time.sleep(0.5)
                    print(objetoo[16]["descricao"])
                    time.sleep(0.5)


                    if objetoo[8]["coletavel"] == True:
                        print("Em cima da mesa tem uma tesoura funcional.")
                        time.sleep(0.5)

                    #"menu" da mesa

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - Deseja ler a carta?")
                    print("4 - pegar item")
                    print("5 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4", "5"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "5":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        ler_documento(sala_atual, 17)

                    elif ka == "4":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "2":
                r = True
                local = "baixo_mesa"

                while r == True:
                    if objetoo[19]["coletavel"] == True:
                        print("você está em baixo da mesa. Mas que estranho, você sente que aqui deveria ter mais alguma coisa...")
                    else:
                        print("você está em baixo da mesa. Não há mais nada aqui.")
                    time.sleep(0.5)

                    if inventario.objeto_visivel(19) == True and objetoo[19]["coletavel"] == True:
                        print("Agora você enxerga! Tem uma agulha jogada aqui.")

                    #menu do baixo_mesa

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("4 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "4":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "3":
                r = True
                local = "quadrovelho"

                while r == True:
                    if objetoo[2]["queimado"] == True:
                        print("Restos do quadro do velho")
                        time.sleep(0.5)
                        print("A pintura virou cinzas. Só sobrou a moldura carbonizada.")
                    else:
                        print(objetoo[2]["nome"])
                        time.sleep(0.5)
                        print(objetoo[2]["descricao"])
                    time.sleep(0.5)

                    #menu do quadro

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "3":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)


#===========================divisao===========================#


    if sala_atual == 3:

        while True:
            # menu da sala
            print("1 - investigar cama")
            print("2 - investigar em baixo da cama")
            print("3 - investigar quadro")
            print("4 - ver inventário")
            print("5 - voltar ao menu")
            print("6 - mudar de cômodo")
            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4", "5", "6"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "5":
                return 

            if i == "6":
                nova_sala = salas.comodos(sala_atual)
                if nova_sala != sala_atual:
                    return nova_sala

            if i == "4":
                inventario.mostrar_inventario()
                

            if i == "1":
                r = True
                local = "cama"

                while r == True:
                    print("Você investiga a cama. Tem um comprimido Novril em cima dela.")
                    time.sleep(0.5)

                    #"menu" da cama

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - Deseja ver o Novril")
                    print("4 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "4":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        ler_documento(sala_atual, 14)

            elif i == "2":
                r = True
                local = "baixo_cama"

                while r == True:
                    print("você vê em baixo da cama. Um lugar imundo, tantas teias de aranha que quase não avista nada. Você vê em relances uma carta de seu pai. Talvez tenha mais algo.")
                    time.sleep(0.5)

                    #menu do baixo_cama

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("4 - ler carta")
                    print("5 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4", "5"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "5":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        if objetoo[15]["coletavel"] == True:
                            print("opa, parece que tinha mais algo aqui!")

                        inventario.pegar_objeto(sala_atual, local)

                    elif ka == "4":
                        ler_documento(sala_atual, 18)

            elif i == "3":
                r = True
                local = "quadrojovem"

                while r == True:

                    if objetoo[1]["dilacerado"] == True:
                        print("Restos do quadro do jovem")
                        time.sleep(0.5)
                        print("A tela foi dilacerada. Tiras de pano e tinta, parecida com sangue, se espalham pelo quarto.")

                    else:
                        print(objetoo[1]["nome"])
                        time.sleep(0.5)
                        print(objetoo[1]["descricao"])
                    time.sleep(0.5)

                    #menu do quadro

                    print("1 - voltar")
                    print("2 - usar item")
                    print("3 - mudar de cômodo")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "3":
                        nova_sala = salas.comodos(sala_atual)
                        if nova_sala != sala_atual:
                            return nova_sala

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)
