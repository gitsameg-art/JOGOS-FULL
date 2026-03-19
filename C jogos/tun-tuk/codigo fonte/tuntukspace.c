// #include <iostream>
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <time.h>
#include <locale.h>
#include <conio.h>
#include<allegro5/allegro_image.h>
#include<allegro5/allegro.h>//biblioteca padrao do allegro
#include<allegro5/allegro_primitives.h>//biblioteca para desenhar formas na tela
#include<allegro5/allegro_font.h>//biblioteca pra escrever na tela
#include<allegro5/allegro_ttf.h>
#include<allegro5/allegro_acodec.h>
#include<allegro5/allegro_audio.h>

#include"lib/cenario.h"

const int DISP_W = 500, DISP_H = 500;

// verificar se é o sistema windowa
#ifdef _WIN32 
    #include <windows.h>
#endif
    
    
int main()
{ 
    setlocale(LC_ALL, "portuguese");

    // se for windows não abrir o terminal
    if(_WIN32){
        printf("O jogo precisa abrir um CMD para poder abrir a janela da biblioteca Allegro5.\n");
        sleep(2);
        ShowWindow(GetConsoleWindow(), SW_HIDE);
    }

    // variaveis e objeto
    JOGADOR pl={3, 100, 5, 10, 0, {{DISP_W/2, DISP_H-50}, {15, 15}}};;
    disparos = pl.limite_disparos;
    f_RET array_projeteis[pl.limite_disparos+1];
    PEDRA preda[max_pedra+1];
    DISTROCO distoco[max_distroco+1];
    gerar_es_pos_tam(DISP_W, DISP_H);
    gerar_pedras(preda, DISP_W, DISP_H);
    int menu_jogo = 0;
    gerar_distroco(distoco, DISP_W, DISP_H);
    
    ALLEGRO_EVENT event;//representa o evento atual
    bool done = false;//true quando a aplicacao for encerrada
    
    unsigned char key[ALLEGRO_KEY_MAX];//representa os inputs do teclado
    memset(key, 0, sizeof(key));//limpa o array key
    
    
    al_init();//inicializa o allegro
    
    al_init_font_addon();//inicializa o font addon do allegro (necessario pra escrever na tela)
    al_init_primitives_addon();//inicilaiza o primitives addon do allegro (necessario pra desenhar na tela)
    al_init_ttf_addon();
    al_init_image_addon();
    al_install_keyboard();//installa o teclado pro allegro
    al_install_mouse();//installa o mouse pro allegro
    
    al_install_audio();
    al_init_acodec_addon();
    al_reserve_samples(10);
    
    ALLEGRO_DISPLAY *display = al_create_display(DISP_W, DISP_H);//cria a tela
    ALLEGRO_EVENT_QUEUE *queue = al_create_event_queue();//cria a fila de eventos
    ALLEGRO_FONT *font = al_load_font("font\\ByteBounce.ttf", 70, 0), *font2 = al_load_font("font\\ByteBounce.ttf", 40, 0),  *font3 = al_load_font("font\\ByteBounce.ttf", 30, 0), *font4 = al_load_font("font\\ByteBounce.ttf", 25, 0);//cria o font
    ALLEGRO_TIMER *timer = al_create_timer(1.0/60.0);//cria o timer
    ALLEGRO_MOUSE_STATE mouse_estado;
    ALLEGRO_BITMAP *imagem = al_create_bitmap(DISP_W, DISP_H), *icone = al_load_bitmap("img\\jogador\\jogador.png");

    const char *musicas[3] = {"music\\tuntukmenu.mp3","music\\tuntukmusic.mp3","music\\perdeu.mp3"};
    const char *efeitos[] = {"music\\dano.mp3","music\\disparo.mp3","music\\mover.mp3","music\\quebrando.mp3","music\\quebrando2.mp3"};


    ALLEGRO_SAMPLE *musica = al_load_sample(musicas[0]);
    ALLEGRO_SAMPLE_INSTANCE *inst_musica = al_create_sample_instance(musica);
    ALLEGRO_SAMPLE *ef = al_load_sample(efeitos[3]);
    ALLEGRO_SAMPLE_INSTANCE *inst_ef = al_create_sample_instance(ef);
    float volume = 0.5;
    // al_attach_sample_instance_to_mixer(inst_musica, al_get_default_mixer());
    // al_set_sample_instance_playmode(inst_musica, ALLEGRO_PLAYMODE_LOOP);
    // al_set_sample_instance_gain(inst_musica, 0.7);
    // al_play_sample_instance(inst_musica);
    // imagem = al_load_bitmap("img\\jogador\\pedra.png");
    // font = al_load_ttf_font("ByteBounce.ttf", 10, 0);
    al_set_window_title(display, "tun tuk space");
    al_set_display_icon(display, icone);
    // ALLEGRO_MOUSE_CURSOR *cursor;
    
    al_register_event_source(queue, al_get_display_event_source(display));//registra os eventos do display na fila
    al_register_event_source(queue, al_get_timer_event_source(timer));//registra os eventos do timer na fila
    al_register_event_source(queue, al_get_keyboard_event_source());//registra os eventos do teclado na fila
    al_register_event_source(queue, al_get_mouse_event_source());//registra os eventos do mouse na fila
    al_start_timer(timer);//inicializa o timer
    
    // f_RET coisa = {{0, 0}, {10, 10}};
    // font = al_load_font("ByteBounce.ttf", 100, 0);
    
    char *titulo_principal = "tun tuk space";
    char *titulo_segundario = "repipi production";
    char *inf1 = "Jogar (tecla s)";
    char *inf2 = "Sair (tecla esc)";
    char *fim = "fim de jogo";
    char *inf3 = "reiniciar (z) sair(esc) voltar ao menu(c)";
    
    
    // if (!done)musica(&done, musicas[], 0.3);
    // musica(&done, musicas[menu_jogo], 0.3, true);
    while (!done)
    {
        // srand(time(NULL));
        
        al_wait_for_event(queue, &event);//espera o proximo evento
        al_get_mouse_state(&mouse_estado);
        
        f_RET bala = {{pl.forma.pos.x, pl.forma.pos.y}, {12, 12}};
        switch (event.type)
        {
            //Aciona qunado a tela e fechada
            case ALLEGRO_EVENT_DISPLAY_CLOSE:
            done = true;
            break;
            break;
            
        }
        
        
        switch(menu_jogo){
            case 0:
                al_stop_sample_instance(inst_musica);
                musica = al_load_sample(musicas[0]);
                inst_musica = al_create_sample_instance(musica);
                configurar_musica(inst_musica, volume);
                // al_play_sample_instance(inst_musica);
                // music(musica, inst_musica, musicas[0], volume);
            menu_jogo = 1;
            break;
            case 1:
            switch(event.type){
                case ALLEGRO_EVENT_KEY_DOWN:
                if (event.keyboard.keycode ==  ALLEGRO_KEY_S){
                    menu_jogo = 2;    
                }
                if (event.keyboard.keycode ==  ALLEGRO_KEY_ESCAPE){
                    done = true;
                }
                // if (event.keyboard.keycode ==  ALLEGRO_KEY_E){
                //     efeito(inst_ef, 0.5);
                // }
                break;
            }
            al_clear_to_color(al_map_rgb(0, 0, 20));
            fundo_funcoes(DISP_W, DISP_H);
            al_draw_filled_rectangle(0, 0, DISP_W, DISP_H, al_map_rgba(0, 0, 0, 100));
            al_draw_textf(font, al_map_rgb(255, 255, 255), (DISP_W/2)-(al_get_text_width(font, titulo_principal)/2), ((DISP_H/2)-(al_get_text_width(font, titulo_principal)/2))-50, 0, "%s", titulo_principal);
            al_draw_textf(font2, al_map_rgb(255, 255, 255), ((DISP_W/2)-(al_get_text_width(font, titulo_principal)/2))+(al_get_text_width(font, titulo_segundario)/2-al_get_text_width(font, titulo_principal)/2)+10, ((DISP_H/2)-(al_get_text_width(font, titulo_principal)/2))-10, 0, "%s", titulo_segundario);
            al_draw_textf(font3, al_map_rgb(255, 255, 255), ((DISP_W/2)-(al_get_text_width(font, titulo_principal)/2))+(al_get_text_width(font, inf1)/2-al_get_text_width(font, titulo_principal)/2)+80, ((DISP_H/2)-(al_get_text_width(font, titulo_principal)/2))+50, 0, "%s", inf1);
            al_draw_textf(font3, al_map_rgb(255, 255, 255), ((DISP_W/2)-(al_get_text_width(font, titulo_principal)/2))+(al_get_text_width(font, inf1)/2-al_get_text_width(font, titulo_principal)/2)+80, ((DISP_H/2)-(al_get_text_width(font, titulo_principal)/2))+80, 0, "%s", inf2);
            // al_draw_textf(font3, al_map_rgb(255, 255, 255), ((DISP_W/2)-(al_get_text_width(font, titulo_principal)/2))+(al_get_text_width(font, inf1)/2-al_get_text_width(font, titulo_principal)/2)+120, ((DISP_H/2)-(al_get_text_width(font, titulo_principal)/2))+100, NULL, "%s", inf2);
            break;
            case 2:
                al_stop_sample_instance(inst_musica);
                musica = al_load_sample(musicas[1]);
                inst_musica = al_create_sample_instance(musica);
                configurar_musica(inst_musica, volume);
                // al_play_sample_instance(inst_musica);
                JOGADOR p={3, 100, 5, 10, 0, {{DISP_W/2, DISP_H-50}, {15, 15}}};
                pl = p;
                gerar_pedras(preda, DISP_W, DISP_H);
                gerar_distroco(distoco, DISP_W, DISP_H);
            menu_jogo = 3;
            break;
            case 3:
            al_clear_to_color(al_map_rgb(0, 0, 20));
            switch(event.type){
                case ALLEGRO_EVENT_KEY_DOWN:
                if (event.keyboard.keycode == ALLEGRO_KEY_Z){menu_jogo=0;}
                if (event.keyboard.keycode == ALLEGRO_KEY_ESCAPE){done=true;}
                // if (event.keyboard.keycode == ALLEGRO_KEY_E){efeito(inst_ef,0.5);}
                
                break;
            }
            // Clique
            if(event.keyboard.keycode == ALLEGRO_KEY_D && pl.forma.pos.x < DISP_W-pl.forma.tam.x){pl.forma.pos.x+=pl.velocidade;}
            if(event.keyboard.keycode == ALLEGRO_KEY_A && pl.forma.pos.x > 0){pl.forma.pos.x-=pl.velocidade;}
            if(event.keyboard.keycode == ALLEGRO_KEY_W && pl.forma.pos.y > 0){pl.forma.pos.y-=pl.velocidade;}
            if(event.keyboard.keycode == ALLEGRO_KEY_S && pl.forma.pos.y < DISP_H-pl.forma.tam.y){pl.forma.pos.y+=pl.velocidade;}
            if(event.mouse.button == ALLEGRO_MOUSE_BUTTON_LEFT){
                ef = al_load_sample(efeitos[1]);
                inst_ef = al_create_sample_instance(ef);
                efeito(inst_ef,0.2);
                atirar(array_projeteis, bala);}
                pl.rotacao = rotacao_cood(pl.forma, mouse_estado.x, mouse_estado.y);
                // al_stop_sample_instance(inst_ef);
            
            regarregar(&pl);
            
            fundo_funcoes(DISP_W, DISP_H);
            
            // al_stop_sample_instance(inst_ef);
            ef =al_load_sample(efeitos[0]);
            inst_ef = al_create_sample_instance(ef);            
            jogador_dano(inst_ef, &pl, preda, distoco);
            
            pedras_funcoes(&pl, array_projeteis, preda, disparos, DISP_W, DISP_H);
            
            distrocos_funcoes(&pl, array_projeteis, distoco, disparos, DISP_W, DISP_H);
            
            _imagem(&done, "img\\jogador\\jogador.png", pl.rotacao, centro_ret_x(pl.forma), centro_ret_y(pl.forma), 1, 1);
            
            jogador_funcoes(&pl, DISP_W, DISP_H);
            // al_draw_filled_rectangle(centralizar_ret_obj_posx(pl.forma, coisa), centralizar_ret_obj_posy(pl.forma, coisa), centralizar_ret_obj_tamx(pl.forma, coisa), centralizar_ret_obj_tamy(pl.forma, coisa), al_map_rgba(100, 10, 100, 150));
            
            mostrar_quant_disparos(pl, 20, DISP_H-20, 10, 10, 2);
                    mostrar_quant_jogador(pl, 20, 20);
                    al_draw_text(font4, al_map_rgb(255, 255, 255), 10, 40, 0, "menu(z)");
                    al_draw_text(font4, al_map_rgb(255, 255, 255), 10, 65, 0, "sair(esc)");
                    balas_funcoes(&pl, array_projeteis, preda, distoco, DISP_W, DISP_H);
                    if (pl.vida <= 0) {menu_jogo = 4; pl.vida = 3; pl.forma.pos.x = DISP_W/2; pl.forma.pos.x = DISP_H-50;}
                    // printf("%i\r",pl.vida);
                    break;
                    case 4:
                        al_stop_sample_instance(inst_musica);
                        musica = al_load_sample(musicas[2]);
                        inst_musica = al_create_sample_instance(musica);
                        configurar_musica(inst_musica, volume);
                    menu_jogo = 5;
                    break;
                    case 5:
                    switch(event.type){
                        case ALLEGRO_EVENT_KEY_DOWN:
                        if (event.keyboard.keycode == ALLEGRO_KEY_Z){
                            menu_jogo = 2;
                        }
                        if (event.keyboard.keycode == ALLEGRO_KEY_ESCAPE){
                            done = true;
                        }
                        if (event.keyboard.keycode == ALLEGRO_KEY_C){
                            menu_jogo = 0;
                        }
                        break;
                    }
                    fundo_funcoes(DISP_W, DISP_H);
                    al_draw_filled_rectangle(0, 0, DISP_W, DISP_H, al_map_rgba(0, 0, 0, 150));
                    al_draw_textf(font, al_map_rgb(255, 255, 255), (DISP_W/2)-(al_get_text_width(font, titulo_principal)/2)+40, ((DISP_H/2)-(al_get_text_width(font, titulo_principal)/2)), 0, "%s", fim);
                    al_draw_textf(font3, al_map_rgb(255, 255, 255), ((DISP_W/2)-(al_get_text_width(font, titulo_principal)/2))+(al_get_text_width(font, inf1)/2-al_get_text_width(font, titulo_principal)/2)-50, ((DISP_H/2)-(al_get_text_width(font, titulo_principal)/2))+80, 0, "%s", inf3);
                    break;
                    
                }
                
                al_flip_display();//atualiza a tela
            }
        
        //Destroy tudo que foi criado pelo allegro
        do{
            al_destroy_display(display);
            al_destroy_event_queue(queue);
            al_destroy_font(font);
            al_destroy_font(font2);
            al_destroy_font(font3);
            al_destroy_timer(timer);
            al_destroy_bitmap(imagem);
            al_destroy_bitmap(icone);
            al_destroy_sample(musica);
            al_destroy_sample_instance(inst_musica);
            al_destroy_sample(ef);
            al_destroy_sample_instance(inst_ef);
            return -1;
        }while(done);
        
        // al_reset();
    return 0;
}