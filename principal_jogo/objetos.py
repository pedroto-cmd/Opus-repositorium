#programação dos objetos pistas etc
#
# "sala"  -> cômodo onde o objeto está (igual ao nome em salas.salas)
# "local" -> lugar dentro do cômodo (sofa, relogio, cama...) — é o mesmo "local" usado na investigação
# "oculto" -> True = o jogador ainda não vê o objeto
# "so_com_oculos" -> aparece quando o jogador tem os óculos (id 21)
# "documento" -> dá para ler
#
# objets() CRIA um dicionário novo com todos os objetos.
# O jogo usa UM dicionário só, guardado em "objetos" (logo abaixo), senão
# tudo que o jogador mudasse seria perdido. Todo mundo usa objetos.objetos.

def objets():
    objetos = {

        1: {
            "nome": "Quadro do jovem, com boneco estranho no fundo",
            "descricao": "Tem um quadro de um jovem homem na cabiçeira da cama, seus olhos e sorrissos trazem uma esperança que voce sente ja ter perdido a muitos anos...",
            "sala": "quarto",
            "local": "quadrojovem",
            "coletavel": False,
            "dilacerado": False,
            "oculto": False
        },
    
        2: {
            "nome": "Quadro do velho",
            "descricao": "Um quadro de um velho corcunda, parece ser o pintor, ele tem um olhar extremamente melancolico, voce sente que é um homem que ja perdeu tudo...",
            "sala": "sala de jantar",
            "local": "quadrovelho",
            "coletavel": False,
            "queimado": False,
            "oculto": False
        },

        3: {
            "nome": "Quadro do diabo",
            "descricao": "Uma criatura de tinta, mas a tinta parece sangue, e o sangue parece lamento, voce sente um estranho calafrio so de olhar, voce quer evitar ao maximo olhar essa coisa...",
            "sala": "estudio",
            "local": "quadrodiabo",
            "coletavel": False,
            "exorcizado": False,
            "oculto": False
        },

        4: {
            "nome": "crucifixo",
            "descricao": "Uma cruz sagrada. Parece ser a única coisa pura nesta casa.",
            "sala": "estudio",
            "local": "violino_trionto",
            "coletavel": True,
            "oculto": True            # aparece quando o cubo maldito é destruído
        },

        5: {
            "nome": "boneco",
            "descricao": "Um boneco de pano de um marinheiro.",
            "sala": "sala de estar",
            "local": "relogio",
            "coletavel": True,
            "oculto": True            # aparece quando acerta a hora do relógio
        },

        6: {
            "nome": "isqueiro",
            "descricao": "Ainda tem fogo nele.",
            "sala": "estudio",
            "local": "gaveta",
            "coletavel": True,
            "oculto": True            # aparece quando a gaveta é aberta
        },

        7: {
            "nome": "sofá esbagaçado de cor vermelha",
            "descricao": "um sofá frágil, parece que vai se rasgar.",
            "sala": "sala de estar",
            "local": "sofa",
            "coletavel": False,
            "sofa aberto": False,
            "oculto": False
        },

        8: {
            "nome": "tesoura funcional",
            "descricao": "excelente para rasgar coisas.",
            "sala": "sala de jantar",
            "local": "baixo_mesa",
            "coletavel": True,
            "oculto": False
        },

        9: {
            "nome": "jornal - Titulo: O pintor Doente",
            "descricao": "O pintor famoso Lamine Beiçola morreu hoje em 1935, seu corpo foi encontrado no seu estudio, a frente de um quadro confinado em seu estudio. Uma corda envolvia seu pescoço. O artista morreu sozinho e com suspeitas de possuir esquizofrenia, segundo conhecidos, apos a morte de parentes, ele começara a dialogar com criaturas que não existem",
            "sala": "sala de estar",
            "local": "sofa",
            "coletavel": False,
            "documento": True,
            "oculto": False
        },

        10: {
            "nome": "O GRANDE RELÓGIO DE PEDESTAL",
            "descricao": "Um relogio muito antigo e luxuoso, vindo de Budapeste. ao bater levemente em sua madeira você percebe que ele é oco",
            "sala": "sala de estar",
            "local": "relogio",
            "coletavel": False,
            "oculto": False
        },

        11: {
            "nome": "parede",
            "sala": "sala de estar",
            "local": "parede",
            "explodida": False,
            "coletavel": False,
            "oculto": False
        },

        12: {
            "nome": "chave em formato de labirinto",
            "descricao": "isso é do outro lado",
            "sala": "sala de estar",
            "local": "sofa",
            "coletavel": True,
            "oculto": True            # aparece quando corta o sofá com a tesoura
        },

       13: {
            "nome": "gaveta com uma fechadura em formato de labirinto",
            "sala": "estudio",
            "local": "gaveta",
            "coletavel": False,
            "aberta": False,
            "oculto": False
        },

        14: {
            "nome": "Novril. A bula contém uma nota.",
            "descricao": "Sou o último suspiro de hoje, a última marca antes que tudo volte ao início, mas ainda não pertenço ao amanhã. Sou um único traço para pertencer ao norte absoluto, mas ao chegar, serei o menor no mostrador. O que sou?",
            "sala": "quarto",
            "local": "cama",
            "coletavel": False,
            "documento": True,
            "oculto": False
        },

        15: {
            "nome": "pote com ácido nítrico",
            "descricao": "Deve derreter coisas difíceis de abrir.",
            "sala": "quarto",
            "local": "baixo_cama",
            "coletavel": True,
            "oculto": False
        },

        16: {
            "nome": "mesa de jantar",
            "descricao": "A mesa que o pintor comia, dá até para ver marcas de mordida na mesa. Está meio mofada, mas estranhamente tem uma comida conservada. Que preste, parece que só tem uma carta.",
            "sala": "sala de jantar",
            "local": "mesa_janta",
            "coletavel": False,
            "oculto": False
        },

        17: {
            "nome": "Carta ao diabo",
            "descricao": "maldita maldição que percorre meu sangue, maldito diabo cruel, cujo amaldiçou a carne da minha carne, minha irreponsabilidade trouxe minha gloria, mas tirou minha familia, maldito seja o dia, que eu sonhei, e desisti de meus sonhos, agora. velho e corcunda, sirvo apenas para queimar!",
            "sala": "sala de jantar",
            "local": "mesa_janta",
            "coletavel": False,
            "documento": True,
            "oculto": False
        },

        18: {
            "nome": "carta ao dormir",
            "descricao": "'Tinta, tinta, tinta, demonio da tinta, pega essa criança, que tem medo que a sinta' Voce não consegue ler o resto, parece ter sido rasgada dessesperadamente...",          # TODO: escrever o texto da carta
            "sala": "quarto",
            "local": "baixo_cama",
            "coletavel": False,
            "documento": True,
            "oculto": False
        },

        19: {
            "nome": "agulha",
            "descricao": "uma agulha afiada, porém parece sagrada, voce sente ate mesmo que foi a agulha que costurou as roupas de Gabriel antes de derrubar o djabo",
            "sala": "sala de jantar",
            "local": "baixo_mesa",
            "coletavel": True,
            "oculto": True,
            "so_com_oculos": True     # só aparece com os óculos
        },

        20: {
            "nome": "carta do atêlie",
            "descricao": "Meus quadro finalmente tão vendendo! desde que eu fiz aquilo! eu me sinto sujo... mas ao mesmo tempo glorificado! ontem porem, uma carta, não! um cantigo sobre um tao de demonio da tinta apareceu embaixo da minha cama... fiquei com medo e rasguei o mais rapido possivel!",          # TODO: escrever o texto da carta
            "sala": "estudio",
            "local": "mesa_estudio",
            "coletavel": False,
            "documento": True,
            "oculto": False
        },

        21: {
            "nome": "óculos da realidade invertida",
            "descricao": "Permite ver aquilo que o mortal não deveria ver.",
            "sala": "estudio",
            "local": "gaveta",
            "coletavel": True,
            "oculto": True            # aparece quando a gaveta é aberta
        },

        22: {
            "nome": "Cubo Maldito",
            "descricao": "Um cubo com olhos humanos que se mexem.",
            "sala": "estudio",
            "local": "violino_trionto",
            "coletavel": False,
            "destruido": False,
            "oculto": True,
            "so_com_oculos": True     # só aparece com os óculos
        },

        23: {
            "nome": "ponteiro do relógio, é claro",
            "descricao": "serve bem como ponteiro de relógio",
            "sala": "estudio",
            "local": "violino_trionto",
            "coletavel": True,
            "oculto": False,
        },

        24: {
            "nome": "glitch",
            "descricao": "APENAS TESTE O QUE É LOUCURA!  \n (e vá ao menu)",
            "oculto": True,
            "coletavel": True,
            "local": "parede"     
        },

        25: {
            "nome": "corda",
            "descricao": "",
            "oculto": True,
            "coletavel": True,
            "local": "sofa",
            "sala": "sala de estar",
            "so_com_oculos": True
        },

        26:{
            "nome": "explosivo",     #11
            "descricao": "",
            "oculto": True,
            "coletavel": True,
            "local": "parede_estudio",
            "sala": "estudio"
            
        },

        27: {
            "nome": "objeto absoluto",
            "descricao": "",
            "local": None,
            "sala": None,
        },

        28: {
            "nome": "parede_estudio",
            "descricao": "",
            "sala": "estudio",
            "local": "parede_estudio",
            "oculto": False,
            "coletavel": False
        },

        29: {
            "nome": "Carta do ventre",
            "descricao": "\n Meu filho, esse é o boneco que voce tanto amava. Faz um tempo que voce mudou, se afastou de nõs. Estou lhe mandando esse boneco para ti, eu sei como voce se trancava no quarto para brincar com ele. \n Com saudades, mamãe",
            "sala": "sala de estar",
            "oculto": False,
            "local": "relogio",
            "coletavel": True

        },

        30: {
            "nome": "item quase absoluto",
            "local": None,
            "sala": None,
            "componentes": []
        }

    }

    return objetos


# o dicionário que o jogo usa (criado uma vez). Para recomeçar o jogo: objetos.objetos = objetos.objets()
objetos = objets()