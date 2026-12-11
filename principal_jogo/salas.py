#Gerencia os quatro cenários e suas transições
import objetos
import inventario


salas = ["sala de estar", "estudio", "sala de jantar", "quarto"]
sala_inicial = 0

def investigar_sala(sala_atual):
    print("\n========== OBJETOS DA SALA ==========")
    objetos_sala = []

    for id_objeto, objeto in objetos.objetos.items():
        if objeto["sala"] == salas[sala_atual]:
            if id_objeto in [1, 2, 3] or objeto["coletavel"] == True:
                if objeto["coletavel"] == True:
                    situacao = "coletável"

                else:
                    situacao = "não coletável"
                print(f"{id_objeto} - {objeto['nome']} - {situacao}")
                objetos_sala.append(id_objeto)

    if len(objetos_sala) == 0:
        print("Não há objetos disponíveis nesta sala.")
        return

    print("=-" * 25)

    escolha = input(
        "Digite o ID do objeto que deseja pegar ou ENTER para voltar: "
    ).strip()

    if escolha == "":
        return
    if not escolha.isdigit():

        print("Digite um número válido.")
        return
    id_item = int(escolha)

    if id_item not in objetos_sala:
        print("Esse objeto não está nesta sala.")
        return

    inventario.pegar_objeto(id_item, salas[sala_atual])

#divisao

def comodos(sala_atual):
    if sala_atual == 0:
        print("\nVocê está na sala de estar.")
        print("1 - Ir para o estúdio")
        print("2 - Ir para a sala de jantar")
        print("3 - Ir para o quarto")
        print("0 - Permanecer")
        acao = input("Escolha para onde deseja ir: ").strip()

        while acao not in ["0", "1", "2", "3"]:
            acao = input("Digite uma opção válida: ").strip()

        if acao == "1":
            sala_atual = 1
            print("Você entrou no estúdio.")

        elif acao == "2":
            sala_atual = 2
            print("Você entrou na sala de jantar.")

        elif acao == "3":
            sala_atual = 3
            print("Você entrou no quarto.")

    else:

        print(f"\nVocê está no {salas[sala_atual]}.")
        print("1 - Voltar para a sala de estar")
        print("0 - Permanecer")

        acao = input("O que deseja fazer? ").strip()
        while acao not in ["0", "1"]:
            acao = input("Digite uma opção válida: ").strip()
        if acao == "1":
            sala_atual = 0
            print("Você voltou para a sala de estar.")

    return sala_atual


    


