import objetos
import salas
import inventario
import time
import interacao

investigacao = {
    "sala de estar": "",
    "estudio": "",
    "sala de jantar": "",
    "quarto": ""

}

id_item = None


r = False


def investigar(sala_atual):
    objetoo = objetos.objets()
    local = ["sofa", "relogio", "parede", "mesa_janta", "baixo_mesa" "gaveta", "quadrojovem", "cama", "baixo_cama", "quadrovelho", "mesa_estudio", "parede_estudio", "violino_trionto", "quadrodiabo"]

    if sala_atual == 0:

        #menu da sala

        print ("1- investigar sofá")
        print ("2- investigar relógio")
        print ("3 - investigar estante")
        print ("4 - voltar")
        print("-" * 30)

        time.sleep(2)
        i = input("o que deseja investigar?").strip()
        
        if i == "1":
            r = True

            local = local[0]

            while r == True:
                print(objetoo[5]["nome"])
                time.sleep(0.8)
                print(objetoo[5]["descricao"])

                time.sleep(3)

                #"menu" do sofa

                if objetoo[12]["oculto"] == True:
                    print("não tem nada para pegar 😢")

                elif objetoo[12]["oculto"] == False and objetoo[12]["coletavel"] == True:
                    print("eitchaaa tem uma chaveee")


                print("1 -  sair")
                time.sleep(0.2)

                print("2 - usar item")
                time.sleep(0.2)

                print("3 - parece que tem um jornal aqui! Deseja ler?")
                time.sleep(0.2)

                print("4 - pegar item")
                time.sleep(0.2)

                print("-" * 30)

                time.sleep(1.5)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == "3":
                    time.sleep(0.5)

                    print(objetoo[9]["nome"])
                    print()

                    time.sleep(1.5)

                    print(objetoo[9]["descricao"])

                elif ka == "4":
                    inventario.pegar_objeto(id_item, local)


        #segunda parte: investiga relógio

        elif i == 2:
            r = True

            local = local[1]

            while r == True:
                print(objetoo[10]["nome"])
                time.sleep(0.8)
                print(objetoo[10]["descricao"])

                time.sleep(3)

                #menu do relogio

                print("1 -  sair")
                time.sleep(0.2)

                print("2 - usar item")
                time.sleep(0.2)

                print("3 - pegar item")
                time.sleep(0.2)

                print("-" * 30)

                time.sleep(1)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 


        #terceira parte: vê o quadro.

        elif i == 3:
            r = True

            local = local[2]

            while r == True:

                print("Nossa, que parede estranha... mas o que você esperava? afinal, é so uma parede...")

                time.sleep(1)

                print("Ao mesmo tempo, parece que há algo vivo dentro da parede... chega a me dar calafrios.")


                time.sleep(2)

                #menu da parede

                print("1 -  sair")
                time.sleep(0.2)

                print("2 - usar item")
                time.sleep(0.2)

                print("3 - pegar item")
                time.sleep(0.2)

                print("-" * 30)

                time.sleep(1)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 


        #quarta parte: volta.
        elif i == 4:
            return



