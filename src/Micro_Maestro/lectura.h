#ifndef LECTURA_H
#define LECTURA_H

#define RELE_VI 9
#define RELE_SHUNT 8
#define RELE_CURRENT_AMP 7
#define RELE_VOLT_DOWN 6
#define PCB_INV_VOLT 5
#define INV_VOLT 4

#define VREF 5.0   // Voltaje de referencia en volts

#include <Arduino.h>

extern String elect_A, elect_B, elect_M, elect_N, promedio;
extern volatile bool respuestaRecibida;

void lecturaSerialPort();
void lectura();
float convertToVoltage(long rawData);
float medirVoltaje();
float medirCorriente();

#endif
