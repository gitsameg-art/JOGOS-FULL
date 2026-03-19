import pygame as pg
import random
from pygame import *
from data.GERAL_BIBI.funcoes import *

class GRADE:
    def __init__(self):
        self.x:float = 120.0
        self.y:float = 10.0
        self.colunas = 10
        self.linhas = 18
        self.celula = 30
        self.radius = 3
        self.grade = [[ 0 for j in range(self.colunas)]  for i in range(self.linhas)]
        self.cor = CORES.cores()
        self.imagem = IMAGEM_BLOCOS.img_bloco()
        
    def print_grade(self):
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                print(self.grade[linha][coluna], end = " ")
            print()

    def dentro_grade(self, linha, coluna):
        if linha >= 0 and linha < self.linhas and coluna >= 0 and coluna < self.colunas:
            return True
        return False

    def vazio(self, linha, coluna):
        if self.grade[linha][coluna] == 0:
            return True
        return False
    
    def ver_linha_completa(self, linha):
        for coluna in range(self.colunas):
            if self.grade[linha][coluna] == 0:
                return False
        return True       
    
    def coletar_energia(self, obj):
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                if self.ver_linha_completa(linha) and self.grade[linha][coluna] == 8 and obj.maximo_poder(5*obj.nivel):
                    obj.energia += 1
                    
    def aumentar_pontos(self, obj):
        for linha in range(self.linhas-1, 0, -1):
                if self.ver_linha_completa(linha):
                    obj.pontos += random.randrange(100, 200)
    
    def aumentar_proximo_nivel(self, obj):
        for linha in range(self.linhas):
            if self.ver_linha_completa(linha):
                obj.prox_nivel += 100
    
    def bloco_caveira_tira_ponto(self, obj_player):
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                if self.ver_linha_completa(linha) and self.grade[linha][coluna] == 11:
                    obj_player.pontos -= random.randrange(200, 500)
    
    def bloco_pedra_lascada(self, linha, bloco):
        for coluna in range(self.colunas):
            if self.grade[linha][coluna] == bloco:
                self.grade[linha][coluna] = bloco+1
    
    def tem_bloco_pedra(self, linha, bloco):
        for coluna in range(self.colunas):
            if self.grade[linha][coluna] == bloco:
                return True
        return False
    
    def bloco_que_nao_e_pedra(self, linha):
        for coluna in range(self.colunas):
            if self.grade[linha][coluna] <= 12:
                self.grade[linha][coluna] = 0
    
    def nao_trasforma_blocos_lascado(self, linha, bloco):
        for coluna in range(self.colunas):
            if self.grade[linha][coluna] > bloco:
                return False
        return True
                
    def limpar_linha (self, linha):
        for coluna in range(self.colunas):
            self.grade[linha][coluna] = 0
        SOM().executar_som_efeitos(0, 0.1)
    
    def linha_mover_para_baixo(self, linha, num_linhas):
        for coluna in range(self.colunas):
            self.grade[linha+num_linhas][coluna] = self.grade[linha][coluna]
            self.grade[linha][coluna] = 0
    
    def limpar_todas_linhas(self):
        completo = 0
        for linha in range(self.linhas-1, 0, -1):
            if self.ver_linha_completa(linha):
                self.limpar_linha(linha)
                completo += 1
            elif completo > 0:
                self.linha_mover_para_baixo(linha, completo)
                        
        return completo
    
    def limpar_linha_mas_pulando_linha_com_bloco_pedra(self):
        completo = 0
        for linha in range(self.linhas-1, 0, -1):
            if self.ver_linha_completa(linha):
                if self.tem_bloco_pedra(linha, 12):
                    self.bloco_pedra_lascada(linha, 12)
                    self.bloco_que_nao_e_pedra(linha)
                elif self.tem_bloco_pedra(linha, 13):
                    self.bloco_pedra_lascada(linha, 13)
                    self.bloco_que_nao_e_pedra(linha)
                else:
                    self.limpar_linha(linha)
                    completo += 1
            elif completo > 0:
                self.linha_mover_para_baixo(linha, completo)
    
    def reiniciar(self):
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                self.grade[linha][coluna] = 0
        
    def criar_celulas(self, tela):
        draw.rect(tela, (200,200,200), Rect(self.x - 5, self.y - 5, self.colunas*self.celula + 14, self.linhas*self.celula + 14))
        
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                valor_celula = self.grade[linha][coluna]
                '''
                tamanho_celula = pg.Rect(self.x+coluna*self.celula + 2, self.y+linha*self.celula + 2, self.celula - 1, self.celula - 1)
                draw.rect(tela, self.cor[valor_celula], tamanho_celula, 0, self.radius, self.radius, self.radius, self.radius, self.radius)
                '''
                
                tela.blit(self.imagem[valor_celula],(self.x+coluna*self.celula + 2, self.y+linha*self.celula + 2))
                

