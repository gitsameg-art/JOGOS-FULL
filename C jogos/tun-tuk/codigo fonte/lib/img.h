#include<stdio.h>
#include<stdlib.h>
#include<allegro5/allegro.h>
#include<allegro5/allegro_image.h>
#include"interface.h"

void gerar_imagem(ALLEGRO_BITMAP *imagem, float angulo, int x, int y, int w, int h){
    int xx = x+((al_get_bitmap_width(imagem)/12));
    int yy = y+((al_get_bitmap_height(imagem)/12));
    // al_draw_bitmap(imagem, x, y, 0);
    // al_draw_rotated_bitmap(imagem)
    al_draw_scaled_rotated_bitmap(imagem, 14, 14, xx-2, yy, w, h, (angulo*(ALLEGRO_PI/180)), 0);
}

void _imagem(bool *done, const char *arquivo_imagem, float angulo, int x, int y, int w, int h){
    ALLEGRO_BITMAP *imagem = al_load_bitmap(arquivo_imagem);
    int xx = x+((al_get_bitmap_width(imagem)/12));
    int yy = y+((al_get_bitmap_height(imagem)/12));
    // al_draw_bitmap(imagem, x, y, 0);
    // al_draw_rotated_bitmap(imagem)
    al_draw_scaled_rotated_bitmap(imagem, 14, 14, xx-2, yy, w, h, (angulo*(ALLEGRO_PI/180)), 0);
    if (!done){
        al_destroy_bitmap(imagem);
    }
}