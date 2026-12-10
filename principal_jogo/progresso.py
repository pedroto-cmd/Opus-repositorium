import csv

progresso =[
    ["cômodo: ", "Estúdio ", "Sala ", "Cozinha ", "Quarto"],
    ["Visitada ", 0, 0, 0, 0],
    ["Objetos coletados", 0, 0, 0, 0],
    ["Documentos lidos", 0, 0, 0, 0],
]

finais = [
    ["final 1: ", "DESBLOQUEADO! dados: morrer para bala perdida.", "vezes que conseguiu: ", 0 ],
    ["final 2: ", "DESBLOQUEADO! dados: sair casa após queimar os quadros. ", "vezes que conseguiu: ", 0],
    ["final 3: ", "DESBLOQUEADO! Dados: juntar os 3 itens sagrados e libertar a si e a seu pai", "vezes que conseguiu: ", 0]
]

#main.py: finais[0][3] += 1
if finais[0][3] > 0:
    print(finais[0][3])
else:
    print("há mais finais a serem desbloqueados...!")


if finais[1][3] > 0:
    print(finais[1][3])
else:
    print("há mais finais a serem desbloqueados...!")


if finais[2][3] > 0:
    print(finais[2][3])
else:
    print("há mais finais a serem desbloqueados...!")


with open("progresso.csv", "w", newline="", encoding="utf-8") as arquivo:

    escritor = csv.writer(arquivo)
    escritor.writerows(progresso)


with open("dados/finais.csv", "w", newline="", encoding="utf-8") as arquivo:

    escrito = csv.writer(arquivo)
    escrito.writerows(finais)

#divisao#

def mostrar_progresso():
    with open("progresso.csv", "r", newline="", encoding="utf-8") as arquivo:

        leitor = csv.reader(arquivo)
        progresso = list(leitor)


        #com IA (ajudou para proporções corretas da matriz):
    print("=" * 91)
    print("                                     PROGRESSO DA INVESTIGAÇÃO")
    print("=" * 91)

    print(f"{progresso[0][0]:<25} | {progresso[0][1]:^12} | {progresso[0][2]:^12} | {progresso[0][3]:^12} | {progresso[0][4]:^12}")

    print("-" * 91)

    for linha in progresso[1:]:

        print(f"{linha[0]:<25} | {linha[1]:^12} | {linha[2]:^12} | {linha[3]:^12} | {linha[4]:^12}")

    print("=" * 91)
    print()
  
mostrar_progresso()        

#divisão

def mostrar_finais():
    with open("dados/finais.csv", "r", newline="", encoding="utf-8") as arquivo:

        leitor = csv.reader(arquivo)
        progresso = list(leitor)

    print("=" * 100)
    print("                                           SEUS FINAIS:")
    print("-" * 100)
    for linha in finais:
        print(linha).replace("[]", "")
        print("-" * 100)
    print()
  
mostrar_finais()

#no jogo, o python lê os dados, transforma em listas e deixa modificar, em strings.