#===========================divisao===========================#



    if sala_atual == 1:

        print ("1- investigar a mesa de jantar")
        print ("2- investigar em baixo da mesa de jantar")
        print ("3 - investigar a gaveta")
        print ("4 - investigar o quadro")
        print ("5 - voltar")
        print("-" * 30)

        time.sleep(2)
        i = input("o que deseja investigar?").strip()
        
        if i == "1":
            r = True

            local = local[3]

            while r == True:
                print(objetoo[16]["nome"])
                time.sleep(0.8)
                print(objetoo[16]["descricao"])

                time.sleep(3)

                #"menu" do sofa

                print("1 -  sair")
                time.sleep(0.2)
                print("2 - usar item")

                time.sleep(0.2)
                print("3 - Deseja ler a carta?")

                time.sleep(0.2)
                print("-" * 30)

                time.sleep(1)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == "3":
                    time.sleep(0.5)

                    print(objetoo[17]["nome"])
                    print()

                    time.sleep(1)

                    print(objetoo[17]["descricao"])
                    time.sleep(1)


        #segunda parte: em baixo da mesa

        elif i == 2:
            r = True

            local = local[4]

            while r == True:
                print("você está em baixo da mesa. Mas que estranho, você sente que aqui deveria ter mais alguma coisa... Além da tesoura.")
                time.sleep(0.8)
                time.sleep(0.8)

                #menu do baixo_mesa

                print("1 -  sair")
                print("2 - usar item")
                print("3 - pegar item")
                print("-" * 30)

                time.sleep(2)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == "3":
                    inventario.pegar_objeto(id_item, local)

        #terceira parte: vê a gaveta.

        elif i == 3:
            r = True

            local = local[5]

            while r == True:

                print(objetoo[13]["nome"])
                time.sleep(1)

                #menu da gaveta

                print("1 -  sair")
                print("2 - usar item")
                print("3 - pegar item")
                print("-" * 30)

                time.sleep(2)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == 3:
                    inventario.pegar_objeto(id_item, local)


        #quarta parte: quadro.
        elif i == 4:

            local = local[6]

            while r == True:

                print(objetoo[1]["nome"])
                time.sleep(0.5)

                print(objetoo[1]["descricao"])
                time.sleep(1.2)

                #menu do quadro

                print("1 -  sair")
                print("2 - usar item")
                print("-" * 30)

                time.sleep(2)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 


        #a quinta sai
        elif i == 5:
            return



#===========================divisao===========================#



    if sala_atual == 1:

        print ("1- investigar cama")
        print ("2- investigar em baixo da cama")
        print ("3 - investigar quadro")
        print ("4 - voltar")
        print("-" * 30)

        time.sleep(2)
        i = input("o que deseja investigar?").strip()
        
        if i == "1":
            r = True

            local = local[7]

            while r == True:

                print("Você investiga a cama. Tem um comprimido Novril em cima dela.")

                time.sleep(1)

                #"menu" do sofa

                print("1 -  sair")
                time.sleep(0.2)
                print("2 - usar item")

                time.sleep(0.2)
                print("3 - Deseja ver o Novril")

                time.sleep(0.2)
                print("-" * 30)

                time.sleep(1)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == "3":
                    time.sleep(0.5)

                    print(objetoo[14]["nome"])
                    print()

                    time.sleep(1)

                    print(objetoo[14]["descricao"])
                    time.sleep(1)


        #segunda parte: em baixo da mesa

        elif i == 2:
            r = True

            local = local[8]

            while r == True:
                print("você vê em baixo da cama. Um lugar imundo, tantas teias de aranha que quaase não avista nada. Você vê em relances uma carta de seu pai. Talvez tenha mais algo.")
                time.sleep(3)

                #menu do baixo_mesa

                print("1 -  sair")
                print("2 - usar item")
                print("3 - pegar item")
                print("4 - ler carta")
                print("-" * 30)

                time.sleep(2)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == "3":
                    print("opa, parece que tinha mais algo aqui!")
                    inventario.pegar_objeto(id_item, local)

                elif ka == "4":
                    print(objetoo[18]["nome"])
                    time.sleep(0.8)
                    print(objetoo[18]["descricao"])

        #terceira parte: vê o quadro.

        elif i == 3:
            r = True

            local = local[9]

            while r == True:

                print(objetoo[2]["nome"])
                time.sleep(1)
                print(objetoo[2]["descricao"])

                #menu do quadro

                print("1 -  sair")
                print("2 - usar item")


                time.sleep(2)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 



        #quarta parte: volta.
        elif i == 4:
            return



