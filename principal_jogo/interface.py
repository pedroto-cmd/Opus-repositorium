def interface():

    import pygame
    from pathlib import Path

    pastainterface = Path(__file__).parent.parent / "dados"
    imagenspasta = pastainterface / "imgs"
    saladeestarimg = imagenspasta / "sala_de_estar.png"
    saladejantarimg = imagenspasta / "sala_de_jantar.png"

    pygame.init()

    tamanhodatela = (1280, 720)
    tela = pygame.display.set_mode(tamanhodatela)
    pygame.display.set_caption("Opus")

    
    portela = (000, 000, 000)


    tela.fill(portela)

    jogoON = True

    while jogoON:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                jogoON = False
                pygame.quit()