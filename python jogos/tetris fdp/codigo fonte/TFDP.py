from pygame import *
import pygame as pg

from time import *
from data.GERAL_BIBI.tela_conf import *
from data.GERAL_BIBI.grade import *
from data.GERAL_BIBI.bloco import *
from data.GERAL_BIBI.jogo import JOGO
from data.GERAL_BIBI.interface import *
from data.GERAL_BIBI.sabotagem import *
    
       
init()

roda_janela = True
janela = CONF_TELA((700,700),"TFDP")

atualizacao_jogo = pg.USEREVENT
pg.time.set_timer(atualizacao_jogo, 330-(50*JOGO().player.nivel))

bt = BOTAO_SIMPLES()
tt = ICON_PODERES()
tempinho = TEMPO_PROPRIO()
jogo = JOGO()
mm = SOM

num = 80
numero_maximo = 0

fonte = font.SysFont(None, 24)
mm().musica_loop(0, 0.4)

while roda_janela:
    
    for event in pg.event.get():
        if event.type == QUIT:
            roda_janela = False
            
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_LEFT or event.key == pg.K_a and jogo.fim_de_jogo == False and jogo.pausar == True:
                jogo.movimenta_esquerda()
            if event.key == pg.K_RIGHT or event.key == pg.K_d and jogo.fim_de_jogo == False and jogo.pausar == True:
                jogo.movimenta_direita()
            if event.key == pg.K_DOWN or event.key == pg.K_s and jogo.fim_de_jogo == False and jogo.pausar == True:
                jogo.movimenta_baixo()
            if event.key == pg.K_UP or event.key == pg.K_w and jogo.fim_de_jogo == False and jogo.pausar == True:
                jogo.rotacao()
            
            if event.key == pg.K_KP_1 and jogo.fim_de_jogo == False and jogo.pausar == True:
                PODERES().ativa_poder(jogo.grade, jogo.player, 0)
            if event.key == pg.K_KP_2 and jogo.fim_de_jogo == False and jogo.pausar == True:
                PODERES().ativa_poder(jogo.grade, jogo.player, 1)
            if event.key == pg.K_KP_3 and jogo.fim_de_jogo == False and jogo.pausar == True:
                PODERES().ativa_poder(jogo.grade, jogo.player, 2)
            if event.key == pg.K_KP_4 and jogo.fim_de_jogo == False and jogo.pausar == True:
                PODERES().ativa_poder(jogo.grade, jogo.player, 3)

            # if event.key == pg.K_z:
            #     jogo.player.nivel += 1

            # TRAPACA()._codigo += event.unicode
                    
            # if event.key == pg.K_1:
            #     # PODERES().tipo_do_poder(jogo.grade, jogo.player, 3)
            #     SABOTAGEM().sabotagem(jogo.grade, jogo.player, 0)
            # if event.key == pg.K_2:
            #     # PODERES().tipo_do_poder(jogo.grade, jogo.player, 3)
            #     SABOTAGEM().sabotagem(jogo.grade, jogo.player, 1)
            # if event.key == pg.K_3:
            #     # PODERES().tipo_do_poder(jogo.grade, jogo.player, 3)
            #     SABOTAGEM().sabotagem(jogo.grade, jogo.player, 2)
            # if event.key == pg.K_4:
            #     # PODERES().tipo_do_poder(jogo.grade, jogo.player, 3)
            #     SABOTAGEM().sabotagem(jogo.grade, jogo.player, 3)
                              
        if key.get_pressed()[K_SPACE] and jogo.fim_de_jogo == False and jogo.pausar == True:
            jogo.movimenta_baixo()
        
        if event.type == atualizacao_jogo and jogo.fim_de_jogo == False and jogo.pausar == True:
            jogo.movimenta_baixo()

    numero_maximo = ((2+num)-(num*jogo.player.nivel))
    
    janela.tela.fill((0,0,20))

    match(jogo.cenas):
        case 0:
            jogo.tela_de_menu(janela.tela, jogo)
        case 1:
            jogo.tela_carregar_musica(janela.tela, jogo, tempinho.seg(1))
        case 2:
            jogo.tela_desenha(janela.tela, jogo, tempinho.seg2(numero_maximo))
            if numero_maximo <= 2:
                numero_maximo = 2
            if jogo.player.nivel >= 7:
                numero_maximo = 1
            if tempinho.seg2(numero_maximo):
                SABOTAGEM().sabotagem(jogo.grade, jogo.player, random.randrange(0, 3))    
    
    # a = fonte.render(TRAPACA()._codigo, True, (200, 200, 200))
    # janela.tela.blit(a, (10, 10))
    
    #print(jogo.cenas)
    display.update()
    display.flip()