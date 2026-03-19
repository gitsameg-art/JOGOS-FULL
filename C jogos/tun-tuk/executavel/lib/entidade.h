#include<stdio.h>
#include<stdlib.h>
#include<math.h> 
#include<allegro5/allegro.h>
#include"forma.h"
// #include"som.h"

// random função int
int num_aleat(int min, int max){
    return (rand()%(max-min+1))+min;
}

// var. de efeitos
float gravidade = 0.3, vento = 0, distancia_gerar = -2000;

        //player//
typedef struct{
    int vida, energia, limite_disparos;
    float velocidade;
    float rotacao;
    f_RET forma;
}JOGADOR;

// efeito
void efeitos_jogador(JOGADOR *jogador, const int DISP_W, const int DISP_H){
    if (jogador->forma.pos.y < DISP_H-jogador->forma.tam.y)jogador->forma.pos.y += 0;
    if (jogador->forma.pos.x > 0 && jogador->forma.pos.x < DISP_W-jogador->forma.tam.x)jogador->forma.pos.x += vento;
}

// mostrar jogador
void mostrar_jogador(JOGADOR *jogador){   
    al_draw_filled_rectangle(jogador->forma.pos.x, jogador->forma.pos.y, jogador->forma.pos.x+jogador->forma.tam.x, jogador->forma.pos.y+jogador->forma.tam.y, al_map_rgb(100, 100, 100));
}

void jogador_funcoes(JOGADOR *jogador,  const int DISP_W, const int DISP_H){
    // _imagem("img\\jogador\\jogador.png", jogador->rotacao, centro_ret_x(jogador->forma), centro_ret_y(jogador->forma), 1, 1);
    efeitos_jogador(jogador, DISP_W, DISP_H);
    // mostrar_jogador(jogador);
}
// entidades//
// pedra
const int max_pedra = 70;
int quant_pedras = max_pedra;

typedef struct
{
    int dureza;
    float velocidade;
    f_CIR forma;
}PEDRA;

// gerar as predas
void gerar_pedras(PEDRA *array_pedras, const int DISP_W, const int DISP_H){
    srand(time(NULL));
    for (int i=0; i<max_pedra;i++){
        PEDRA p = {num_aleat(10, 25), num_aleat(10, 25), {{num_aleat(50, DISP_W-50), num_aleat(distancia_gerar, -10)}, num_aleat(10, 25)}};
        array_pedras[i] = p;
        if ((i > 0 && i < max_pedra)&&colisao_cir(array_pedras[i-1].forma, array_pedras[i].forma)){continue;}
    }
}
// mostrar na tela as pedras
void mostrar_pedra(PEDRA *array_pedras, ALLEGRO_BITMAP *vetor_img[], int quant_img){
    for (int i = 0;i<max_pedra;i++){
        int al = num_aleat(0, quant_img);

        al_draw_filled_circle(array_pedras[i].forma.pos.x, array_pedras[i].forma.pos.y, array_pedras[i].forma.raio, al_map_rgb(30, 30, 30));
        al_draw_filled_circle(array_pedras[i].forma.pos.x-2, array_pedras[i].forma.pos.y-2, array_pedras[i].forma.raio-7, al_map_rgb(30+10, 30+10, 30+10));
        al_draw_bitmap(vetor_img[al], array_pedras[i].forma.pos.x, array_pedras[i].forma.pos.x, 0);
        // array_pedras[i].forma.pos.y+=gravidade+0.3;
    }
}
// efeito de grav. e vento
void efeito_pedras(PEDRA *array_pedras){
    for (int i = 0;i<max_pedra;i++){
        array_pedras[i].forma.pos.y+=gravidade;
    }
}

// eliminar as pedras
void eliminar_pedras(JOGADOR *jogador, f_RET *array_projeteis, PEDRA *array_pedras, int disparos, const int DISP_W, const int DISP_H){
    for (int i = 0;i<max_pedra;i++){
        for (int j = 0;j<disparos;j++){
            if (colisao_ret_cir(array_projeteis[j], array_pedras[i].forma)){array_pedras[i] = array_pedras[max_pedra];}
        }
    }
    for (int i=0;i<max_pedra;i++){
        if (array_pedras[i].forma.pos.y>DISP_H+10){
            array_pedras[i] = array_pedras[max_pedra];
        }
    }
    for (int i=0;i<max_pedra;i++){
        if (colisao_ret_cir(jogador->forma, array_pedras[i].forma)){array_pedras[i] = array_pedras[max_pedra];}
    }
}

// roda todas as funções
void pedras_funcoes(JOGADOR *jogador, f_RET *array_projeteis, PEDRA *array_pedras[], ALLEGRO_BITMAP *vetor_img, int quant_img, int disparos, const int DISP_W, const int DISP_H){
    mostrar_pedra(array_pedras, vetor_img, quant_img);
    efeito_pedras(array_pedras);
    eliminar_pedras(jogador, array_projeteis, array_pedras, disparos, DISP_W, DISP_H);
}