#===========================divisao===========================#



    if sala_atual == 1:

        print ("1- investigar a mesa do estúdio (atêlie)")
        print ("2- investigar a parede do estudio")
        print ("3 - investigar próximo ao violino")
        print ("4 - investigar... o quadro do diabo.")
        print ("5 - voltar")
        print("-" * 30)

        time.sleep(2)
        i = input("o que deseja investigar?").strip()
        
        if i == "1":
            r = True
            local = local[10]

            while r == True:

                print("Ao olhar, você se surpreende com os desenhos. Parecem bonitos, mas ao mesmo tempo, até mesmo malignos.")

                time.sleep(1)

                #"menu" da mesa do estudio

                print("1 -  sair")
                time.sleep(0.2)
                print("2 - usar item")

                time.sleep(0.2)
                print("3 - Ler a carta da mesa?")

                time.sleep(0.2)
                print("-" * 30)

                time.sleep(1)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == "3":
                    time.sleep(0.5)

                    print(objetoo[20]["nome"])
                    print()

                    time.sleep(0.7)

                    print(objetoo[20]["descricao"])
                    time.sleep(1)


        #===== segunda parte: parede do estudio =====

        elif i == 2:
            r = True

            local = local[11]

            while r == True:
                print("Uma parede com uma pequena fresta em cima.")
                time.sleep(1)

                #menu da parede

                print("1 -  sair")
                print("2 - usar item")
                print("3 - pegar item")
                print("-" * 30)

                time.sleep(2)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == "3":
                    print("opa, parece que tinha mais algo aqui!")
                    inventario.pegar_objeto(id_item, local)

        #terceira parte: vê perto do violino.

        elif i == 3:
            r = True

            local = local[12]

            while r == True:

                print("Um violino em Trionto, na afinação Camille Saint-Saëns. ")
                time.sleep(1)

                if objetoo[21] in inventario.itens and objetoo[22]["destruido"] == False:
                    print("Agora você pode ver, O crucifixo está do lado do violino! Porém... Está selado por um cubo amaldiçoado. Este cubo tem olhos, como olhos humanos que foram arrancados e colocados no cubo, mas eles se mexem... Observam tudo. SÓ É POSSÍVEL PEGAR O CRUCIFIXO SE FECHAR TODOS OS OLHOS DO CUBO.  ")

                time.sleep(1)
                
                #menu do quadro

                print("1 -  sair")
                if objetoo[21] not in inventario.itens or objetoo[22]["destruido"] == True:
                    print("2 - usar item")

                elif objetoo[21] in inventario.itens and objetoo[22]["destruido"] == False: 
                    print("2 - usar item contra o Cubo Maldito")

                print("3 - pegar item")
                print("-" * 30)

                time.sleep(2)

                ka = input("o que deseja fazer?").strip()

                while ka not in ["1", "2", "3"]:
                    time.sleep(0.2)

                    ka = input("digite certo, dedo torto.")

                if ka == "2":
                    interacao.interagir(sala_atual, local)

                elif ka == "1":
                    return 

                elif ka == 3:
                    inventario.pegar_objeto(id_item, local)


        #quarta parte: quadro
        elif i == 4:
             r = True
 
             local = local[13]
 
             while r == True:
                 print(objetoo[3]["Nome"])
                 time.sleep(0.7)
                 print(objetoo[3]["descricao"])
 
                 #menu da parede
 
                 print("1 -  sair")
                 print("2 - usar item")
                 print("-" * 30)
 
                 time.sleep(2)
 
                 ka = input("o que deseja fazer?").strip()
 
                 while ka not in ["1", "2", "3"]:
                     time.sleep(0.2)
 
                     ka = input("digite certo, dedo torto.")
 
                 if ka == "2":
                     interacao.interagir(sala_atual, local)
 
                 elif ka == "1":
                     return 
 

            








def investigar(sala_atual):
    if investigacao[sala_atual] != "":
        print(investigacao[sala_atual])



def investigar_sala(sala_atual, parte_atual):
    print("\n========== OBJETOS DA SALA ==========")
    objetos_sala = []
    for id_objeto, objeto in objetos.objetos.items():
        if objeto["sala"] == salas.salas[sala_atual]:
            if sala_atual == 0:
                    if id_objeto not in [1, 2, 3] or objeto["coletavel"] == True:
                        if objeto["coletavel"] == True:
                            situacao = "coletável"

        else:
            situacao = "não coletável"
            print(f"{id_objeto} - {objeto['nome']} - {situacao}")
            objetos_sala.append(id_objeto)


    print("=-" * 25)

    escolha = input(
        "Digite o ID do objeto que deseja pegar ou ENTER para voltar: "
    ).strip()

    if escolha == "":
        return
    if not escolha.isdigit():

        print("Digite um número válido.")
        return
    id_item = int(escolha)

    if id_item not in objetos_sala:
        print("Esse objeto não está nesta sala.")
        return

    inventario.pegar_objeto(id_item, salas[sala_atual])