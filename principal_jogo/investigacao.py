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
    # sala_atual = número da sala (0 a 3), igual ao índice em salas.salas.
    # Todos os objetos vêm de objetos.objetos (um dicionário só, compartilhado pelo jogo todo).
    objetoo = objetos.objetos

    local = ["sofa", "relogio", "parede", "mesa_janta", "baixo_mesa" "gaveta", "cama", "guarda-roupa", "em baixo da cama"]

    r = False

    if sala_atual == 0:

        while True:
            # menu da sala
            print("1 - investigar sofá")
            print("2 - investigar relógio")
            print("3 - investigar estante")
            print("4 - voltar")
            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "4":
                return

            if i == "1":
                r = True
                local = "sofa"

                while r == True:
                    print(objetoo[7]["nome"])
                    time.sleep(0.5)
                    print(objetoo[7]["descricao"])
                    if objetoo[7]["sofa aberto"] == True:
                        print("O sofá está cortado, com o enchimento para fora.")
                    time.sleep(0.5)

                    #"menu" do sofa

                    if objetoo[12]["oculto"] == False and objetoo[12]["coletavel"] == True:
                        print("eitchaaa tem uma chaveee")

                    else:
                        print("não tem nada para pegar 😢")

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - parece que tem um jornal aqui! Deseja ler?")
                    print("4 - pegar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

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

                    if objetoo[5]["oculto"] == False and objetoo[5]["coletavel"] == True:
                        print("Tem um boneco de pano dentro do relógio!")

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - acertar a hora do relógio")
                    print("4 - pegar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        if objetoo[5]["oculto"] == False:
                            print("Você já abriu o relógio.")

                        else:
                            hora = input("Que horas você coloca no relógio? (ex: 12:00) ")
                            hora = hora.replace(":", "").replace("h", "").replace(" ", "")

                            # o Novril diz: "o último suspiro de hoje" -> 23:59. Para mudar a resposta, mude aqui.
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
                                print("Os ponteiros giram, mas nada acontece... não deve ser essa a hora.")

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

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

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
            print("3 - investigar próximo ao violino")
            print("4 - investigar a gaveta")
            print("5 - investigar... o quadro do diabo.")
            print("6 - voltar")
            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4", "5", "6"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "6":
                return

            if i == "1":
                r = True
                local = "mesa_estudio"

                while r == True:
                    print("Ao olhar, você se surpreende com os desenhos. Parecem bonitos, mas ao mesmo tempo, até mesmo malignos.")
                    time.sleep(0.5)

                    #"menu" da mesa do estudio

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - Ler a carta da mesa?")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        ler_documento(sala_atual, 20)

            elif i == "2":
                r = True
                local = "parede_estudio"

                while r == True:
                    print("Uma parede com uma pequena fresta em cima.")
                    time.sleep(0.5)

                    #menu da parede

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "3":
                r = True
                local = "violino_trionto"

                while r == True:
                    print("Um violino em Trionto, na afinação Camille Saint-Saëns. ")
                    time.sleep(0.5)

                    if 21 in inventario.itens and objetoo[22]["destruido"] == False:
                        print("Agora você pode ver, O crucifixo está do lado do violino! Porém... Está selado por um cubo amaldiçoado. Este cubo tem olhos, como olhos humanos que foram arrancados e colocados no cubo, mas eles se mexem... Observam tudo. SÓ É POSSÍVEL PEGAR O CRUCIFIXO SE FECHAR TODOS OS OLHOS DO CUBO.  ")

                    if objetoo[22]["destruido"] == True and objetoo[4]["coletavel"] == True:
                        print("O cubo se foi. O crucifixo está do lado do violino!")

                    time.sleep(0.5)

                    #menu do violino

                    print("1 - sair")

                    if 21 in inventario.itens and objetoo[22]["destruido"] == False:
                        print("2 - usar item contra o Cubo Maldito")

                    else:
                        print("2 - usar item")

                    print("3 - pegar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "4":
                r = True
                local = "gaveta"

                while r == True:
                    print(objetoo[13]["nome"])
                    time.sleep(0.5)

                    if objetoo[13]["aberta"] == True:
                        print("A gaveta está aberta, a tranca derretida.")

                    #menu da gaveta

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "5":
                r = True
                local = "quadrodiabo"

                while r == True:
                    print(objetoo[3]["nome"])
                    time.sleep(0.5)
                    print(objetoo[3]["descricao"])
                    time.sleep(0.5)

                    #menu do quadro

                    print("1 - sair")
                    print("2 - usar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)


#===========================divisao===========================#


    if sala_atual == 2:

        while True:
            # menu da sala
            print("1 - investigar a mesa de jantar")
            print("2 - investigar em baixo da mesa de jantar")
            print("3 - investigar o quadro")
            print("4 - voltar")
            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "4":
                return

            if i == "1":
                r = True
                local = "mesa_janta"

                while r == True:
                    print(objetoo[16]["nome"])
                    time.sleep(0.5)
                    print(objetoo[16]["descricao"])
                    time.sleep(0.5)

                    #"menu" da mesa

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - Deseja ler a carta?")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        ler_documento(sala_atual, 17)

            elif i == "2":
                r = True
                local = "baixo_mesa"

                while r == True:
                    print("você está em baixo da mesa. Mas que estranho, você sente que aqui deveria ter mais alguma coisa... Além da tesoura.")
                    time.sleep(0.5)

                    if inventario.objeto_visivel(19) == True and objetoo[19]["coletavel"] == True:
                        print("Agora você enxerga! Tem uma agulha jogada aqui.")

                    #menu do baixo_mesa

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        inventario.pegar_objeto(sala_atual, local)

            elif i == "3":
                r = True
                local = "quadrovelho"

                while r == True:
                    print(objetoo[2]["nome"])
                    time.sleep(0.5)
                    print(objetoo[2]["descricao"])
                    time.sleep(0.5)

                    #menu do quadro

                    print("1 - sair")
                    print("2 - usar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)


#===========================divisao===========================#


    if sala_atual == 3:

        while True:
            # menu da sala
            print("1 - investigar cama")
            print("2 - investigar em baixo da cama")
            print("3 - investigar quadro")
            print("4 - voltar")
            print("-" * 30)

            i = input("o que deseja investigar? ").strip()

            while i not in ["1", "2", "3", "4"]:
                i = input("digite certo, dedo torto. ").strip()

            if i == "4":
                return

            if i == "1":
                r = True
                local = "cama"

                while r == True:
                    print("Você investiga a cama. Tem um comprimido Novril em cima dela.")
                    time.sleep(0.5)

                    #"menu" da cama

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - Deseja ver o Novril")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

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

                    print("1 - sair")
                    print("2 - usar item")
                    print("3 - pegar item")
                    print("4 - ler carta")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2", "3", "4"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)

                    elif ka == "3":
                        print("opa, parece que tinha mais algo aqui!")
                        inventario.pegar_objeto(sala_atual, local)

                    elif ka == "4":
                        ler_documento(sala_atual, 18)

            elif i == "3":
                r = True
                local = "quadrojovem"

                while r == True:
                    print(objetoo[1]["nome"])
                    time.sleep(0.5)
                    print(objetoo[1]["descricao"])
                    time.sleep(0.5)

                    #menu do quadro

                    print("1 - sair")
                    print("2 - usar item")
                    print("-" * 30)

                    ka = input("o que deseja fazer? ").strip()

                    while ka not in ["1", "2"]:
                        ka = input("digite certo, dedo torto. ").strip()

                    if ka == "1":
                        r = False

                    elif ka == "2":
                        interacao.interagir(sala_atual, local)


#===========================divisao===========================#