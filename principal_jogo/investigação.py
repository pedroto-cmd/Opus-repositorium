import objetos
import salas
import inventario

investigacao = {

    "sala de estar": "",

    "estudio": "",

    "sala de jantar": "",

    "quarto": ""

}


def investigar(sala_atual):
    if investigacao[sala_atual] != "":
        print(investigacao[sala_atual])



def investigar_sala(sala_atual):
    print("\n========== OBJETOS DA SALA ==========")
    objetos_sala = []

    for id_objeto, objeto in objetos.objetos.items():
        if objeto["sala"] == salas.salas[sala_atual]:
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