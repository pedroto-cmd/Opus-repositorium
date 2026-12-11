#iniciara o game
import objetos
from finais import finaisl

import csv
import operator
import time
from pathlib import Path
import jogo
from objetos import objetosl
import progresso
from pathlib import Path
from inventario import exibir_inv, pegar_objeto, salvar_item
from salas import comodos

arquivodeinventario = Path(__file__).resolve().parent.parent / "dados"
arquivo_inv = arquivodeinventario / "inventario.csv"

sim = ["sim", "s"]
nao = ["nao", "não", "n"]

inicio = False

print("")
iniciar = input("deseja iniciar o jogo? sim/s ou não/n? ").lower().strip()

while iniciar not in sim and iniciar not in nao:
    iniciar = input("DIGITE SIM (S) OU NÃO (N). ").lower().strip()

if iniciar in sim:
    print("pode iniciar😇")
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
                print("")
                print("de preferência, pare de evitar o destino do jogo.😡")
                print("")

                time.sleep(0.3)
                print("entrou!!")

                entrou_na_casa = True

            elif resposta in nao:
                time.sleep(0.3)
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

    # CONTINUACAO AQ💯💯💯💯💯,
    if entrou_na_casa == True:

        comodos()

        quadro1_dilacerado = objetosl[1]["dilacerado"]
        quadro2_queimado = objetosl[2]["queimado"]
        quadro3_exorcizado = objetosl[3]["exorcizado"]

        if entrou_na_casa:
            time.sleep(0.8)
            print("=-" * 30)
            print()
            time.sleep(0.8)
            print(partes[5])

        time.sleep(5)
        resposta = jogo.menu()

        if resposta in "Qq":
            entrou_na_casa = False

        if resposta in "Ee":
            exibir_inv()

        if resposta in "Pp":
            progresso.mostrar_progresso()

        if objetosl[1]["dilacerado"] == True and objetosl[2]["queimado"] == True and objetosl[3]["exorcizado"] == True:
            print(partes[20])
            time.sleep(4)
            print("PARABÉNS, VOCÊ GANHOU O JOGO COM O FINAL BOM!")
            entrou_na_casa = False
        
        #final_principal:#

        # quando a história continuar, troque isto pela lógica da casa. deixa isso no final
        entrou_na_casa = False


#===========================RECOMECAR===========================#
    time.sleep(1)


    ver_final = input("deseja ver seus finais desbloqueados? s/n? ").lower().strip()
    if ver_final in sim:
        progresso.ver_finais(finais)

    inicio = jogo.recomecar_()
    




            






