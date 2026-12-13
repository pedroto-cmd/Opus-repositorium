import csv
from pathlib import Path


PASTA_DADOS = Path(__file__).parent.parent / "dados"
CAMINHO_FINAIS = PASTA_DADOS / "finais.csv"
CAMINHO_PROGRESSO = PASTA_DADOS / "progresso.csv"

FINAIS_PADRAO = [
    ["final 1: ", "DESBLOQUEADO! dados: morrer para bala perdida.", "vezes que conseguiu: ", 0],
    ["final 2: ", "DESBLOQUEADO! dados: sair casa após queimar os quadros. ", "vezes que conseguiu: ", 0],
]

#funcao0

def criar_progresso():
    progresso = [
        ["cômodo: ", "Estúdio ", "Sala ", "Cozinha ", "Quarto"],
        ["Visitada ", 0, 0, 0, 0],
        ["Objetos coletados", 0, 0, 0, 0],
        ["Documentos lidos", 0, 0, 0, 0],
    ]
    return progresso


#funcao1 - agora recebe a matriz como parâmetro: salvar_progresso(matriz_progresso)

def salvar_progresso(progresso):
    with open(CAMINHO_PROGRESSO, "w", newline="", encoding="utf-8") as arquivo:

        escritor = csv.writer(arquivo)
        escritor.writerows(progresso)


#funcao2 - lógica: o CSV converte todos os valores pra string. evocamos a matriz pelo csv e a partir dela, ficaremos editando.
def carregar_progresso():
    with open(CAMINHO_PROGRESSO, "r", newline="", encoding="utf-8") as arquivo:

        leitor = csv.reader(arquivo)
        progresso = list(leitor)

    for linha in progresso[1:]:
        for i in range(1, len(linha)):
            linha[i] = int(linha[i])

    return progresso


def mostrar_progresso():
    progresso = carregar_progresso()

    print("=" * 91)
    print("                                     PROGRESSO DA INVESTIGAÇÃO")
    print("=" * 91)

    print(f"{progresso[0][0]:<25} | {progresso[0][1]:^12} | {progresso[0][2]:^12} | {progresso[0][3]:^12} | {progresso[0][4]:^12}")

    print("-" * 91)

    for linha in progresso[1:]:
        print(f"{linha[0]:<25} | {linha[1]:^12} | {linha[2]:^12} | {linha[3]:^12} | {linha[4]:^12}")

    print("=" * 91)
    print()
    S = input("digite S para voltar ao menu. ")
    return S

#funcao4.1 - colocar dentro da funcao sala atual de joao. objetivo: ver visitar.
def progresso_visita(progresso, sala_atual):
    sala_atual += 1
    progresso[1][sala_atual]

#funcao4.2 - colocar dentro da função coletar objeto, de paulo.
def objeto_progresso(progresso, sala_atual):
    sala_atual += 1
    progresso[2][sala_atual]

#funcao4.3 - colocar dentro da funcao de interagir com objetos para ler, como
def documentos_progresso(progresso, sala_atual):
    sala_atual += 1
    progresso[2][sala_atual]


#========== FINAIS ==========#

def ver_finais(finais):
    print("=" * 100)
    print("                                           SEUS FINAIS:")
    print("-" * 100)

    for final in finais:
        if final[3] > 0:
            print(final[0], final[1], final[2], final[3])
        else:
            print("há mais finais a serem desbloqueados...!")
        print("-" * 100)


def salvar_finais(finais):
    with open(CAMINHO_FINAIS, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(finais)


def carregar_finais():
    if not CAMINHO_FINAIS.exists() or CAMINHO_FINAIS.stat().st_size == 0:
        salvar_finais(FINAIS_PADRAO)

    with open(CAMINHO_FINAIS, "r", newline="", encoding="utf-8") as arquivo:
        return list(csv.reader(arquivo))



#divisao#


#divisão


#no jogo, o python lê os dados, transforma em listas e deixa modificar, em strings.

