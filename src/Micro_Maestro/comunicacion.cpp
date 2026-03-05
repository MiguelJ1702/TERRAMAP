#include "comunicacion.h"
#include "lectura.h"

// COMUNICACIÓN LTC2440
#include <SPI.h>

uint8_t idRX;
uint8_t ordenRX;

void inicializarComunicacion() {
  Serial.begin(115200);
  delay(2000);
  Serial1.begin(9600);
  delay(2000);
  pinMode(RELE_VI, OUTPUT);
  pinMode(RELE_SHUNT, OUTPUT);
  pinMode(RELE_CURRENT_AMP, OUTPUT);
  pinMode(RELE_VOLT_DOWN, OUTPUT);
  pinMode(TRANSMIT, OUTPUT);
  pinMode(PCB_INV_VOLT, OUTPUT);
  pinMode(INV_VOLT, OUTPUT);
  digitalWrite(RELE_VI, LOW);
  digitalWrite(RELE_SHUNT, LOW);
  digitalWrite(RELE_CURRENT_AMP, LOW);
  digitalWrite(RELE_VOLT_DOWN, LOW);
  digitalWrite(TRANSMIT, LOW);
  digitalWrite(PCB_INV_VOLT, LOW);
  digitalWrite(INV_VOLT, LOW);
  
  SPI.begin();
  pinMode(CS_PIN, OUTPUT);
  digitalWrite(CS_PIN, HIGH);  // Deshabilita el LTC2440 al inicio
}

void lecturaMAX485()
{
  static uint8_t estado = 0;
  static uint8_t buf[4];

  while (Serial1.available()) {
    uint8_t b = Serial1.read();

    switch (estado) {
      case 0: // esperar cabecera
        if (b == 0xAA) {
          buf[0] = b;
          estado = 1;
        }
        break;

      case 1: // ID
        buf[1] = b;
        estado = 2;
        break;

      case 2: // ORDEN
        buf[2] = b;
        estado = 3;
        break;

      case 3: // CHECKSUM
        buf[3] = b;
        estado = 0;

        uint8_t id = buf[1];
        uint8_t orden = buf[2];
        uint8_t checksum = buf[3];
        /*
        if ((id ^ orden) == checksum) {
          idRX = id;
          ordenRX = orden;
          respuestaRecibida = true;
        }*/

        idRX = id;
        ordenRX = orden;
        respuestaRecibida = true;
        
        // si falla checksum → ignorar
        break;
    }
  }
}

void enviarMAX485(uint8_t mensje[])
{
  digitalWrite(TRANSMIT, HIGH);
  delay(1);

  Serial1.write(mensje, 5);
  Serial1.flush();

  delay(1);
  digitalWrite(TRANSMIT, LOW);
}

// Función para leer el valor de 32 bits del LTC2440
long readLTC2440() {
    digitalWrite(CS_PIN, LOW);  // Activa el LTC2440
    delayMicroseconds(1);       // Pequeña espera antes de iniciar la lectura

    long result = 0;
    for (int i = 0; i < 4; i++) {
        result = (result << 8) | SPI.transfer(0x00);
    }

    digitalWrite(CS_PIN, HIGH);  // Desactiva el LTC2440

    return result;
}
