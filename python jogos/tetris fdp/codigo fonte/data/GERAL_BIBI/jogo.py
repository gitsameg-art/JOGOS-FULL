import random
import time as tm
from data.GERAL_BIBI.grade import GRADE
from data.GERAL_BIBI.bloco import *
from data.GERAL_BIBI.interface import *
from data.GERAL_BIBI.grade import *
from data.GERAL_BIBI.player import *
from data.GERAL_BIBI.sabotagem import *

class VERSAO_JOGO:
    versao:tuple[int] = None
    def __init__(self, ver:tuple[int] = (0, 0, 0)):
        self.versao:tuple[int] = ver 
        self.str_versao:str = f"{ver[0]}.{ver[1]}.{ver[2]}"

class JOGO:
    def __init__(self):
        self.grade = GRADE()
        self.bt = BOTAO()
        self.mbt = CAIXA_MOSTRAR_PECA()
        self.contador = CONTADOR_ENERGIA()
        self.mostra_p = MOSTRAR_PONTOS_NIVEL()
        self.player = PLAYER()
        self.blocos = [I_BLOCO(), J_BLOCO(), L_BLOCO(), O_BLOCO(), S_BLOCO(), T_BLOCO(), Z_BLOCO(), BLOCO_p1()]
        self.anima = ANIMACAO_BLOCOS()
        self.icon_poderes = ICON_PODERES()
        self.botao = BOTAO_IMAGEM()
        self.menuzinho = MENU()
        self.musica_efeitos = SOM()
        self.versao_jogo = VERSAO_JOGO((1, 0, 1))
        
        self.bloco_atual = self.blocos_aleatorio()
        self.proximo_bloco = self.blocos_aleatorio()
        self.mostrar_prox_bloco = self.blocos_aleatorio()
        self.cenas:int = 0
        self.fim_de_jogo = False
        self.pausar = False
        self.ca = 0
        #self.musica_efeitos.musica_loop(0, 0.4)
        
    def blocos_aleatorio(self):
        if len(self.blocos) == 0:
            self.blocos = [I_BLOCO(), J_BLOCO(), L_BLOCO(), O_BLOCO(), S_BLOCO(), T_BLOCO(), Z_BLOCO(), BLOCO_p1()]
            
        bloco = random.choice(self.blocos)
        self.blocos.remove(bloco)
        return bloco

    def aumentar_prox_nivel(self):
        self.player.prox_nivel += 10
    
    def aumentar_nivel(self):
        self.player.nivel += 1

    def aumentar_energia(self):
        self.player.energia += 1
        
    
    def movimenta_direita(self):
        self.bloco_atual.movimento(0, 1)
        if self.limite_bloco() == False or self.encaixar_bloco() == False:
            self.bloco_atual.movimento(0, -1)
            
    def movimenta_esquerda(self):
        self.bloco_atual.movimento(0, -1)
        if self.limite_bloco() == False or self.encaixar_bloco() == False:
            self.bloco_atual.movimento(0, 1)
    
    def movimenta_baixo(self):
        self.bloco_atual.movimento(1, 0)
        
        if self.limite_bloco() == False or self.encaixar_bloco() == False:
            self.bloco_atual.movimento(-1, 0)
            self.fixar_bloco()
    
    def fixar_bloco(self):
        tiles = self.bloco_atual.posicao_da_celula()
        for posicao in tiles:
            self.grade.grade[posicao.linha][posicao.coluna] = self.bloco_atual.id
        self.musica_efeitos.executar_som_efeitos(1, 0.3)
            
        self.bloco_atual = self.proximo_bloco
        self.proximo_bloco = self.blocos_aleatorio()
        
        self.player.aumentar_pontos()
        self.grade.aumentar_pontos(self.player)
        self.grade.coletar_energia(self.player)
        self.grade.bloco_caveira_tira_ponto(self.player)
        #self.grade.limpar_todas_linhas()
        
        #self.grade.bloco_pedra_lascada()
        self.grade.limpar_linha_mas_pulando_linha_com_bloco_pedra()
        PODERES().arbusto_aumentar_ponto(self.player, self.grade)
        if self.encaixar_bloco() == False:
            self.fim_de_jogo = True
            
    def encaixar_bloco(self):
        tiles = self.bloco_atual.posicao_da_celula()
        for tile in tiles:
            if self.grade.vazio(tile.linha, tile.coluna) == False:
                    return False
        return True
    
    def rotacao(self):
        self.bloco_atual.rotacao()
        if self.limite_bloco == False or self.encaixar_bloco() == False :
            self.bloco_atual.desf_rotacao()
        self.musica_efeitos.executar_som_efeitos(2, 0.1)
        
    def limite_bloco(self):
        tiles = self.bloco_atual.posicao_da_celula()
        for tile in tiles:
            if self.grade.dentro_grade(tile.linha, tile.coluna) == False:
                return False
        return True
    
    def reiniciar_contadores(self, obj):
        obj.energia = 0
        obj.nivel = 1
        obj.pontos = 0
        obj.prox_nivel = 1000
        
    def reiniciar_jogo(self):
        self.grade.reiniciar()
        self.fim_de_jogo = False
        self.pausar = True
        self.blocos = [I_BLOCO(), J_BLOCO(), L_BLOCO(), O_BLOCO(), S_BLOCO(), T_BLOCO(), Z_BLOCO(), BLOCO_p1()]
        self.bloco_atual = self.blocos_aleatorio()
        self.proximo_bloco = self.blocos_aleatorio()
        self.reiniciar_contadores(self.player)
    
    def  tela_de_menu(self, tela, jogo):
        self.menuzinho.imagem_fundo(tela, "data\\imagem\\icones interface\\fundo_menu.png")
        self.menuzinho.texto_principal(tela, 'TETRIS FDP', [('#F5F5C8'), ("red")], (100, 50),'data\\fonte\\8bitoperator_jve.ttf', 120)
        self.menuzinho.texto_segundario(tela, 'repipih production', (200, 200, 200),'data\\fonte\\8bitoperator_jve.ttf', 40)
        self.botao.render_botao_inicia_jogo(tela, "data\\imagem\\icones interface\\iniciar.png", (230,250), mouse, jogo, 1)
        self.menuzinho.texto_informativo(tela, f"Versão do jogo {self.versao_jogo.str_versao}", ('white'), (470, 620), 'data\\fonte\\8bitoperator_jve.ttf', 30)
        self.menuzinho.texto_informativo(tela, f"Versão da bib. pygame {pg.vernum}", ('white'), (390, 660), 'data\\fonte\\8bitoperator_jve.ttf', 30)
        
    def tela_carregar_musica(self, tela, jogo, tempo):
        self.menuzinho.texto_principal(tela, "carregando...", [('white'),('gray')], (10, 640), 'data\\fonte\\8bitoperator_jve.ttf', 30)
        self.musica_efeitos.musica_loop(1, 0.4) 
        if tempo:
            jogo.pausar = True
            jogo.cenas = 2
       
    def tela_desenha(self, tela, jogo, tempo):
        #self.musica_efeitos.musica_loop(1, 0.4)
        self.menuzinho.imagem_fundo(tela, "data\\imagem\\icones interface\\fundo.png")
        self.musica_efeitos.unica_vez(1, 0.4)
        self.grade.criar_celulas(tela)
        self.bloco_atual.desenha_bloco(tela, 0, 0)
        self.contador.contador(tela, self.player)
        self.mostra_p.mostra_tudo_pn(tela, self.player)
        self.mbt.fundo(tela, self.proximo_bloco)
        self.icon_poderes.tudo_iu_poderes(self.player, tela)
        self.botao.render_botao_resete(tela, "data\\imagem\\icones interface\\resete.png", (self.grade.x+(self.grade.celula*self.grade.colunas)+185, 10), mouse, jogo)
        self.botao.render_botao_pausa_o_jogo(tela, "data\\imagem\\icones interface\\pausa.png", (self.grade.x+(self.grade.celula*self.grade.colunas)+185, 75), mouse, jogo)
        #PODERES().tudo_acao_poderes(self.grade)
        #self.bt.botao_tudo(tela, (200, 100, 80, 40), pg.mouse)
        #print(self.player.prox_nivel)
        
        
        
        
        