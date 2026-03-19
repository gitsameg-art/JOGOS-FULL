import random
import pygame as pg
import time
from data.GERAL_BIBI.funcoes import *

class PLAYER:
    def __init__(self):
        self.energia = 0
        self.pontos = 0
        self.nivel = 1
        self.prox_nivel = 1000
    
    def maximo_poder(self, num):
        if self.energia < num:
            return True
        return False

    def nao_passar_zero(self):
        if self.energia <= 0:
            return False
        return True
    
    def aumentar_pontos(self):
        if self.pontos > self.prox_nivel:
            self.nivel += 1
            
            num = random.randrange(1000, 1500)
            self.prox_nivel += self.pontos+(num*self.nivel)


class PODERES(PLAYER):
    def __init__(self):
        self.tempinho = TEMPO_PROPRIO()
        self.poderes = {
            0:{'ativo': False, 'nome': 'ouro', 'num_energia': 12, 'tecla': ['1', pg.K_KP_1], 'img': pg.image.load('data\\imagem\\icones poderes\\img_transforma_energia.png')}, 
            1:{'ativo': False, 'nome': 'fantasma', 'num_energia': 5, 'tecla': ['2', pg.K_KP_2], 'img': pg.image.load('data\\imagem\\icones poderes\\img_quadrado_fantasma.png')},
            2:{'ativo': False, 'nome': 'foia', 'num_energia': 10, 'tecla': ['3', pg.K_KP_3], 'img': pg.image.load('data\\imagem\\icones poderes\\img_arbusto.png')},
            3:{'ativo': False, 'nome': 'vento', 'num_energia': 8, 'tecla': ['4', pg.K_KP_4], 'img': pg.image.load('data\\imagem\\icones poderes\\img_empurrar_para_parede.png')},
        }
    
    def pode_usar_poder(self, icon):
        if self.poderes[icon]['ativo'] == True:
            return True
        return False

    #blocos de energias
    def trocar_bloco_de_poder(self, obj_grade):
        for linha in range(obj_grade.linhas):
            for coluna in range(obj_grade.colunas):
                if obj_grade.grade[linha][coluna] > 0 and linha > obj_grade.linhas-3:
                    obj_grade.grade[linha][coluna] = 8
    
    def colocar_bloco_fantasma(self,obj_player, obj_grade):
        for linha in range(obj_grade.linhas):
            for coluna in range(obj_grade.colunas):
                if obj_grade.grade[linha][coluna] == 0 and linha > obj_grade.linhas - 5:
                    obj_grade.grade[linha][coluna] = 9
        obj_player.pontos += random.randrange(500, 700)
    
    #trocar blocos para arbustos da sorte, que aumentam os pontos    
    '''def limpar_arbusto(self, obj_player, obj_grade):
        for linha in range(obj_grade.linhas):
            for coluna in range(obj_grade.colunas):
                if obj_grade.grade[linha][coluna] == 10:
                    obj_grade.grade[linha][coluna] = 0
                    obj_player.pontos += 50'''
    
    def arbusto_aumentar_ponto(self, obj_player, obj_grade):
        for linha in range(obj_grade.linhas):
            for coluna in range(obj_grade.colunas):
                if obj_grade.grade[linha][coluna] == 10:
                    obj_player.pontos += 10
                    
    def transformar_em_arbusto(self, obj_grade):
        for linha in range(obj_grade.linhas):
            for coluna in range(obj_grade.colunas):
                if obj_grade.grade[linha][coluna] > 0:
                    obj_grade.grade[linha][coluna] = 10
    
    #efeito que pode ser usado contra o player
    '''def vento(self, obj_grade):
        for linha in range(obj_grade.linhas):
            for coluna in range(obj_grade.colunas):
                if obj_grade.grade[linha][coluna] == 0:
                    obj_grade.grade[linha][coluna] = obj_grade.grade[linha][coluna-1]
                    obj_grade.grade[linha][coluna-1] = 0
    '''
    def vento(self, obj_grade):
        for vento in range(obj_grade.linhas):
            for linha in range(obj_grade.linhas):
                for coluna in range(obj_grade.colunas):
                    if obj_grade.grade[linha][coluna] == 0 and coluna:
                        obj_grade.grade[linha][coluna] = obj_grade.grade[linha][coluna-1]
                        obj_grade.grade[linha][coluna-1] = 0
    
    #ativação dos poderes
    def diminuir_energia(self, obj_player, num_poder):
        if obj_player.energia >= self.poderes[num_poder]['num_energia']:
            obj_player.energia -= self.poderes[num_poder]['num_energia']
            
    def tipo_do_poder(self, obj_grade, obj_player, num_poder):
        match(num_poder):
            case 0:
                self.trocar_bloco_de_poder(obj_grade)
            case 1:
                self.colocar_bloco_fantasma(obj_player, obj_grade)
            case 2:
                self.transformar_em_arbusto(obj_grade)
            case 3:
                self.vento(obj_grade)
       
        self.diminuir_energia(obj_player, num_poder)
    
    def ativa_poder(self, obj_grade, obj_player, num_poder):
        if obj_player.energia >= self.poderes[num_poder]['num_energia']:
            self.tipo_do_poder(obj_grade, obj_player, num_poder)
            
'''    def tudo_acao_poderes(self, obj_grade):
        self.limpar_parte_da_grade(obj_grade)'''
        

class TRAPACA():
    def __init__(self):
        self._codigo = ""
    
    def trapaca_ativada(self, obj_player, obj_grade, trapaca):
        match(trapaca):
            case "123poder":
                if obj_player.maximo_poder(obj_player.nivel):
                    PLAYER().nivel += 1
            case "lgt":
                for l in range(obj_grade.linhas):
                    for c in range(obj_grade.colunas):
                        obj_grade.grade[l][c] = 0