#ifndef COMUNICACION_H
#define COMUNICACION_H

#include <Arduino.h>

void inicializarComunicacion();
void lecturaMAX485();
void Respuesta(uint8_t mensaje[]);

#endif
