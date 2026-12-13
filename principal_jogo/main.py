#iniciara o game
import salas
import investigacao
import objetos
import inventario
import interacao
import jogo
import progresso
import time
import quadro
import texto
import interface

sim = ["sim", "s"]
nao = ["nao", "não", "n"]

inicio = False

iniciar = input("deseja iniciar o jogo? sim/s ou não/n? ").lower().strip()

while iniciar not in sim and iniciar not in nao:
    iniciar = input("DIGITE SIM (S) OU NÃO (N). ").lower().strip()

if iniciar in sim:
    print("pode iniciar")
    inicio = True

else:
    print("deveria nem ter executado😤.")

finais = progresso.carregar_finais()
for final in finais:
    final[3] = int(final[3])


#==========================================================#

print()
time.sleep(0.3)
print("=-" * 30)

if inicio == True:

    print(texto.INTRO)


while inicio == True:
    # cada partida começa do zero (objetos, inventário e progresso)
    objetos.objetos = objetos.objets()
    inventario.limpar_inventario()
    progresso.matriz_progresso = progresso.criar_progresso()
    progresso.documentos_lidos.clear()
    progresso.salvar_progresso(progresso.matriz_progresso)

    entrou_na_casa = False

    time.sleep(1.5)
    print()
    print("Você entra na casa?")

    resposta = input("sim (s) ou nao (n)? ").lower().strip()

    while resposta not in sim and resposta not in nao:
        resposta = input("Espero não ter que ficar dizendo sempre se é para digitar sim ou não: ").lower().strip()

    if resposta in sim:

        time.sleep(0.3)
        print("Você entrou na casa.")

        entrou_na_casa = True

    else:

        time.sleep(0.3)
        print("Tudo bem, você não quer seguir o destino...")
        print()
        time.sleep(0.3)
        print("=-" * 30)
        time.sleep(0.8)

        print("no outro dia:")
        print(texto.DIA_2)

        resposta = input("você quer entrar na casa, não quer? sim (s) ou não (n)? ").lower().strip()
        if resposta in sim:

            time.sleep(0.3)
            print("muito bem, você entrou na casa!")
            entrou_na_casa = True

        elif resposta not in sim and resposta not in nao:
            time.sleep(0.3)
            print("vamos considerar seu erro de digitação como um sim! OBA!")
            entrou_na_casa = True

        else:
            time.sleep(0.3)
            print("Tudo bem, você não quer seguir o destino...")
            print()
            time.sleep(0.3)
            print("=-" * 30)
            time.sleep(0.8)

            print("no outro dia:")
            time.sleep(0.3)

            print(texto.DIA_3)

            time.sleep(0.3)

            print("DESEJA ENTRAR NA CASA ABANDONADA PARA (EM DELÍRIOS) RECUPERAR IMPRESSORA EPSON SMART PERDIDA?")

            time.sleep(0.3)


            resposta = input("NÃO VAI PERDER A IMPRESSORA NÉ? ENTRA S/N? ").lower().strip()
            if resposta in sim:

                time.sleep(0.3)
                print("de preferência, pare de evitar o destino do jogo.😡")

                time.sleep(0.3)
                print("entrou!!")

                entrou_na_casa = True

            elif resposta in nao:
                time.sleep(0.7)
                print("=-" * 30)
                time.sleep(2)

                print(texto.FINAL_BALA)

                time.sleep(1)
                print()
                print("=-" * 30)
                print("Você descobriu o final 1! Parabéns!")

                finais[0][3] += 1
                progresso.salvar_finais(finais)



            elif resposta not in sim and resposta not in nao:
                time.sleep(0.3)
                print("vamos considerar seu erro de digitação como um sim! OBA!")
                entrou_na_casa = True

    #=======================divisao====================#

    if entrou_na_casa == True:

        time.sleep(0.8)
        print("=-" * 30)
        print()
        print(texto.NOSTALGIA)

        # Define o cômodo inicial.
        sala_atual = salas.sala_inicial

        while entrou_na_casa == True:
            nome_sala = salas.salas[sala_atual]

            # primeira vez no cômodo: mostra a descrição e marca como visitado
            if progresso.matriz_progresso[1][sala_atual + 1] == 0:
                print()
                print(texto.SALAS[nome_sala])
                progresso.progresso_visita(progresso.matriz_progresso, sala_atual)

            print("\nVocê está em:", nome_sala)
            resposta = jogo.menu()


            # INVESTIGAR SALA (abre os lugares do cômodo: sofá, relógio, cama...)

            if resposta == "1":
                investigacao.investigar(sala_atual)


            # UTILIZAR ITEM

            elif resposta == "2":
                interacao.interagir(sala_atual, "")


            # MUDAR DE CÔMODO

            elif resposta == "3":
                sala_atual = salas.comodos(sala_atual)


            # VER INVENTÁRIO

            elif resposta == "4":
                inventario.mostrar_inventario()


            # VER PROGRESSO

            elif resposta == "5":
                progresso.mostrar_progresso()


            # SAIR DA EXPLORAÇÃO

            elif resposta == "6":
                entrou_na_casa = False


            # INTERAGIR COM O QUADRO (finais de morte)

            elif resposta == "7":
                indice_final = quadro.interagir_quadro(nome_sala)
                if indice_final is not None:
                    print()
                    print(f"Você descobriu o final {indice_final + 1}!")
                    finais[indice_final][3] += 1
                    progresso.salvar_finais(finais)
                    entrou_na_casa = False


            # VERIFICAR FINAL BOM (os 3 quadros destruídos)

            if(
                entrou_na_casa == True
                and objetos.objetos[1]["dilacerado"] == True
                and objetos.objetos[2]["queimado"] == True
                and objetos.objetos[3]["exorcizado"] == True
            ):
                time.sleep(1)
                print(texto.FINAL_BOM)
                time.sleep(2)

                print("PARABÉNS, VOCÊ GANHOU O JOGO COM O FINAL BOM!")
                finais[1][3] += 1
                progresso.salvar_finais(finais)
                entrou_na_casa = False


#===========================RECOMECAR===========================#
    time.sleep(1)


    ver_final = input("deseja ver seus finais desbloqueados? s/n? ").lower().strip()
    if ver_final in sim:
        progresso.ver_finais(finais)

    inicio = jogo.recomecar()