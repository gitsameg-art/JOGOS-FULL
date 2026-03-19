import pygame as pg
from data.GERAL_BIBI.funcoes import *
from data.GERAL_BIBI.player import *
from data.GERAL_BIBI.grade import GRADE

'''class PONTOS:
    def __init__(self):
        self.texto = "1232334445"
        self.tamanho_letra = 40
        self.texto_pos = []
        self.texto_cor = CORES.cores()
        self.fonte = pg.font.SysFont(None, self.tamanho_letra)

        self.largura = 100+self.tamanho_letra
        self.altura = 50
        self.pos = []
        self.cor = CORES.cores()
        
    def fundo_texto(self, tela, cor, posicao:list):
        self.pos = posicao[0], posicao[1]
        f_quadrado = pg.Rect(self.pos[0], self.pos[1], self.largura, self.altura)
        pg.draw.rect(tela, self.cor[cor], f_quadrado)
        print(len(self.texto))
        
    def pontos_texto(self, tela, cor, posicao:list):
        self.texto_pos = posicao[0], posicao[1]
        txt = self.fonte.render(self.texto,True, (0,0,0))
        pos = (self.pos[0]+(self.largura/len(self.texto)), self.pos[1]+(self.altura/len(self.texto)))
        tela.blit(txt, pos)
    
    def todo_ponto(self, tela):
        self.fundo_texto(tela, 2, (400,100))
        self.pontos_texto(tela, 1, (10,10))'''

class BOTAO_SIMPLES:
    def __init__(self):
        self.tamanho = []
        self.posicao = []
        self.cor_fundo = CORES.cores()
        
        self.texto = "clicar"
        self.tamanho_fonte = 20
        self.fonte = pg.font.SysFont(None, self.tamanho_fonte)
        self.cor_texto = CORES.cores()
        self.clique = False
    
    def fundo_butao(self, tela, tamanho:tuple, posicao:tuple, cor):
        self.posicao = posicao[0], posicao[1]
        self.tamanho = tamanho[0], tamanho[1]
        
        self.fundo_quadrado = pg.Rect(self.posicao[0], self.posicao[1], self.tamanho[0], self.tamanho[1])
        pg.draw.rect(tela, cor, self.fundo_quadrado)

    def texto_botao(self, tela):
        posicao = (self.posicao[0]+10, self.posicao[1]+10)
        txt = self.fonte.render(self.texto, True, self.cor_texto[2])
        tela.blit(txt, posicao)
        
    def clique_ativado(self, pos):
        if self.fundo_quadrado.collidepoint(pos):
            print(1)
        else:
            print(0)
    
    def botao(self, tela, eventpos):
        self.fundo_butao(tela, (50, 70), (500, 40), 5)
        self.texto_botao(tela)
        self.clique_ativado()

class CONTADOR_ENERGIA:
    def __init__(self):
        self.tamanho_fundo = []
        self.posicao_fundo = []
        
        self.tamanho_energia = []
        self.cor = '#DBD90F'
        
    def fundo_contador(self, tela, obj, tam:tuple):
        self.tamanho_fundo = tam[0], tam[1]
        self.posicao_fundo = (GRADE().x-self.tamanho_fundo[0])-20, (GRADE().y-self.tamanho_fundo[0]+((GRADE().celula/(obj.nivel+2))*GRADE().linhas))-3
        #(GRADE().y+2)*(GRADE().linhas+pos[1]*(-obj.nivel))
        
        pg.draw.rect(tela, (160,160,160), (self.posicao_fundo[0], self.posicao_fundo[1], self.tamanho_fundo[0]+15, (self.tamanho_fundo[1]+(15/obj.nivel))*obj.nivel))
        pg.draw.rect(tela, (200,200,200), (self.posicao_fundo[0]-10, self.posicao_fundo[1]-10, self.tamanho_fundo[0]+20, (self.tamanho_fundo[1]+(20/obj.nivel))*obj.nivel))
        pg.draw.rect(tela, (20,20,20), (self.posicao_fundo[0], self.posicao_fundo[1], self.tamanho_fundo[0], self.tamanho_fundo[1]*obj.nivel))
    
    def energia_contada(self, tela, obj):
        for energia in range(obj.energia):
            retangulo = pg.Rect(self.posicao_fundo[0]+5, (self.posicao_fundo[1]+15*(-energia)+(self.tamanho_fundo[1]*obj.nivel))-16, self.tamanho_fundo[0]-10, 9)
            pg.draw.rect(tela, (200,200,0), retangulo)
            
    def contador(self, tela, obj):
        self.fundo_contador(tela, obj, (70, 80))
        self.energia_contada(tela, obj)

