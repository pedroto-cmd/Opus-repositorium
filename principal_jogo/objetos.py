#programação dos objetos pistas etc

objetosl= {
    1: {
        "nome": "Quadro do jovem",
        "sala": "quarto",
        "descricao": "Um quadro homem, seu rosto exibe um olhar de esperança, um olhar que talvez você tenha perdido a muito tempo, o quadro parece menos profissional do que os outros, talvez tenha sido o primeiro do pintor? Você não consegue ter certeza \nAlgo lhe diz para não olhar para sua face por muito tempo...",
        "id": 1,
        "dilacerado": False

    },

    2: {
        "nome": "Quadro do velho",
        "sala": "Sala de Jantar",
        "descricao": "Um quadro de um velho destruído, seu rosto exibe um olhar de desespero, um olhar de alguém que já perdeu tudo, você não consegue nem imaginar a sensação de tal desgraça. \nO quadro parece o bastante profissional, se assemelhando com a era de ouro do pintor",
        "id": 2,
        "queimado": False
    },

    3: {
        "nome": "Quadro do diabo",
        "sala": "estudio",
        "descricao": "O quadro ao mesmo tempo que parece ser do pintor, não se assemelha a seu estilo, é como se algo o tivesse tomado enquanto ele fazia tal aberração \nVoce encontra uma pequena anotação em baixo de um dos quadros; 'livro amarelo'",
        "id": 3,
        "exorcizado": False
    },

    1000: {    
        "nome": "livro amarelo",
        "sala": "estudio",
        "descricao": "Um livro estranho, parece que ele quer ser colocado em algum lugar...",
        "id": 1000,
        "coletavel": True
    },

    4: {
        "nome": "cruxifixo",
        "descricao": "Um cruxifixo divino",
        "sala": "sala de jantar",
        "id": 4,
        "coletavel": True
    },

    5: {
        "nome": "boneco",
        "descricao": "Um boneco assustador que lhe da singelos calafrios, o pintor vivia trancado com ele em seu quarto quando mais jovem",
        "sala": "quarto",
        "id": 5,
        "coletavel": True
    },

    6:{
        "nome": "isqueiro",
        "descricao": "Algo lhe faz sentir que... talvez, queimar não seja tão ruim assim...",
        "sala": "estudio",
        "id": 6,
        "coletavel": True,
    },

    7: { #junto do isqueiro que se consegue
        "nome": "carta queimada",
        "descricao": "'Minha familia morreu hoje queimada, maldita maldição que percorre meu sangue, maldito diabo cruel, cujo amaldiçou a carne da minha carne, e as mentes do futuro, minha irreponsabilidade trouxe minha gloria, mas tirou minha familia, maldito seja o dia, que eu sonhei, e desisti de meus sonhos, agora, velho e corcunda, sirvo apenas para queimar, nas mais profundas brasas do inferno, queimar ate meus ossos se carbonizarem, e ate minha grisalha barba se tornar apenas pó'",
        "sala": "estudio",
        "id": 7,
        "disponivel": True,
        "coletavel": True,
        "lerarq1": False,
    },
    67: { #carta que fala o horario da morte do pintor
        "nome": "carta de desapego",
        "descricao": "'O pintor morreu as 21 horas e 30 minutos por suicidio, deixando uma coletania de quadr...' (o resto parece estar rasgado)",
        "sala": "quarto",
        "id": 67,
        "disponivel": True,
        "coletavel": True,
        "lerarq1": False,
    },
    77: { #carta da mãe do pintor
    "nome": "carta de apego",
    "descricao": "Meu filho, esse é o boneco que voce tanto amava. Faz um tempo que voce mudou, se afastou de sua mãe e pai, estou lhe mandando esse boneco para ti, eu sei como voce se trancava no quarto para brincar com ele, voce trancava a porta, e apos eu e seu pai entrar de novo, voce ja estava dormindo, com saudades, mamae",
    "sala": "quarto",
    "id": 77,
    "disponivel": True,
    "coletavel": True,
    "lerarq1": False,
    },
    
    666: { #carta de veneração do pintor ao djabo, encontrada na passagem secreta na sala de jantar
    "nome": "carta de veneração",
    "descricao": "Oh meu lord, meu santo caido, me traga suas graças para que eu deixe minha atual presença, corte minhas assas para eu voar, corte minha garganta para poder falar, e decepe minha mãos para poder pintar, que a cruz sagrada nunca lhe toque, que nunca lhe apeteça, que em seu sangue de enxofre eu me banhe, e em sua presença eu me perca",
    "sala": "sala de jantar",
    "id": 666,
    "disponivel": True,
    "coletavel": True,
    "lerarq1": False,
    },
    90: { #carta inicial em cima do sofááá
    "nome": "carta ao passado",
    "descricao": "O pintor famoso Lamine Beiçola morreu hoje em 1935, seu corpo foi encontrado no seu estudio, a frente de um quadro confidencial, seu pescoço estava em volto de uma corda",
    "sala": "sala de estar",
    "id": 90,
    "disponivel": True,
    "coletavel": True,
    "lerarq1": False,
    },
    8: {
        "nome": "relógio",
        "descricao": "Um relógio antigo, o ponteiro não se move, a não ser que você consiga consertá-lo.",
        "sala": "Sala de Estar",
        "id": 8,
        "disponivel": True,
        "coletavel": False,
        "consertado": False,
        "hora": None
    },

    9: {
        "nome": "ponteiro",
        "descricao": "um ponteiro",
        "sala": "Sala de Estar",
        "id": 9,
        "disponivel": True,
        "coletavel": True
    },

    10: {
        "nome": "tesoura",
        "descricao": "afiada...",
        "sala": "Sala de Estar",
        "id": 10,
        "disponivel": True,
        "coletavel": True
    },

    11: {
        "nome": "chave estranha",
        "descricao": "que formato estranho... ",
        "sala": "Sala de Estar",
        "id": 11,
        "disponivel": True,
        "coletavel": True
    },
    
    12: {
        "nome": "corda",
        "descricao": "uma corda longa e resistente.",
        "sala": "Sala de Estar",
        "id": 12,
        "disponivel": True,
        "coletavel": True
    },

    13: {
        "nome": "gaveta da Cozinha",
        "descricao": "uma fechadura diferenciada",
        "sala": "Cozinha",
        "id": 13,
        "disponivel": True,
        "coletavel": False,
        "aberta": False
    },

    14: {
        "nome": "faca",
        "descricao": "uma faca afiada.",
        "sala": "Cozinha",
        "id": 14,
        "disponivel": True,
        "coletavel": True,
        "dentro_de": 1113
    },


    16: {
        "nome": "Novril",
        "descricao": "uma droga que ajuda a não sentir dor sobre machucados intensos, porém... codeína.",
        "sala": "Banheiro",
        "id": 16,
        "disponivel": True,
        "coletavel": True
    },

#objetos criados:

    98: {
        "nome": "relogio com ponteiro",
        "descrição": "da até para mudar a hora!",
        "sala": "Sala de Estar",
        "coletavel": False
        },

    1113: {
        "nome": "gaveta da cozinha aberta",
        "descrição": "o interior da gaveta é estranho",
        "sala": "Cozinha",
        "coletavel": False
    },
}


regras_interação = {
    (9, 8): {
        "resultado": "Você colocou o ponteiro no relógio e ele começou a funcionar novamente!",

    },

    (11, 13): {
        "resultado": "Você usou a chave estranha na gaveta da Cozinha e ela se abriu!",
    },

    (6, 1): {
        "resultado": "Você usou o isqueiro na gravura. Agora, está a mais um passo de conseguir sair.",
    },
    
    (15, 2): {
        "resultado": "Ao apontar o crucifixo para o quadro, um arrepio percorre seu corpo, mas você parece mais seguro. Eis que o quadro se desfaz em cinzaas.",
    }
}
