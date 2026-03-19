#include<stdio.h>
#include<stdlib.h>
#include<math.h>
#include<allegro5/allegro_primitives.h>
#include"entidade.h"

// var.
int disparos = 0;
float direcao_x = 0, direcao_y = 0, velocidade = 15;

// disparos
void atirar(f_RET *array_projeteis, f_RET projetio){
    array_projeteis[disparos] = projetio;
    disparos--;
}

// recarregar
void regarregar(JOGADOR *jogador){
    if (disparos < 0){disparos = jogador->limite_disparos-1;}
}

// direção dos disparos
void direcao_projeteis(f_RET *array_projeteis, JOGADOR jogador, const float rotacao){
    for (int i = 0; i<jogador.limite_disparos; i++){
        direcao_x = cos(rotacao * (ALLEGRO_PI/180));
        direcao_y = sin(rotacao * (ALLEGRO_PI/180));
    }
}

// mover balas
void mover_projeteis(f_RET *array_projeteis, JOGADOR jogador){
    for (int i = 0; i<jogador.limite_disparos; i++){
        array_projeteis[i].pos.x+= direcao_x*velocidade;
        array_projeteis[i].pos.y+= direcao_y*velocidade;
    }
}

//mostrar quando jogador atirar
void mostrar_projeteis(f_RET *array_projeteis, JOGADOR jogador){
    for (int i = 0; i<jogador.limite_disparos; i++){
        al_draw_filled_rectangle(array_projeteis[i].pos.x, array_projeteis[i].pos.y, array_projeteis[i].pos.x+array_projeteis[i].tam.x, array_projeteis[i].pos.y+array_projeteis[i].tam.x, al_map_rgb(100, 0, 0));
    }
}

// bala chegou no limite da tela
void limite_bala(f_RET *array_projeteis, JOGADOR jogador, const int DISP_W, const int DISP_H){
        for (int i=0;i<jogador.limite_disparos; i++){
            if (array_projeteis[i].pos.x < 0 || array_projeteis[i].pos.x > DISP_W-array_projeteis[i].tam.x || array_projeteis[i].pos.y < 0 || array_projeteis[i].pos.y > DISP_H-array_projeteis[i].tam.y)
                array_projeteis[i] = array_projeteis[jogador.limite_disparos+1];
                // printf("sumiu\n");
        }
}

// destruir balas
void destruir_balas(JOGADOR jogador, f_RET *array_projeteis, PEDRA *array_pedras, DISTROCO *array_distrocos){
    for (int i=0;i<max_pedra;i++){
        for (int j=0;j<disparos;j++){
            if (colisao_ret_cir(array_projeteis[j], array_pedras[i].forma)){
                array_projeteis[j] = array_projeteis[jogador.limite_disparos+1];
            }
        }
    }
    for (int i=0;i<max_distroco;i++){
        for (int j=0;j<disparos;j++){
            if (colisao_ret(array_projeteis[j], array_distrocos[i].forma)){
                array_projeteis[j] = array_projeteis[jogador.limite_disparos+1];
            }
        }
    }
}
void balas_funcoes(JOGADOR *jogador, f_RET *array_projeteis, PEDRA *array_pedras, DISTROCO *array_distroco, const int DISP_W, const int DISP_H){
        limite_bala(array_projeteis, *jogador, DISP_W, DISP_H);
        destruir_balas(*jogador, array_projeteis, array_pedras, array_distroco);
        mover_projeteis(array_projeteis, *jogador);
        direcao_projeteis(array_projeteis, *jogador, jogador->rotacao);
        mostrar_projeteis(array_projeteis, *jogador);
}
// entidade tiro
