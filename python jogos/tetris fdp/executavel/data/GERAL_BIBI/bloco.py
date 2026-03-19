import pygame as pg
from data.GERAL_BIBI.funcoes import *
from data.GERAL_BIBI.grade import *

class BLOCO:
    def __init__(self, id):
        self.id = id
        self.celulas = {}
        self.tamanho_celula = GRADE().celula
        self.estado_rodacao = 0
        self.desv_colunas = 0
        self.desv_linhas = 0
        self.radius = 3
        self.mov_y = 0
        self.cor = CORES.cores()
        self.imagem = IMAGEM_BLOCOS.img_bloco()
        
        self.aleatorio_celula = 0
        
    def movimento(self, linha, coluna):
        self.desv_linhas += linha
        self.desv_colunas += coluna
    
    def posicao_da_celula(self):
        tiles = self.celulas[self.estado_rodacao]
        moved_tiles = []
        for posicao in tiles:
            posicao = POSICAO(posicao.linha + self.desv_linhas, posicao.coluna + self.desv_colunas)
            moved_tiles.append(posicao)
        return moved_tiles
    
    def rotacao(self):
        self.estado_rodacao += 1
        if self.estado_rodacao == len(self.celulas):
            self.estado_rodacao = 0
    
    def desf_rotacao(self):
        self.estado_rodacao -= 1
        if self.estado_rodacao == 0:
            self.estado_rodacao = len(self.celulas) - 1
            
    def desenha_bloco(self, tela, x, y):
        tiles = self.posicao_da_celula()
        for tile in tiles:
            ''' tile_quadrado = pg.Rect(x+GRADE().x+tile.coluna*self.tamanho_celula + 1, self.mov_y+y+GRADE().y+tile.linha*self.tamanho_celula + 1, self.tamanho_celula - 1, self.tamanho_celula - 1)
                pg.draw.rect(tela, self.cor[self.id], tile_quadrado, 0, self.radius, self.radius, self.radius, self.radius)
            '''
            tela.blit(self.imagem[self.id],(x+GRADE().x+tile.coluna*self.tamanho_celula + 1, self.mov_y+y+GRADE().y+tile.linha*self.tamanho_celula + 1))
    
    def gerar_energia(self):
        self.celulas[0] == 8
    
class L_BLOCO(BLOCO):
    def __init__(self):
        super().__init__(id = 1)
        self.celulas = {
            0:[POSICAO(0,2), POSICAO(1,0), POSICAO(1,1), POSICAO(1,2)],
            1:[POSICAO(0,1), POSICAO(1,1), POSICAO(2,1), POSICAO(2,2)],
            2:[POSICAO(1,0), POSICAO(1,1), POSICAO(1,2), POSICAO(2,0)],
            3:[POSICAO(0,0), POSICAO(0,1), POSICAO(1,1), POSICAO(2,1)]
        }
        
        self.movimento(0,3)

class J_BLOCO(BLOCO):
    def __init__(self):
        super().__init__(id = 2)
        self.celulas = {
            0:[POSICAO(0,0), POSICAO(1,0), POSICAO(1,1), POSICAO(1,2)],
            1:[POSICAO(0,1), POSICAO(0,2), POSICAO(1,1), POSICAO(2,1)],
            2:[POSICAO(1,0), POSICAO(1,1), POSICAO(1,2), POSICAO(2,2)],
            3:[POSICAO(0,1), POSICAO(1,1), POSICAO(2,0), POSICAO(2,1)]
        }
        self.movimento(0,3)
        self.gerar_energia()
        
        
class I_BLOCO(BLOCO):
    def __init__(self):
        super().__init__(id = 3)
        self.celulas = {
            0:[POSICAO(0,0), POSICAO(0,1), POSICAO(0,2), POSICAO(0,3)],
            1:[POSICAO(0,2), POSICAO(1,2), POSICAO(2,2), POSICAO(3,2)],
            2:[POSICAO(2,0), POSICAO(2,1), POSICAO(2,2), POSICAO(2,3)],
            3:[POSICAO(0,1), POSICAO(1,1), POSICAO(2,1), POSICAO(3,1)]
        }
        self.movimento(0,3)
        self.gerar_energia()

class S_BLOCO(BLOCO):
    def __init__(self):
        super().__init__(id = 4)
        self.celulas = {
            0:[POSICAO(0,1), POSICAO(0,2), POSICAO(1,0), POSICAO(1,1)],
            1:[POSICAO(0,1), POSICAO(1,1), POSICAO(1,2), POSICAO(2,2)],
            2:[POSICAO(1,1), POSICAO(1,2), POSICAO(2,0), POSICAO(2,1)],
            3:[POSICAO(0,0), POSICAO(1,0), POSICAO(1,1), POSICAO(2,1)]
        }
        self.movimento(0,3)
        self.gerar_energia()

class T_BLOCO(BLOCO):
    def __init__(self):
        super().__init__(id = 5)
        self.celulas = {
            0:[POSICAO(0,1), POSICAO(1,0), POSICAO(1,1), POSICAO(1,2)],
            1:[POSICAO(0,1), POSICAO(1,1), POSICAO(1,2), POSICAO(2,1)],
            2:[POSICAO(1,0), POSICAO(1,1), POSICAO(1,2), POSICAO(2,1)],
            3:[POSICAO(0,1), POSICAO(1,0), POSICAO(1,1), POSICAO(2,1)]
        }
        self.movimento(0,3)
        self.gerar_energia()
        
class Z_BLOCO(BLOCO):
    def __init__(self):
        super().__init__(id = 6)
        self.celulas = {
            0:[POSICAO(0,0), POSICAO(0,1), POSICAO(1,1), POSICAO(1,2)],
            1:[POSICAO(0,2), POSICAO(1,1), POSICAO(1,2), POSICAO(2,1)],
            2:[POSICAO(1,0), POSICAO(1,1), POSICAO(2,1), POSICAO(2,2)],
            3:[POSICAO(0,1), POSICAO(1,0), POSICAO(1,1), POSICAO(2,0)]
        }
        self.movimento(0,3)
        self.gerar_energia()
        
class O_BLOCO(BLOCO):
    def __init__(self):
        super().__init__(id = 7)
        self.celulas = {
            0:[POSICAO(0,0), POSICAO(1,0), POSICAO(0,1), POSICAO(1,1)]
        }
        self.movimento(0,4)
        self.gerar_energia()

class BLOCO_p1(BLOCO):
    def __init__(self):
        super().__init__(id = 8)
        self.celulas = {
            0:[POSICAO(0,0)]
        }
        self.movimento(0,5)
        self.gerar_energia()
        
class BLOCO_p2(BLOCO):
    def __init__(self):
        super().__init__(id = 8)
        self.celulas = {
            0:[POSICAO(0,0), POSICAO(1,0), POSICAO(2,0)],
            1:[POSICAO(0,0), POSICAO(0,1), POSICAO(0,2)]
        }
        self.movimento(0,5)
        self.gerar_energia()
        
class BLOCO_p3(BLOCO):
    def __init__(self):
        
        super().__init__(id = 8)
        self.celulas = {
            0:[POSICAO(0,1), POSICAO(1,0), POSICAO(1,1), POSICAO(1,2)],
            1:[POSICAO(0,1), POSICAO(1,1), POSICAO(1,2), POSICAO(2,1)],
            2:[POSICAO(1,0), POSICAO(1,1), POSICAO(1,2), POSICAO(2,1)],
            3:[POSICAO(0,1), POSICAO(1,0), POSICAO(1,1), POSICAO(2,1)]
        }
        self.movimento(0,5)
        self.gerar_energia()