#ajuda da IA:
#dividir em partes i txt:
#txt ex: Deseka entrar na casa ou passar direto? (enter) === mancanchete de hoje: desaparecimento de um senhor...
#utiliza-se
with open("documento.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

partes = conteudo.split("===")

print(partes[0])

#minha parte da anotação: 
#da pra usar:

#suposição: no main, têm-se: deseja ler arquivo? arquivo seria 2 após o split.
def ler_doc (nomearq):
    with open(nome_arquivo, "r") as arq:
        conteudo = arq.read
        partes = conteudo.split("===")

        return print(partes[2])

lista = [2, 1]
#curso em video
import time
time.sleep(3) #vai deixar um tempo pra uma mensagem aparecer
lista.sorted() #pode ordenar coisas

import operator
operator.itemgetter(1) #vai pegar um item específico de dicionario, etc
key=operator.itemgetter()

#escrever mais um dicionáro; botar consumir [],
    


    
