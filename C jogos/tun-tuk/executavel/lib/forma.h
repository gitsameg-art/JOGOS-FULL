#include<stdio.h>
#include<stdlib.h>
#include<math.h>
#include"som.h"
        // pontos x e//
typedef struct{
    float x, y;
}PONTOS;

        // forma do retangulo//
typedef struct{
    PONTOS pos, tam;
}f_RET;

// função colisão de retangulo
bool colisao_ret(f_RET obj1, f_RET obj2){
    return (obj1.pos.x<obj2.pos.x+obj2.tam.x && obj1.pos.x+obj1.tam.x>obj2.pos.x && obj1.pos.y<obj2.pos.y+obj2.tam.x && obj1.pos.y+obj1.tam.x>obj2.pos.y);
}

// centro do retangulo
// float centro_ret(f_RET ret){
//     return ret.pos.x+(ret.tam.x/2), ret.pos.x+(ret.tam.x/2);
// }
// centro do retangulo x
float centro_ret_x(f_RET ret){
    return ret.pos.x+(ret.tam.x/2);
}
// centro do retangulo y
float centro_ret_y(f_RET ret){
    return ret.pos.y+(ret.tam.y/2);
}

// centralizar retangulo
float centralizar_ret_obj_posx(f_RET obj1, f_RET obj2){
    return centro_ret_x(obj1)-(obj2.tam.x/2);
}

float centralizar_ret_obj_posy(f_RET obj1, f_RET obj2){
    return centro_ret_y(obj1)-(obj2.tam.y/2);
}

float centralizar_ret_obj_tamx(f_RET obj1, f_RET obj2){
    return (centralizar_ret_obj_posx(obj1, obj2)+obj2.tam.x);
}

float centralizar_ret_obj_tamy(f_RET obj1, f_RET obj2){
    return (centralizar_ret_obj_posy(obj1, obj2)+obj2.tam.y);
}

        // forma do circulo//
typedef struct{
    PONTOS pos;
    float raio;
} f_CIR;

// função colisão de retangulo
bool colisao_cir(f_CIR obj_01, f_CIR obj_02){
    return ((obj_01.pos.x-obj_02.pos.x)*(obj_01.pos.x-obj_02.pos.x) + (obj_01.pos.y-obj_02.pos.y)*(obj_01.pos.y-obj_02.pos.y)<=(obj_01.raio+obj_02.raio)*(obj_01.raio+obj_02.raio));
}

// distancia entre objetos
float distancia(PONTOS p1, PONTOS p2){
    return sqrt(pow((p2.x - p1.x),2)+pow((p2.y - p1.y),2));
}

// função de colisão entre um retangulo e um circulo
bool colisao_ret_cir(f_RET ret, f_CIR cir){
    return (distancia(cir.pos, ret.pos) <= cir.raio || distancia(cir.pos, ret.tam) <= cir.raio);
}

// função de rotação por coodernada
float rotacao_cood(f_RET obj, float coodx, float coody){
    return (atan2((coody-centro_ret_y(obj)), (coodx-centro_ret_x(obj))))*180/ALLEGRO_PI;
}

// função de rotação objeto
float rotacao_obj(f_RET obj1, f_RET obj2){
    return (atan2((centro_ret_y(obj2)-centro_ret_y(obj1)), (centro_ret_x(obj2)-centro_ret_x(obj1))))*180/ALLEGRO_PI;
}