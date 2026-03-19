#include<stdio.h>
#include<stdlib.h>
#include<math.h>
#include<allegro5/allegro_primitives.h>
#include"ataque.h"
// #include".h"

// mostrar quantidade de disparos
void mostrar_quant_disparos(JOGADOR jogador, int x, int y, int w, int h, int largura){
    al_draw_filled_rectangle(x-4, y+4, (x+w*jogador.limite_disparos), (y-h)-4, al_map_rgb(100, 100, 100));
    for (int i=0;i<disparos;i++){
        al_draw_filled_rectangle(x+w*i, y, (x+w*i)+w-largura, y-h, al_map_rgb(0, 100, 0));
    }
}

// mostrar vidas
void mostrar_quant_jogador(JOGADOR jogador, int x, int y){
    for (int i= 0;i<jogador.vida;i++){
        // al_draw_filled_rectangle(x+w*i, y, (x+20*i)+w-5, y+h, al_map_rgb(100, 100, 100));
        ALLEGRO_BITMAP *img = al_load_bitmap("img\\jogador\\jogador_vida.png");
        al_draw_bitmap(img, x+(al_get_bitmap_width(img)*i)-10, y, 0);
    }
}