class CAIXA_MOSTRAR_PECA:
    def __init__(self):
        self.posicao = []
        self.tamanho = []
        self.num = 10
        
    def fundo(self, tela, obj):
        self.tamanho = 180, 150
        self.posicao = 2+GRADE().x+(GRADE().celula*GRADE().colunas), GRADE().y-5
        
        pg.draw.rect(tela, (200,200,200), (self.posicao[0], self.posicao[1], self.tamanho[0], self.tamanho[1]), 0, 6)
        pg.draw.rect(tela, (20,20,20), (self.posicao[0]+10, self.posicao[1]+10, self.tamanho[0]-20, self.tamanho[1]-20), 0, 10)
        
        match(obj.id):
            case 1:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0], self.posicao[1]+40)
            case 2:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0], self.posicao[1]+20)
            case 3:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0]-10, self.posicao[1]+20)
            case 4:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0], self.posicao[1]+20)
            case 5:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0], self.posicao[1]+20)
            case 6:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0], self.posicao[1]+20)
            case 7:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0]-30, self.posicao[1]+20)
            case 8:
                obj.desenha_bloco(tela, self.posicao[0]-self.tamanho[0]-50, self.posicao[1]+20)

class MOSTRAR_PONTOS_NIVEL:
    def __init__(self):
        self.posicao = []
        self.tamanho_fundo = []
        
        self.textos = []
        self.tamanho_letra = 38
        self.fonte_txt = pg.font.SysFont(None, self.tamanho_letra)
        self.cor_txt = (255, 255, 255)
        
    def fundo(self, tela):
        self.tamanho_fundo = 200, 120
        self.posicao = 3+GRADE().x+(GRADE().celula*GRADE().colunas), GRADE().y+140
        
        pg.draw.rect(tela, (200,200,200), (self.posicao[0], self.posicao[1], self.tamanho_fundo[0], self.tamanho_fundo[1]), 0, 6)
        pg.draw.rect(tela, (30,30,30), (self.posicao[0]+10, self.posicao[1]+10, self.tamanho_fundo[0]-20, self.tamanho_fundo[1]-20), 0, 10)
    
    def texto(self, tela, obj):
        self.textos = str(obj.pontos)+"PTS", "NVL "+ str(obj.nivel)

        txt = [
            self.fonte_txt.render(self.textos[0], True, self.cor_txt),
            self.fonte_txt.render(self.textos[1], True, self.cor_txt)
            ]
        
        tela.blit(txt[0], (self.posicao[0]+20, self.posicao[1]+20))
        tela.blit(txt[1], (self.posicao[0]+20, self.posicao[1]+50))
    
    '''def barrar_proximo_nivel(self, tela, obj):
        pg.draw.rect(tela, (0,255,0), (self.posicao[0]+20, self.posicao[1]+75, (obj.prox_nivel), 20), 0, 10)
        pg.draw.rect(tela, (200,200,200), (self.posicao[0]+20, self.posicao[1]+75, obj.num_prox_nivel, 20), 5, 5)'''
        
    def mostra_tudo_pn(self, tela, obj):
        self.fundo(tela)
        self.texto(tela, obj)

