import time
import objetos
import interface
from pathlib import Path
import salas

cacojovem = Path(__file__).resolve().parent.parent
cadatajovem = cacojovem /"jovem.png"

cacovelho = Path(__file__).resolve().parent.parent
cadatavelho = cacovelho /"velho.png"

cacodiabo = Path(__file__).resolve().parent.parent
cadatadiabo = cacodiabo /"diabo.png"



# "indice" = posição do final em progresso.FINAIS_PADRAO
quadros = { #definir os quadros
    1:{"destruido": "dilacerado", "indice":2, "texto": "O jovem começa a te encarar cada vez mais, seu sorriso começa a se abrir mais e mais, ate ele te consumir por completo."},
    2:{"destruido": "queimado", "indice":3, "texto": "O velho te causa uma pena, uma estranha culpa te dilacera de dentro para fora, o quadro começa a te puxar, derrepente, afogado em meio a tinta, voce sente que esse foi o seu destino desde seu nascimento."},
    3:{"destruido": "exorcizado", "indice":4, "texto": "O diabo te causa pavor, um medo primordial que te impossibilita de se mover, seu corpo começa a envelhecer, ate não conseguir nem ficar de pe, o ser se manifesta em sua frente, voce sente uma sensação que sua carne sempre lhe pertenceu."}
}

def interagir_quadro(nome_sala):
    id_quadro = None
    for id_objeto in quadros:
        if objetos.objetos[id_objeto]["sala"] == nome_sala:
            id_quadro = id_objeto

        if id_quadro == 3:
            interface.janela_init.pedir_img("dados/imgs/diabo.png")
        if id_quadro == 2:
            interface.janela_init.pedir_img("dados/imgs/velho.png")
        if id_quadro == 1:
            interface.janela_init.pedir_img("dados/imgs/jovem.png")

    if id_quadro is None:
        print("Não existem quadros neste comodo.")
        return None

    quadro = quadros[id_quadro]
    dados = objetos.objetos[id_quadro]

#caso o quadro esteja destruido
    if dados[quadro["destruido"]] == True:
        print("Apenas os restos putrido da tinta pode ser visto")
        return None
    print("Ao se aproximar do quadro, uma estranha sensação de desejo lhe cerca, voce QUER, olhar pro quadro... mas talvez isso não seja uma boa escolha...")
    resposta = input("Deseja mesmo o observar? s/n ").lower().strip()
    if resposta not in ["s", "sim"]:
        print("Voce se controla, um sentimento que essa escolha salvou sua vida lhe preenche")

        if id_quadro == 3:
            interface.janela_init.pedir_img("dados/imgs/estudio.png")
        if id_quadro == 2:
            interface.janela_init.pedir_img("dados/imgs/sala_de_jantar.png")
        if id_quadro == 1:
            interface.janela_init.pedir_img("dados/imgs/quarto.png")

        return None

    time.sleep(1)
    print("=-"*30)
    print(quadro["texto"])
    time.sleep(2)
    print("=-"*30)
    print(f"Seu pai sempre te falou, a arte é um reflexo de quem a contempla. O quadro nunca foi a arte, você, é a verdadeira obra, e o quadro está de contemplando.")
    return quadro["indice"]