// entidade bagulho
int max_distroco = 70;
typedef struct{
    int vida;
    float velocidade;
    float rotacao;
    f_RET forma;
}DISTROCO;

// gerará as distroços
void gerar_distroco(DISTROCO *array_distroco, const int DISP_W, const int DISP_H){
    srand(time(NULL));
    for (int i=0; i<max_distroco;i++){
        f_RET d = {{num_aleat(50, DISP_W-50), num_aleat(distancia_gerar, -10)}, {num_aleat(20, 50), num_aleat(20, 50)}};
        array_distroco[i].forma = d;
        if ((i > 0 && i < max_pedra)&&colisao_ret(array_distroco[i-1].forma, array_distroco[i].forma)){continue;}
    }
}

// direção dos distroços
void direcao_do_jogador(JOGADOR jogador, DISTROCO *array_distroco, float velocidade){
    for (int i=0;i<max_distroco;i++){
        array_distroco[i].rotacao =  rotacao_obj(array_distroco[i].forma, jogador.forma);
        array_distroco[i].velocidade = velocidade;
    }
}

// mover distroços
void mover_em_direcao(DISTROCO *array_distroco){
    for (int i=0;i<max_distroco;i++){
        array_distroco[i].forma.pos.x += array_distroco[i].rotacao * array_distroco[i].velocidade;
        array_distroco[i].forma.pos.y += array_distroco[i].rotacao * array_distroco[i].velocidade;
    }
}

// efeitos
void efeitos_distroco(DISTROCO *array_distroco){
    for (int i=0;i<max_distroco;i++){
        array_distroco[i].forma.pos.y += gravidade;
        array_distroco[i].forma.pos.x += vento;
    }
}

// eliminar as distroços
void eliminar_distroco(JOGADOR *jogador, f_RET *array_projeteis, DISTROCO *array_distroco, int disparos, const int DISP_W, const int DISP_H){
    for (int i = 0;i<max_distroco;i++){
        for (int j = 0;j<disparos;j++){
            if (colisao_ret(array_projeteis[j], array_distroco[i].forma)){array_distroco[i] = array_distroco[max_distroco];}
        }
    }
    for (int i=0;i<max_distroco;i++){
        if (array_distroco[i].forma.pos.y>DISP_H+10){
            array_distroco[i] = array_distroco[max_distroco];
        }
    }
    for (int i=0;i<max_distroco;i++){
        if (colisao_ret(jogador->forma, array_distroco[i].forma)){array_distroco[i] = array_distroco[max_distroco];}
    }
}

// mostrar distroços na tela
void mostrar_distroco(DISTROCO *array_distroco){
    // const char *img ="img\\pedras\\pedra1.png"; 
    for (int i = 0;i<max_distroco;i++){
        al_draw_filled_rectangle(array_distroco[i].forma.pos.x, array_distroco[i].forma.pos.y, array_distroco[i].forma.pos.x+array_distroco[i].forma.tam.x, array_distroco[i].forma.pos.y+array_distroco[i].forma.tam.y, al_map_rgb(60, 70, 30));
        al_draw_filled_rectangle(array_distroco[i].forma.pos.x-2, array_distroco[i].forma.pos.y, array_distroco[i].forma.pos.x+array_distroco[i].forma.tam.x-4, array_distroco[i].forma.pos.y+array_distroco[i].forma.tam.y-4, al_map_rgb(60+20, 70+20, 30+20));
        // _imagem(img, 0, centro_ret_x(array_distroco[i].forma), centro_ret_x(array_distroco[i].forma), 1, 1);
    }    
}

// roda todas as funções
void distrocos_funcoes(JOGADOR *jogador, f_RET *array_projeteis, DISTROCO *array_distrocos, int disparos, const int DISP_W, const int DISP_H){
    mostrar_distroco(array_distrocos);
    efeitos_distroco(array_distrocos);
    eliminar_distroco(jogador, array_projeteis, array_distrocos, disparos, DISP_W, DISP_H);
}

        // inimigo
typedef struct
{
    int vida;
    float rotacao;
}navinha;


// dano no player
void jogador_dano(ALLEGRO_SAMPLE_INSTANCE *inst_ef, JOGADOR *jogador, PEDRA *array_pedras, DISTROCO *array_distroco){
    if (jogador->vida > 0){
        for (int i = 0;i<max_pedra;i++){
            if(colisao_ret_cir(jogador->forma, array_pedras[i].forma)){
                // al_stop_sample_instance(inst_ef);
                efeito(inst_ef, 0.5);
                jogador->vida -= 1;
            }
        }
        for (int i = 0;i<max_distroco;i++){
            if(colisao_ret(jogador->forma, array_distroco[i].forma)){
                // al_stop_sample_instance(inst_ef);
                jogador->vida -= 1;
            }
        }
    }
}