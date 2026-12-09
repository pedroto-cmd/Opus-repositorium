#Gerencia os quatro cenários e suas transições
salas = [
    "sala_estar",
    "estudio",
    "sala_jantar",
    "quarto"
]

sala_atual = 0

#O while True e o que faz o jogo rodar sem fim, o if as opções nepay
while True:
    print("Voce esta no comodo sala de estar \nDeseja ir para qual comodo?" )

    if sala_atual == 0:
        print("1 - Ir para o estudio")
        print("2 - Ir para a sala de jantar")
        print("3 - Ir para o quarto")
#escolher o andar por numero ne pay
        andar = input("Escolha qual quer ir: ")

        if andar == "1":
            sala_atual = 1
            print("Voce entrou no estudio")
        elif andar == "2":
            sala_atual = 2
            print("Voce entrou na sala de jantar")
        elif andar == "3":
            sala_atual = 3
            print("Voce entrou no quarto")
        andar = input("Deseja voltar? (Se sim, digite SIM): ")
#agora, voce sempre tera ao menos uma opção, interagir com voltar ne pay
        if andar == "SIM":
            sala_atual = 0
            print("Voce voltou para a sala principal")
    