class BOTAO:
    def __init__(self):
        self.posicao = []
        self.tamanho = []
        self.alterar_tam= 0
        
    def ui_botao(self, tela, pos:tuple, tam:tuple, cor):
        self.posicao = pos[0], pos[1]
        self.tamanho = tam[0], tam[1]
        
        self.texto = ""
        self.tamanho_letra = 24
        self.fonte = pg.font.SysFont(None, self.tamanho_letra)
        
        self.colisao_bt = pg.Rect(pos[0]-self.alterar_tam, pos[1]-self.alterar_tam, tam[0]+self.alterar_tam*2, tam[1]+self.alterar_tam*2)
        
        pg.draw.rect(tela, cor, self.colisao_bt, 0, 2)
    
    def texto_bt(self, tela, cor, txt:str):
        self.texto = txt
        
        render_txt = self.fonte.render(txt, True, cor)
        
        tela.blit(render_txt, (self.posicao[0]+(self.tamanho[0]/(len(self.texto)-1)), self.posicao[1]+(self.tamanho[1]/3)))
    
    def clique(self, mouse):
        if self.colisao_bt.collidepoint(mouse.get_pos()) and mouse.get_pressed()[0]:
            self.clique_ati =  True
        else:
            self.clique_ati = False

    def alterar_tamanho(self, num):
        if self.clique_ati == True:
            self.alterar_tam = num
        else:
            self.alterar_tam = 0
        
    def botao_tudo(self, tela, p_t:tuple, mouse):
        self.ui_botao(tela, (p_t[0], p_t[1]), (p_t[2], p_t[3]), (200, 200, 200))
        self.texto_bt(tela, (0,0,0), "coisas")
        self.clique(mouse)
        self.alterar_tamanho(-5)

class BOTAO_IMAGEM:
    def __init__(self):
        self.tempo = TEMPO_PROPRIO()
        self.clicado:bool = True
        self.posicao = ()
        self.tamanho = ()
        
    def adicionar_imagem(self, imagem, posicao:tuple, tamanho:tuple):
        self.posicao = posicao
        self.tamanho = tamanho
        self.imagem_botao = pg.image.load(imagem)
    
    def clique_colisao(self, tela):
        self.colisao_botao = pg.Rect(self.posicao[0], self.posicao[1], self.tamanho[0], self.tamanho[1])
    
    def clicado_no_botao(self, mouse):
        pos = mouse.get_pos()
        if self.colisao_botao.collidepoint(pos[0], pos[1]) and mouse.get_pressed()[0]:
            self.clicado = True
        else:
            self.clicado = False
    
    def diminuir_imagem(self, tela):
        escala = 0
        if self.clicado:
            escala = 20
        else:
            escala = 0
        
        self.escala_imagem = pg.transform.scale(self.imagem_botao, (self.tamanho[0]-escala, self.tamanho[1]-escala))
        tela.blit(self.escala_imagem, (self.posicao[0]+(escala/2), self.posicao[1]+(escala/2)))

    def executar_acao(self, jogo):
        if self.clicado:
            jogo.reiniciar_jogo()
            jogo.fim_do_jogo = False
            time.sleep(0.1)

    def pausar_jogo(self, jogo):
        if self.clicado:
            jogo.pausar = not(jogo.pausar)
 
    def iniciar_jogo(self, jogo, num_cena):
        if self.clicado:
            jogo.cenas = num_cena
            time.sleep(0.1)
 
    def render_botao_resete(self, tela, imagem, posicao, mouse, jogo):
        self.adicionar_imagem(imagem, posicao, (60, 60))
        self.clique_colisao(tela)
        self.clicado_no_botao(mouse)
        self.executar_acao(jogo)
        self.diminuir_imagem(tela)
        #self.executar_acao(jogo)
    
    def render_botao_pausa_o_jogo(self, tela, imagem, posicao, mouse, jogo):
        self.adicionar_imagem(imagem, posicao, (60, 60))
        self.clique_colisao(tela)
        self.clicado_no_botao(mouse)
        self.pausar_jogo(jogo)
        self.diminuir_imagem(tela)
    
    def render_botao_inicia_jogo(self, tela, imagem, posicao, mouse, jogo, num_cena):
        self.adicionar_imagem(imagem, posicao, (100*2, 40*2))
        self.clique_colisao(tela)
        self.clicado_no_botao(mouse)
        self.iniciar_jogo(jogo, num_cena)
        self.diminuir_imagem(tela)
                
