#include<stdio.h>
#include<stdlib.h>
#include<allegro5/allegro_primitives.h>
#include<allegro5/color.h>
#include"img.h"

bool gerar = true;
f_RET es_pos_tam[50];

// fundo ceu noturno
void fundo_ceu(const int DISP_W, const int DISP_H){
    for (int i = 0;i<256;i++){
        al_draw_filled_rectangle(0, 2*i, DISP_W, DISP_H+(1*i), al_map_rgb(0, 0, i));
    }
}

void fundo_mar(const int DISP_W, const int DISP_H){
    for (int i = 0;i<256;i++){
        al_draw_filled_rectangle(0, 2*i, DISP_W, DISP_H+(1*i), al_map_rgb((255-i), (120-i), i));
    }
}

// gerará as estrelas
void gerar_es_pos_tam(const int DISP_W, const int DISP_H){
    int x, y, w, h;
    for (int i = 0;i<(sizeof(es_pos_tam)/sizeof(*es_pos_tam));i++){
        w = num_aleat(2, 5); h = num_aleat(2, 5);
        x = num_aleat(0+w, DISP_W-w); y = num_aleat(0+h, DISP_W-h);
        f_RET pt = {{x, y}, {x+w,y+h}};
        es_pos_tam[i] = pt;
    }
}

// mostrar as estrelas
void fundo_estrelas(){
    int a = 255;
    for (int i = 0;i<(sizeof(es_pos_tam)/sizeof(*es_pos_tam));i++){
        al_draw_filled_rectangle(es_pos_tam[i].pos.x, es_pos_tam[i].pos.y, es_pos_tam[i].tam.x, es_pos_tam[i].tam.y, al_map_rgba(255, 255, 255, a));
        for (int i = 0;i<255;i++){
            a--;
        }
    }
}

// todas as funções de fundo
void fundo_funcoes(const int DISP_W, const int DISP_H){
    fundo_ceu(DISP_W, DISP_H);
    fundo_estrelas();
}