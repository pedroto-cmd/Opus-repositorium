#iniciara o game
import objetos
from finais import finaisl

import operator
import time

sim = ["sim", "s"]
nao = ["nao", "não", "n"]

inicio = False

iniciar = input("deseja iniciar o jogo? sim/s ou não/n? ").lower().strip()

while iniciar not in sim and iniciar not in nao:
    iniciar = input("DIGITE SIM (S) OU NÃO (N). ").lower().strip()

if iniciar in sim:
    print("pode iniciar😇")
    inicio = True

else:
    print("deveria nem ter executado😤.")


#==========================================================#

print()
time.sleep(0.3)
print("=-" * 30)

if inicio == True:

    with open("Opus-repositorium/principal_jogo/requirements.txt", "r", encoding="utf-8") as arq:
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
                time.sleep(0.2)
                print("=-" * 30)
                time.sleep(1)

                print(partes[4])

                time.sleep(1)
                print()
                print("=-" * 30)
                print("Você descobriu o final 1! Parabéns!")
                finaisl[0][3] += 1

                #corrigir o negocio aqui do recomecar

            elif resposta not in sim and resposta not in nao:
                time.sleep(0.3)
                print("vamos considerar seu erro de digitação como um sim! OBA!")
                entrou_na_casa = True

    # CONTINUACAO AQ💯💯💯💯💯,
    while entrou_na_casa == True:
        time.sleep(0.8)
        print("=-" *30)
        print()
        time.sleep(0.8)
        print("você entrou na casa, mas não consegue sair. Está na sala de estar.")

        #final_principal:#
        
        
        
#===========================RECOMECAR===========================#
    time.sleep(1)

    print("deseja recomeçar do zero?")

    ver_finais = input("s/n? ").lower().strip()
    recomecar = input("s/n? ").lower().strip()

    while recomecar not in sim and recomecar not in nao:
        recomecar = input("Digite sim (s) ou não (n): ").lower().strip()

    if recomecar in nao:
        print("JOGO ENCERRADO. OBRIGADO POR JOGAR!")
        inicio = False

    else:

        print("certo! vamos recomeçar.")