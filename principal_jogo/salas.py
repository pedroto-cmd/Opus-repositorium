#Gerencia os quatro cenários e suas transições
import investigação
salas = ["sala_estar", "estudio", "sala_jantar", "quarto"]

sala_atual = 0

#O if as opções nepay

def comodos():
    global sala_atual
    if sala_atual == 0:
        print("Voce esta na sala de estar, deseja ir para qual comodo? \n 1 - Ir para o estudio \n 2 - Ir para a sala de jantar \n 3 - Ir para o quarto \n 4 - Investigar")
#escolher o andar por numero ne pay
        acao = input("Escolha qual quer ir: ")

        if acao == "1":
            sala_atual = 1
            print("Voce entrou no estudio")
        elif acao == "2":
            sala_atual = 2
            print("Voce entrou na sala de jantar")
        elif acao == "3":
            sala_atual = 3
            print("Voce entrou no quarto")
        elif acao == "4":
            investigação.investigar(sala_atual)    
    else:
        print("O que deseja fazer?\n 1-Voltar \n 2-Investigar \n 3-Interagir com o quadro")
        acao = input("O que ira fazer? ")
        
#agora, voce sempre tera ao menos uma opção, interagir com voltar ne pay
        if acao == "1":
            sala_atual = 0
            print("Voce voltou para a sala principal")
        elif acao == "2":
            investigação.investigar(sala_atual)
        elif acao == "3":
            investigação.quadros(sala_atual)
    comodos()

comodos()

    