class ICON_PODERES:
    def __init__(self):
        self.tamanho = ()
        self.posicao = ()
        self.poderes_principais = PODERES().poderes
        
        self.poderes_segundarios = {
            0:{'ativo': True, 'num_energia': 10},
            1:{'ativo': True, 'num_energia': 10},
            2:{'ativo': True, 'num_energia': 10}
        }
        
        self.fonte_textp_icon = pg.font.SysFont(None, 40)
        
    def fundo_icon(self, tela):
        self.tamanho = 480, 130
        self.posicao = GRADE().x, GRADE().y+(GRADE().linhas*GRADE().celula)+9
        
        pg.draw.rect(tela, (220, 220, 220), ((self.posicao[0]-5)-75, self.posicao[1]-5, self.tamanho[0]+10, self.tamanho[1]+40), 0, 3)
        pg.draw.rect(tela, (120, 120, 120), ((self.posicao[0])-75, self.posicao[1], self.tamanho[0], self.tamanho[1]), 0, 5)
    
    def icon_poderes_principais(self, tela, icon):
        self.icon_tam = pg.Rect(((self.posicao[0]*(icon+1))+15)-75, self.posicao[1]+5, 90, 90)
        
        #pg.draw.rect(tela, (20, 20, 20), (self.icon_tam.x-3, self.icon_tam.y-3, 90+7, 90+7))
        #pg.draw.rect(tela, ('blue'), self.icon_tam)
        tela.blit(self.poderes_principais[icon]['img'], (((self.posicao[0]*(icon+1))+15)-75, self.posicao[1]+5))
        
    def ver_ativo(self, icon, tipo_poderes):
        if tipo_poderes[icon]['ativo'] == False:
            return True
        return False

    def poder_inativo(self, tela, icon, tipo_p):
        shape_surf = pg.Surface(pg.Rect(self.icon_tam).size, pg.SRCALPHA)
        pg.draw.rect(shape_surf, (0,0,0, 200), shape_surf.get_rect())
        if self.ver_ativo(icon, tipo_p):
            tela.blit(shape_surf, self.icon_tam)

    def numero_necessario_para_ativar_poder(self, obj, tela, icon):
        t =  str(obj.energia)+'/'+str(self.poderes_principais[icon]['num_energia'])
        
        text = self.fonte_textp_icon.render(t, True, (255, 255, 255))
        
        if self.ver_ativo(icon, self.poderes_principais):
            tela.blit(text, (self.icon_tam.x+(self.icon_tam.w/2)-20, self.icon_tam.y+(self.icon_tam.h/2)+20))
    
    def tecla_para_clicar(self, tela, icon, clique_tecla):
        pg.draw.rect(tela, (20, 20, 20), (self.icon_tam.x+(self.icon_tam.h/2)-25, self.icon_tam.y+self.icon_tam.w, 50, 30))
        
        t = self.fonte_textp_icon.render(clique_tecla[icon]['tecla'][0], True, (200, 200, 200))
        
        tela.blit(t, (self.icon_tam.x+(self.icon_tam.h/2)-8, self.icon_tam.y+self.icon_tam.w))
    
    def quando_energia_estiver_maior(self, obj_player, icon):
        if obj_player.energia < self.poderes_principais[icon]['num_energia']:
            self.poderes_principais[icon]['ativo'] = False
        else:
            self.poderes_principais[icon]['ativo'] = True
    
    def contorno(self, tela):
        pg.draw.rect(tela, (30, 30, 30), self.icon_tam, 4)
        
    def todos_icones(self, obj, tela):
        self.fundo_icon(tela)
        for icon in range(len(self.poderes_principais)):
            self.icon_poderes_principais(tela, icon)
            self.poder_inativo(tela, icon, self.poderes_principais)
            self.numero_necessario_para_ativar_poder(obj, tela, icon)
            self.tecla_para_clicar(tela, icon, self.poderes_principais)
            self.contorno(tela)
            self.quando_energia_estiver_maior(obj, icon)
            
    def fundo_icon_segundarios(self, tela):
        self.tamanho = 100, 230
        self.posicao = GRADE().x+(GRADE().celula*GRADE().colunas)+10, GRADE().y+300
        
        pg.draw.rect(tela, (200, 200, 200), (self.posicao[0]-5, self.posicao[1]-5, self.tamanho[0]+10, self.tamanho[1]+10))
        pg.draw.rect(tela, (120, 120, 120), (self.posicao[0], self.posicao[1], self.tamanho[0], self.tamanho[1]))
    
    def icon_poderes_segundarios(self, tela, icon):
        self.icon_tam = pg.Rect(self.posicao[0]+25, self.posicao[1]+(70*icon)+10, 50, 50)
        
        pg.draw.rect(tela, (50, 50, 50), (self.icon_tam.x-5, self.icon_tam.y-5, 50+10, 50+10))   
        pg.draw.rect(tela, (190, 190, 190), self.icon_tam)   
    
    def todo_icon_segundarios(self, tela):
        self.fundo_icon_segundarios(tela)
        for icon in range(len(self.poderes_segundarios)):
            self.icon_poderes_segundarios(tela, icon)
            self.poder_inativo(tela, icon, self.poderes_segundarios)
         
    def tudo_iu_poderes(self, obj, tela):
        self.todos_icones(obj, tela)

