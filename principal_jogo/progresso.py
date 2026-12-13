import csv
from pathlib import Path


PASTA_DADOS = Path(__file__).parent.parent / "dados"
CAMINHO_FINAIS = PASTA_DADOS / "finais.csv"
CAMINHO_PROGRESSO = PASTA_DADOS / "progresso.csv"

# posição 0 = bala perdida | 1 = final bom | 2, 3 e 4 = mortes pelos quadros (jovem, velho, diabo)
# O quadro.py usa os índices 2, 3 e 4, então a lista PRECISA ter 5 finais.
FINAIS_PADRAO = [
    ["final 1: ", "DESBLOQUEADO! dados: morrer para bala perdida.", "vezes que conseguiu: ", 0],
    ["final 2: ", "DESBLOQUEADO! dados: sair casa após queimar os quadros. ", "vezes que conseguiu: ", 0],
    ["final 3: ", "DESBLOQUEADO! dados: ser consumido pelo quadro do jovem.", "vezes que conseguiu: ", 0],
    ["final 4: ", "DESBLOQUEADO! dados: ser consumido pelo quadro do velho.", "vezes que conseguiu: ", 0],
    ["final 5: ", "DESBLOQUEADO! dados: ser consumido pelo quadro do diabo.", "vezes que conseguiu: ", 0],
]

#funcao0

def criar_progresso():
    # mesma ordem de salas.salas
    progresso = [
        ["cômodo: ", "Sala de estar ", "Estúdio ", "Sala de jantar ", "Quarto"],
        ["Visitada ", 0, 0, 0, 0],
        ["Objetos coletados", 0, 0, 0, 0],
        ["Documentos lidos", 0, 0, 0, 0],
    ]
    return progresso


# a matriz da partida atual. Os outros arquivos usam progresso.matriz_progresso
matriz_progresso = criar_progresso()

# ids dos documentos que já foram lidos (para um documento contar só uma vez)
documentos_lidos = []


#funcao1 - recebe a matriz como parâmetro: salvar_progresso(matriz_progresso)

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

    print(f"{progresso[0][0]:<20} | {progresso[0][1]:^14} | {progresso[0][2]:^14} | {progresso[0][3]:^14} | {progresso[0][4]:^14}")

    print("-" * 91)

    for linha in progresso[1:]:
        print(f"{linha[0]:<20} | {linha[1]:^14} | {linha[2]:^14} | {linha[3]:^14} | {linha[4]:^14}")

    print("=" * 91)
    print()
    S = input("aperte ENTER para voltar ao menu. ")
    return S

#funcao4.1 - visitar cômodo. sala_atual é o número da sala (0 a 3), por isso o +1 (a coluna 0 é o título)
def progresso_visita(progresso, sala_atual):
    sala_atual += 1
    progresso[1][sala_atual] = 1
    salvar_progresso(progresso)

#funcao4.2 - coletar objeto (chamada dentro de pegar_objeto)
def objeto_progresso(progresso, sala_atual):
    sala_atual += 1
    progresso[2][sala_atual] += 1
    salvar_progresso(progresso)

#funcao4.3 - ler documento. Cada documento só conta uma vez.
def documentos_progresso(progresso, sala_atual, id_documento):
    if id_documento in documentos_lidos:
        return
    documentos_lidos.append(id_documento)
    sala_atual += 1
    progresso[3][sala_atual] += 1
    salvar_progresso(progresso)


#========== FINAIS ==========#

def ver_finais(finais):
    print("=" * 100)
    print("                                           SEUS FINAIS:")
    print("-" * 100)

    for final in finais:
        if int(final[3]) > 0:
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
        finais = list(csv.reader(arquivo))

    # se o CSV antigo tinha só 2 finais, completa até 5 sem perder os que já foram desbloqueados
    while len(finais) < len(FINAIS_PADRAO):
        finais.append(list(FINAIS_PADRAO[len(finais)]))
    salvar_finais(finais)

    return finais