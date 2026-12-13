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
        }

    }

    return objetos


# o dicionário que o jogo usa (criado uma vez). Para recomeçar o jogo: objetos.objetos = objetos.objets()
objetos = objets()