class MENU:
    def imagem_fundo(self, tela, imagem):
        imagem = pg.image.load(imagem)
        
        tela.blit(imagem, (0, 0))
        
    def texto_principal(self, tela, texto:str, cor:list[tuple, tuple], posicao:tuple, fonte = None, tamanho:int = 24):
        self.posicao_texto_principal = posicao
        self.tamanho_texto_principal = tamanho
        
        fonte_texto = pg.font.Font(fonte,tamanho)
        
        texto_ = fonte_texto.render(texto, True, cor[0])
        texto_2 = fonte_texto.render(texto, True, cor[1])
        tela.blit(texto_2, (posicao[0]+7, posicao[1]-7))
        tela.blit(texto_, posicao)
    
    def texto_segundario(self, tela, texto:str, cor:tuple, fonte = None, tamanho:int = 24):
        posicao = (self.posicao_texto_principal[0]+self.tamanho_texto_principal-(len(texto)+1), self.posicao_texto_principal[1]+self.tamanho_texto_principal-30)
        
        fonte_texto = pg.font.Font(fonte, tamanho)
        texto_ = fonte_texto.render(texto, True, cor)
        
        tela.blit(texto_, posicao)
    
    def texto_informativo(self,tela, texto:str, cor:tuple, posicao:tuple, fonte = None, tamanho = 24):

        fonte_texto = pg.font.Font(fonte,tamanho)
        
        texto_ = fonte_texto.render(texto, True, cor)
        tela.blit(texto_, posicao)
        
    def imagem_carregamento(self,tela, imagem, escala:tuple, posicao:tuple, rotacao:float):
        imagem = pg.image.load(imagem)
        imagem = pg.transform.scale(imagem, escala)
        imagem = pg.transform.rotate(imagem, rotacao)
        
        tela.blit(imagem, posicao)
