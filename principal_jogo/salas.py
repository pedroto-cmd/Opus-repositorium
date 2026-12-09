#Gerencia os quatro cenários e suas transições
import investigação
salas = [
    "sala_estar",
    "estudio",
    "sala_jantar",
    "quarto"
]

sala_atual = 0

#O while True e o que faz o jogo rodar sem fim, o if as opções nepay
while True:


    if sala_atual == 0:
        print("Voce esta no comodo sala de estar \nDeseja ir para qual comodo? \n 1 - Ir para o estudio \n 2 - Ir para a sala de jantar \n 3 - Ir para o quarto")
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
    else:
        print("Voce entrou no quarto, o que deseja fazer?\n 1-Voltar \n 2-Investigar")
        acao = input("O que ira fazer? ")
#agora, voce sempre tera ao menos uma opção, interagir com voltar ne pay
        if acao == "1":
            sala_atual = 0
            print("Voce voltou para a sala principal")
        elif acao == "2":
            investigação.investigar(sala_atual)



    


