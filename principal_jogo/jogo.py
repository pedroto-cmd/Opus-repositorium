#gerenciamento e loops do game
inicio = True
import progresso
sim = ["sim", "s"]
nao = ["nao", "não", "n"]
import time

inicio = True
def recomecar_():
    time.sleep(1)
    print("deseja recomeçar do zero?")
    
    recomecar = input("s/n? ").lower().strip()

    while recomecar not in sim and recomecar not in nao:
        recomecar = input("Digite sim (s) ou não (n): ").lower().strip()

    if recomecar in nao:
        print("JOGO ENCERRADO. OBRIGADO POR JOGAR!")
        return False
    else:
        return True


def menu():
    print("[Q] recomeçar")
    print("[E] ver inventário")
    print("[P] ver progresso")
    print()
    print("=-" *30)
    resposta = input("O QUE DESEJA FAZER?").strip()
    while resposta not in "QEPFqepf":
        print("[Q] recomeçar")
        print("[E] ver inventário")
        print("[P] ver progresso")
        print("=-" *30)
        resposta = input("O QUE DESEJA FAZER?").strip()   
    return resposta



objetosl= {
    1: {
        "nome": "Quadro do jovem",
        "sala": "quarto",
        "descricao": "Um quadro homem, seu rosto exibe um olhar de esperança, um olhar que talvez você tenha perdido a muito tempo, o quadro parece menos profissional do que os outros, talvez tenha sido o primeiro do pintor? Você não consegue ter certeza \nAlgo lhe diz para não olhar para sua face por muito tempo...",
        "id": 1,
        "dilacerado": False

    },

    2: {
        "nome": "Quadro do velho",
        "sala": "Sala de Jantar",
        "descricao": "Um quadro de um velho destruído, seu rosto exibe um olhar de desespero, um olhar de alguém que já perdeu tudo, você não consegue nem imaginar a sensação de tal desgraça. \nO quadro parece o bastante profissional, se assemelhando com a era de ouro do pintor",
        "id": 2,
        "queimado": False
    },

    3: {
        "nome": "Quadro do diabo",
        "sala": "estudio",
        "descricao": "O quadro ao mesmo tempo que parece ser do pintor, não se assemelha a seu estilo, é como se algo o tivesse tomado enquanto ele fazia tal aberração \nVoce encontra uma pequena anotação em baixo de um dos quadros; 'livro amarelo'",
        "id": 3,
        "exorcizado": False
    },
}


