from pygame import *

#/////JANELA/////#
class CONF_TELA:
    def __init__(self, resolucao:tuple, titulo: str):
        self.tela = display.set_mode(resolucao)
        display.set_caption(titulo)

    def icones_janela(self, imagem):
        imagem_icon = image.load(imagem)
        display.set_icon(imagem_icon)

class EFEITOS_TELA:
    pass