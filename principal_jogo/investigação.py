import sys #pa usar o sys.exit() que encerra o programa
import finais
investigação = {
    1: "texto de investigação do estudio.",
    2: "texto de investigação da sala de jantar.",
    3: "texto de investigação do quarto.",
}
quadro = {
    1: "quadro do diabo",
    2: "quadro do velho",
    3: "quadro do jovem"
}

def investigar(sala_atual):
    if sala_atual in investigação:
        print(investigação[sala_atual])
    else:
        print("Não há nada para investigar aqui.")

def quadros(sala_atual):
    if sala_atual in quadro:
        print("Voce olha para o " + quadro[sala_atual] + ", voce sente que continuar olhando não é a melhor escolha...\n 1-Continue olhando \n 2-Pare de olhar")
        acao = input("quer continuar olhando? ")
        if acao == "1":
            finais.final(sala_atual)
            sys.exit()  #encerra o jogo com o codigo do sys pay
        elif acao == "2":
            print("Olhar para o quadro te deu arrepios, porem voce conseguiu se conter")