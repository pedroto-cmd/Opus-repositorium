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
        "descricao": "Um quadro amaldiçoado do diabo, ele le da calafrios",
    },

    1000: {    #????/
        "nome": "sofááááááá",
        "sala": "Sala de Estar",
        "descricao": "veja o que tem em cima! mas que sofá frágil...",
    },

    4: {
        "nome": "cruxifixo",
        "descricao": "Um cruxifixo divino",
        "sala": "sala de jantar",
        "coletavel": True
    },

    5: {
<<<<<<< HEAD
        "nome": "boneco",
        "descricao": "Um boneco assustador que lhe da singelos calafrios",
        "sala": "quarto",
=======
        "id": 5,
        "disponivel": True,
        "nome": "Chave de fenda",
        "descricao": "Uma chave de fenda enferrujada. talvez possa ser útil para consertar algo.",
        "sala": "Sala de Estar",
>>>>>>> 38e2da41289aceccf80dac9ba3e3332c29534c7a
        "coletavel": True
    },

    6:{
        "nome": "isqueiro",
        "descricao": "APENAS QUEIME O QUE LHE IMPEDE DE SAIR.",
<<<<<<< HEAD
        "sala": "estudio",
=======
        "sala": "Sala de estar",
        "id": 6,
        "disponivel": True,
>>>>>>> 38e2da41289aceccf80dac9ba3e3332c29534c7a
        "coletavel": True
    },

    7: {
        "nome": "arquivos",
        "descricao": "informações confidenciais? Jornal? ou um passado? Que importa... Mas talvez seja bom ler ",
        "sala": "Sala de Estar",
        "id": 7,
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
        "hora": none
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
        "descrição": "tic! tac!",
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
