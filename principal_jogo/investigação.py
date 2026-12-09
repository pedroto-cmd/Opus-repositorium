investigação = {
    1: "texto de investigação do quarto.",
    2: "texto de investigação do estudio.",
    3: "texto de investigação da sala de jantar.",
}

def investigar(sala_atual):
    if sala_atual in investigação: #precisa estar na sala atual para ter a investigação correspondente
        print(investigação[sala_atual])
    else:
        print("Não há nada para investigar aqui.")