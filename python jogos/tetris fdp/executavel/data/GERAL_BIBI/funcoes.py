import pygame as pg
import time

class CORES:
    cor_fundo = (20,0,20)
    verde = (0,255,0)
    verde_azulado = (56,235,165)
    roxo = (220,15,245)
    rosa = (220,15,245)
    laranja = (245,137,0)
    vermelho = (255,0,0)
    azul = (0,0,255)
    amarelo_p = (245,226,0)
    
    @classmethod        
    def cores(cls):
        return [cls.cor_fundo, cls.verde, cls.verde_azulado, cls.roxo, cls.rosa, cls.laranja, cls.vermelho, cls.azul, cls.amarelo_p]

class POSICAO:
    def __init__(self, linha, coluna):
        self.linha = linha
        self.coluna = coluna

class ANIMACAO_BLOCOS:
    def __init__(self):
        
        self.quantidades_de_repeticoes = 0
        self.frema_atual = 0
        
        self.quadros_bloco_poder = [
            pg.image.load("data\\imagem\\quadrados animados\\quadrado_poder\\quadro_0.png"),
            pg.image.load("data\\imagem\\quadrados animados\\quadrado_poder\\quadro_1.png"),
            pg.image.load("data\\imagem\\quadrados animados\\quadrado_poder\\quadro_2.png"),
            pg.image.load("data\\imagem\\quadrados animados\\quadrado_poder\\quadro_3.png"),
            pg.image.load("data\\imagem\\quadrados animados\\quadrado_poder\\quadro_4.png"),
            pg.image.load("data\\imagem\\quadrados animados\\quadrado_poder\\quadro_5.png"),
            pg.image.load("data\\imagem\\quadrados animados\\quadrado_poder\\quadro_6.png")
        ]
    
    def rodar_animacao(self, obj, velocidade):
        if self.frema_atual < len(obj)-1:
            self.frema_atual += velocidade
        else:
            self.frema_atual = 0
        
        return self.frema_atual
    
class IMAGEM_BLOCOS:
    img_bloco_vazio = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_vazio.png")
    img_quadrado_azul = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_azul.png")
    img_quadrado_verde = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_verde.png")
    img_quadrado_vermelho = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_vermelho.png")
    img_quadrado_laranja = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_laranja.png")
    img_quadrado_amarelo = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_amarelo.png")
    img_quadrado_rosa = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_rosa.png")
    img_quadrado_roxo = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_roxo.png")
    img_quadrado_poder = ANIMACAO_BLOCOS().quadros_bloco_poder[int(ANIMACAO_BLOCOS().rodar_animacao(ANIMACAO_BLOCOS().quadros_bloco_poder, .06))]
    img_quadrado_fantasma = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_fantasma.png")
    img_quadrado_arbusto = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_arbusto.png")
    img_quadrado_caveira = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_caveira.png")
    img_quadrado_pedra = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_pedra.png")
    img_quadrado_pedra_quase_lascada = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_pedra_quase_lascada.png")
    img_quadrado_pedra_lascada = pg.image.load("data\\imagem\\quadrados solidos\\quadrado_pedra_lascada.png")

    @classmethod
    def img_bloco(cls):
        return [cls.img_bloco_vazio, cls.img_quadrado_azul, cls.img_quadrado_verde, cls.img_quadrado_vermelho, cls.img_quadrado_laranja,
                cls.img_quadrado_amarelo, cls.img_quadrado_rosa, cls.img_quadrado_roxo, cls.img_quadrado_poder, cls.img_quadrado_fantasma,
                cls.img_quadrado_arbusto, cls.img_quadrado_caveira, cls.img_quadrado_pedra, cls.img_quadrado_pedra_quase_lascada, 
                cls.img_quadrado_pedra_lascada]

    def tamanho_img(self, img, x, y):
        pass
    
class TEMPO_PROPRIO:
    def __init__(self):
        self.tempo = 0
    
    def tempo_passando(self, limite, passo):
        if self.tempo <= limite:
            self.tempo += passo
        else:
            self.tempo = 0
        return int(self.tempo)
    
    def seg(self, seg:float):
        if self.tempo_passando(seg+.03, .0017) == seg:
            return True
        return False
    
    def seg2(self, seg:float):
        if self.tempo_passando(seg+.0005, .0017) == seg:
            return True
        return False

class SOM:
    def __init__(self):
        self.n = -1
        
    def escolha_musica(self):
        musica_menu = "data\\musica\\musica_menu_01.mp3"
        musica_principal = "data\\musica\\musica_principal_02.mp3"
        
        return [musica_menu, musica_principal]
    
    def unica_vez(self, num, volume = 1):
        if self.n == 1:
            self.musica_loop(num, volume)
            self.n += 1
    
    def musica_loop(self, num_musica, volume = 1, pausa = 0):
        musica = self.escolha_musica()[num_musica]

        pg.mixer.music.load(musica)
        pg.mixer.music.set_volume(volume)
        pg.mixer.music.play(-1)
    
    def escolha_som_efeitos(self):
        completa_linha = "data\\musica\\completa_linha.wav"
        fixa_bloco = "data\\musica\\fixa_bloco.wav"
        bloco = "data\\musica\\bloco.wav"
        bloco_tira_ponto = "data\\musica\\bloco_tira_ponto.wav"
        bloco_energia = "data\\musica\\inicia.wav"
        
        return[completa_linha, fixa_bloco, bloco, bloco_tira_ponto, bloco_energia]
    
    def executar_som_efeitos(self, num_som, volume = 1):
        som = pg.mixer.Sound(self.escolha_som_efeitos()[num_som])
        
        pg.mixer.Sound.set_volume(som, volume)
        pg.mixer.Sound.play(som)