#programação dos objetos pistas etc

objetos= {
    1: {
        "nome": "Quadro_jovem",
        "sala": "quarto",
        "descricao": "Um quadro muito antigo do jovem pintor",
        "queimado": False

    },

    2: {
        "nome": "Quadro_velho",
        "sala": "Sala de Jantar",
        "descricao": "Um quadro esquisito do pintor velho",
        "dilacerado": False
    },

    3: {
        "nome": "Quadro_diabo",
        "sala": "estudio",
        "descricao": "Um quadro amaldiçoado do diabo. Ele te dá calafrios.",
    },

    1000: {    #????/
        "nome": "sofááááááá",
        "sala": "Sala de Estar",
        "descricao": "veja o que tem em cima! O dono provavelmente tinha medo de que algo afiado estivesse perto do sofá.",
    },

    4: {
        "nome": "cruxifixo",
        "descricao": "Um cruxifixo divino",
        "sala": "sala de jantar",
        "coletavel": True
    },

    5: {
        "nome": "boneco",
        "descricao": "Um boneco assustador que lhe da singelos calafrios",
        "sala": "quarto",
        "coletavel": True
    },

    6:{
        "nome": "isqueiro",
        "descricao": "APENAS QUEIME O QUE LHE IMPEDE DE SAIR.",
        "sala": "estudio",
        "coletavel": True
    },

    7: {
        "nome": "arquivos1",
        "descricao": "informações confidenciais? Jornal? ou um passado? Que importa... Mas talvez seja bom ler ",
        "sala": "Sala de Estar",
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
        "coletavel": True,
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

    15: {
        "nome": "crucifixo",
        "descricao": "afasta todos os males, até o diabo de uma gravura.",
        "sala": "Cozinha",
        "id": 15,
        "disponivel": True,
        "coletavel": True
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
