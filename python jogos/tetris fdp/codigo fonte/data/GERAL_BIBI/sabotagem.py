import random
import pygame as pg
import time
from data.GERAL_BIBI.funcoes import *

class SABOTAGEM:
    def __init__(self):
        self.numeros_aleatorios = 0
        self.numeros_escolhido = 0
        
    #tira bloco
    def tirar_bloco(self, obj_grade, obj_player):
        for nivel in range(obj_player.nivel):
            for repeti in range(random.randrange(2, 15)):
                obj_grade.grade[random.randrange(0, obj_grade.linhas)][random.randrange(0, obj_grade.colunas)] = 0
    
    #blocos caveiras
    def transformar_blocos(self, obj_grade, obj_player):
        for nivel in range(obj_player.nivel):
            bloco = [random.randrange(0, obj_grade.linhas), random.randrange(0, obj_grade.colunas)]
            if obj_grade.grade[bloco[0]][bloco[1]] > 0:
                for repeti in range(random.randrange(5, 10)):
                    obj_grade.grade[bloco[0]][bloco[1]] = 11
    
    #blocos de pedras      
    def transformar_blocos_da_grade_em_pedra(self, obj_grade):
        for linha in range(obj_grade.linhas):
            for coluna in range(obj_grade.colunas):
                if obj_grade.grade[linha][coluna] > 0 and obj_grade.grade[linha][coluna] < 12:
                    obj_grade.grade[linha][coluna] = 12
    
    #rodar a grade
    def rodar_grade(self, obj_grade, obj_player):
        for rodar in range(random.randrange(1, obj_player.nivel+3)):
            for linha in range(obj_grade.linhas):
                for coluna in range(obj_grade.colunas):
                    if obj_grade.grade[linha][coluna] == 0:
                        obj_grade.grade[linha][coluna] = obj_grade.grade[linha][coluna-1]
                        obj_grade.grade[linha][coluna-1] = 0
    
    #para escolher a sabotagem                
    def sabotagem(self, obj_grade, obj_player, num):
        match(num):
            case 0:
                self.transformar_blocos_da_grade_em_pedra(obj_grade)
            case 1:
                self.transformar_blocos(obj_grade, obj_player)
            case 2:
                self.tirar_bloco(obj_grade, obj_player)
            case 3:
                self.rodar_grade(obj_grade, obj_player)
            case _:
                pass
                
    def lista_sabotagem(self, obj_grade, obj_player, num):
        lista_de_sabotagem = [
            self.tirar_bloco(obj_grade, obj_player), self.transformar_blocos(obj_grade, obj_player),
            self.transformar_blocos_da_grade_em_pedra(obj_grade), self.rodar_grade(obj_grade, obj_player)
            ]
        
        return lista_de_sabotagem[num]
    
    ''' def ativar_sabotagem(self, obj_grade, obj_tempo, segundo):
        num_aleatorio = 0
        if obj_tempo.seg(segundo):
            num_passado = num_aleatorio
            num_aleatorio = random.randrange(0, 3)
            if num_aleatorio != num_passado:
                self.sabotagem(obj_grade, num_aleatorio)
                print(f'num_aleatorio: {num_aleatorio} num_passado: {num_passado})'''
        
        