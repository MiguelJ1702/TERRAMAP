#ifndef COMUNICACION_H
#define COMUNICACION_H

// COMUNICACIÓN LTC2440
#define TRANSMIT 2
#define CS_PIN A0  // Pin de Chip Select del LTC2440  // Pin de Chip Select del LTC2440

#include <Arduino.h>

extern uint8_t idRX;
extern uint8_t ordenRX;

void inicializarComunicacion();
void lecturaMAX485();
void enviarMAX485(uint8_t mensje[]);
long readLTC2440();

#endif
