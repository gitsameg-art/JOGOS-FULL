#include<stdio.h>
#include<stdlib.h>
#include<allegro5/allegro_audio.h>
#include<allegro5/allegro_acodec.h>

// // numeros inteiros aleatorios
// int num_aleat(int min, int max){
//     return (rand()%(max-min+1))+min;
// }
// rodar o som
// void musica(bool *done, const char *arq_musica, float volume, bool parar){
//     ALLEGRO_SAMPLE *musica = al_load_sample(arq_musica);
//     ALLEGRO_SAMPLE_INSTANCE *inst_musica = al_create_sample_instance(musica);
//     al_attach_sample_instance_to_mixer(inst_musica, al_get_default_mixer());
//     al_set_sample_instance_playmode(inst_musica, ALLEGRO_PLAYMODE_LOOP);
//     al_set_sample_instance_gain(inst_musica, volume);
//     al_stop_sample(musica);
//     al_stop_sample_instance(inst_musica);
//     al_play_sample_instance(inst_musica);
//     // al_destroy_sample_instance(inst_musica);
//     if(!parar){
//         al_stop_sample(musica);
//         al_stop_sample_instance(inst_musica);
//     }
//     if(!done){
//         al_destroy_sample(musica);
//         al_destroy_sample_instance(inst_musica);
//         printf("coisa");
//     }
// }

void music(ALLEGRO_SAMPLE *musica, float volume, int num, int menu_jogo){
    ALLEGRO_SAMPLE_INSTANCE *inst_musica = al_create_sample_instance(musica);
    al_attach_sample_instance_to_mixer(inst_musica, al_get_default_mixer());
    al_set_sample_instance_playmode(inst_musica, ALLEGRO_PLAYMODE_LOOP);
    al_set_sample_instance_gain(inst_musica, volume);
    al_play_sample_instance(inst_musica);
    if (menu_jogo == num) al_stop_sample_instance(inst_musica);
}

void efeito(ALLEGRO_SAMPLE_INSTANCE *inst_ef, float volume){
    al_attach_sample_instance_to_mixer(inst_ef, al_get_default_mixer());
    al_set_sample_instance_playmode(inst_ef, ALLEGRO_PLAYMODE_ONCE);
    al_set_sample_instance_gain(inst_ef, volume);
    al_play_sample_instance(inst_ef);
}

void configurar_musica(ALLEGRO_SAMPLE_INSTANCE *inst_musica, float volume){
    al_attach_sample_instance_to_mixer(inst_musica, al_get_default_mixer());
    al_set_sample_instance_playmode(inst_musica, ALLEGRO_PLAYMODE_LOOP);
    al_set_sample_instance_gain(inst_musica, volume);
    al_play_sample_instance(inst_musica);
}