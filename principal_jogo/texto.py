# Textos da história usados pelo main.py.
# Antes ficavam no requirements.txt e eram buscados por número (partes[5]...), o que mostrava o texto errado.
# Agora cada texto tem um NOME.

INTRO = """Uma casa abandonada, mas algo te chama a entrar nela. A mansão do pintor, o seu antigo familiar, o responsável pela praga de sua vida, e pela praga de sua irmã, o responsável por tudo que sua descendência teve que sofrer."""

DIA_2 = """puuuxa mas que c- ca- casa abandonada bonita, me faz até gaguejar, e é a mesma de ontem..."""

DIA_3 = """MEU DEUS, ACHO QUE PERDI MINHA IMPRESSORA EPSON SMART ALI DENTRO, MESMO SEM TER NEM ENTRADO!!!!! PRECISO ENTRAR."""

FINAL_BALA = """PARABENS, você morreu por uma bala perdida!
Explicação: um tiroteio começou. Você não entrou na casa e morreu por uma bala perdida. Espero que se orgulhe disso."""

NOSTALGIA = """e de repente... Voce sente uma estranha nostalgia, como se você sempre tivesse vivido neste lugar. E se lembra--

Quando criança, você ouvia seu pai, um famoso pintor, falar de uma maldição centenária e sobre todas as desgraças que O Maldito causou à seu primo. Porém, passado alguns anos estranhamente ele passou a ser igual ao que descrevia seu amigo. Deliberadamente, seu pai ficou obcecado pelas próprias artes, não deixava ninguém chegar perto delas, tinha medo de elas serem destruídas. Ele me abandonou como pai, abandonou minha irmã, a mãe, e à toda família, e desde então somos marcados apenas por pragas."""

# Texto mostrado na PRIMEIRA vez que o jogador entra em cada cômodo
SALAS = {
    "sala de estar": """1 - O COMEÇO.
=================
A casa estranha, aparentemente dividida em sala de estar, quarto, estudio e sala de jantar. a sala de estar esta extremamente suja, tem teias de aranha em todos os cantos, os sofas tem um mofo imundo e as estantes tem livros quase em decomposição, não parece haver nada alem de um jornal velho que sobreviveu ao tempo em cima de um dos sofas""",

    "estudio": """=== / O ESTUDIO / ===
Um quarto extremamente imundo, cheio de quadros cobertos por teias de aranha e tinta vencidas, na sua frente tem um quadro coberto por um lençol, o quadro lhe causa calafrios indescritiveis de puro medo quase primordial.""",

    "sala de jantar": """=== / SALA DE JANTAR / ===
Uma sala de jantar tão suja quanto o resto da casa. A mesa ainda está posta, como se o dono da casa pudesse voltar a qualquer momento.""",

    "quarto": """=== / QUARTO / ===
O quarto é sujo igual a todos os outros, a cama parece confortavel.
Tem um quadro de um jovem homem na cabiçeira da cama.""",
}

FINAL_BOM = """Voce destruiu tudo... ao voltar para a casa, olhar para a janela parece um pesadelo, o demonio ainda esta la no seu quintal, te observando, te esperando, aceitar é realmente sua escolha? Ao menos parece a melhor... deitado no sofa, a unica coisa que voce sente é... calma? voce apenas encara tranquilamente o diabo, porem ele não lhe encara de volta.
Voce conseguiu acabar com a amaldição do resto de sua descendencia, porem não acabou com a sua propria praga."""

