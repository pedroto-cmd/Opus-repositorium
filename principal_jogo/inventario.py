import objetos
import progresso
import salas
from pathlib import Path
import csv

invpasta = Path(__file__).parent.parent / "dados"
invarquivo = invpasta / "inventario.csv"

sim = ["sim", "s"]
nao = ["nao", "não", "n"]

itens = []


def objeto_visivel(id_objeto):
    # True se o jogador consegue ver o objeto agora
    objeto = objetos.objetos[id_objeto]

    if objeto["oculto"] == False:
        return True

    # objetos que só aparecem com os óculos (id 21)
    if "so_com_oculos" in objeto and objeto["so_com_oculos"] == True and 21 in itens:
        return True

    return False


def mostrar_inventario():
    print("\n========== INVENTÁRIO ==========")

    if len(itens) == 0:
        print("Seu inventário está vazio.")

    else:
        for id_objeto in itens:
            print(f"{id_objeto} - {objetos.objetos[id_objeto]['nome']}")

    print("=" * 33)

    print()

    S = input("sair do inventário: ENTER. ")
    return S



def pegar_objeto(sala_atual, local):
    # Deixa o jogador pegar quantos objetos quiser desse local, um de cada vez.
    nome_sala = salas.salas[sala_atual]
    pegou_algum = False

    while True:
        # a lista é refeita a cada volta: o que já foi pego some dela
        pegaveis = []

        for id_objeto in objetos.objetos:
            objeto = objetos.objetos[id_objeto]

            if objeto["sala"] == nome_sala and objeto["local"] == local:
                if objeto["coletavel"] == True and objeto_visivel(id_objeto) == True:
                    pegaveis.append(id_objeto)

        if len(pegaveis) == 0:
            if pegou_algum == True:
                print("Não há mais nada para pegar aqui.")
            else:
                print("Não há nada para pegar aqui.")
            return

        print("\nO que deseja pegar?")
        for id_objeto in pegaveis:
            print(f"{id_objeto} - {objetos.objetos[id_objeto]['nome']}")
        print("digite ENTER para parar de pegar item")

        escolha = input("Digite o número do objeto: ").strip()

        if escolha == "":
            return

        if not escolha.isdigit():
            print("Digite um número válido.")
            continue

        id_objeto = int(escolha)

        if id_objeto not in pegaveis:
            print("Esse objeto não está aqui.")
            continue

        objeto = objetos.objetos[id_objeto]

        itens.append(id_objeto)
        objeto["coletavel"] = False
        pegou_algum = True
        print(f"Você coletou: {objeto['nome']}!")

        if id_objeto == 21:
            print("Os óculos mudam tudo... Talvez valha a pena revisitar os lugares que você já investigou.")

        salvar_inventario()
        progresso.objeto_progresso(progresso.matriz_progresso, sala_atual)


def remover_item(id_objeto):
    
    itens.remove(id_objeto)
    salvar_inventario()


def salvar_inventario():

    with open(invarquivo, "w", newline="", encoding="utf-8") as arqinv:
        escritor = csv.writer(arqinv)

        for id_objeto in itens:
            escritor.writerow([id_objeto])


def limpar_inventario():
    itens.clear()
    salvar_inventario()