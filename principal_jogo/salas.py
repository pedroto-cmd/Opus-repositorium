import interface
#Gerencia os quatro cenários e suas transições

salas = ["sala de estar", "estudio", "sala de jantar", "quarto"]
sala_atual = 0
#divisao

def comodos(sala_atual):

        print(f"\nVocê está na {salas[sala_atual]}.")
        print("0 - Permanecer") 
        print("1 - Ir para o estúdio")
        print("2 - Ir para a sala de jantar")
        print("3 - Ir para o quarto")
        print("4 - Ir para a sala de estar")
        
        acao = input("Escolha para onde deseja ir: ").strip()

        while acao not in ["0", "1", "2", "3", "4"]: #caso não escreva um dos numeros, leva para digitar denovo
            acao = input("Digite a opção certa, dedo torto: ").strip()
        while acao != "0":
            if int(acao) - 1 == sala_atual:
                acao = input("Você já está nessa sala. Digite certo dedo torto: ").strip()

                while acao not in ["0", "1", "2", "3", "4"]:
                    acao = input("Digite uma opção válida: ").strip()
            else:
                break

        if acao == "0":
            pass
        elif acao == "1":
            sala_atual = 1
            interface.janela_init.pedir_img("dados/imgs/estudio.png")

        elif acao == "2":
            sala_atual = 2
            interface.janela_init.pedir_img("dados/imgs/sala_de_jantar.png")

        elif acao == "3":
            sala_atual = 3
            interface.janela_init.pedir_img("dados/imgs/quarto.png")

        elif acao == "4":
            sala_atual = 0
            interface.janela_init.pedir_img("dados/imgs/sala_de_estar.png")

        return sala_atual