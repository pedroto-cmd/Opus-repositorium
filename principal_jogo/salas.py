#Gerencia os quatro cenários e suas transições
import objetos
import inventario


salas = ["sala de estar", "estudio", "sala de jantar", "quarto"]
sala_inicial = 0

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

        if acao == "0":
            sala_atual = 0

        elif acao == "2":
            sala_atual = 2
            print("")

        elif acao == "3":
            sala_atual = 3
            print("")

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

    


