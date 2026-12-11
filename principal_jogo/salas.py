#Gerencia os quatro cenários e suas transições
import investigação
salas = ["sala_estar", "estudio", "sala_jantar", "quarto"]
from inventario import exibir_inv

sala_atual = 0

#O if as opções nepay

def comodos():
    global sala_atual
    if sala_atual == 0:
        print("")
        print("Voce esta na sala de estar, oque deseja fazer? \n \n 1 - Ir para o estudio \n 2 - Ir para a sala de jantar \n 3 - Ir para o quarto \n \n 4 - Investigar \n 5 - Inventário")
        print("")

        acao = input("Escolha qual quer ir: ")

        if acao == "1":
            sala_atual = 1
            print("")
            print("Voce entrou no estudio")
        elif acao == "2":
            sala_atual = 2
            print("")
            print("Voce entrou na sala de jantar")
        elif acao == "3":
            sala_atual = 3
            print("")
            print("Voce entrou no quarto")
        elif acao == "4":
            print("")
            print("")
            investigação.investigar(sala_atual) 
        elif acao == "5":
            print("")
            exibir_inv()
            
    else:
        print("O que deseja fazer?\n 1-Voltar \n 2-Investigar \n 3-Interagir com o quadro \n 5-Inventário")
        acao = input("O que ira fazer? ")
        
#agora, voce sempre tera ao menos uma opção, interagir com voltar ne pay
        if acao == "1":
            sala_atual = 0
            print("")
            print("Voce voltou para a sala principal")
        elif acao == "2":
            print("")
            investigação.investigar(sala_atual)
        elif acao == "3":
            print("")
            investigação.quadros(sala_atual)
        elif acao == "5":
            print("")
            exibir_inv()
    comodos()