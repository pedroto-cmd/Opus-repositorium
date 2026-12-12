#iniciara o game
import salas
import investigação
import objetos
import inventario
import interacao
import jogo
import progresso
from pathlib import Path
import csv
import time
import quadro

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
matriz_progresso = progresso.criar_progresso()


#==========================================================#

print()
time.sleep(0.3)
print("=-" * 30)

if inicio == True:

    caminho_texto = Path(__file__).parent / "requirements.txt"
    with open(caminho_texto, "r", encoding="utf-8") as arq:
        conteudo = arq.read()

    partes = conteudo.split("§§§")

    print(partes[1])


while inicio == True:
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
        print(partes[2])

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

            print(partes[3])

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

                print(partes[4])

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
        print(partes[5])

        # Define o cômodo inicial.
        sala_atual = salas.sala_inicial

        while entrou_na_casa == True:
            nome_sala = salas.salas[sala_atual]
            print("\nVocê está em:", nome_sala)
            resposta = jogo.menu()


            # INVESTIGAR SALA

            if resposta == "1":
                investigação.investigar(nome_sala)
                salas.investigar_sala(sala_atual)


            # UTILIZAR ITEM

            elif resposta == "2":
                interacao.interagir(nome_sala)


            # MUDAR DE CÔMODO

            elif resposta == "3":
                sala_atual = salas.comodos(sala_atual)


            # VER INVENTÁRIO

            
            elif resposta == "4":
                q = None
                inventario.mostrar_inventario()
                print("=" * 33)


            # VER PROGRESSO

            elif resposta == "5":
                progresso.mostrar_progresso()


            # SAIR DA EXPLORAÇÃO

            elif resposta == "6":
                entrou_na_casa = False

            # OBSERVAR O QUADRO


            # VERIFICAR FINAL BOM
            elif resposta == "7":
                indice_final = quadro.interagir_quadro(nome_sala)
                if indice_final is not None:
                    finais[indice_final][3] += 1
                    progresso.salvar_finais(finais)
                    entrou_na_casa = False
            if(
                objetos.objetos[1]["dilacerado"] == True
                and objetos.objetos[2]["queimado"] == True
                and objetos.objetos[3]["exorcizado"] == True
            ):
                time.sleep(1)
                print("Voce destruiu tudo... ao voltar para a casa, olhar para a janela parece um pesadelo, algo ainda esta la no seu quintal, deitado no sofa, a unica coisa que voce sente é... calma? voce apenas encara tranquilamente o ser, porem ele não lhe encara de volta")

                time.sleep(4)
                print("Voce conseguiu acabar com a amaldição do resto de sua descendencia, porem não acabou com a sua propria praga.")

                time.sleep(2)
                print(partes[20])
                time.sleep(4)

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
    




            






