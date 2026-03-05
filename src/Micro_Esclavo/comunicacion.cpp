#include "comunicacion.h"
#include "identificador.h"
#include "conmutacion.h"

#define TRANSMIT 2
uint8_t mensaje;

void inicializarComunicacion() {
  Serial.begin(9600);
  pinMode(TRANSMIT, OUTPUT);
  digitalWrite(TRANSMIT, LOW); // Modo recepción
}

void lecturaMAX485()
{
  static uint8_t estado = 0;
  static uint8_t buf[5];

  while (Serial.available()) {
    uint8_t b = Serial.read();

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

      case 3: // delay
        buf[3] = b;
        estado = 4;
        break;

      case 4: // CHECKSUM
        buf[4] = b;
        estado = 0;

        uint8_t id = buf[1];
        uint8_t orden = buf[2];
        uint8_t tiempo = buf[3];
        uint8_t checksum = buf[4];

        if ((id ^ orden ^ tiempo) == checksum) {
          if (id == ID) {
            conmutacionElectrodica(orden, tiempo);
          }
        }
        // si falla checksum → ignorar
        break;
    }
  }
}

void Respuesta(uint8_t mensaje[])
{
  digitalWrite(TRANSMIT, HIGH);
  delay(1);

  Serial.write(mensaje, 4);
  Serial.flush();

  delay(5);
  digitalWrite(TRANSMIT, LOW);
}
