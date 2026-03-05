#include "identificador.h"

// Identificación del electrodo mediante un dip-switch de 6 bits
#define pinBit0 5
#define pinBit1 6
#define pinBit2 7
#define pinBit3 8
#define pinBit4 9
#define pinBit5 10

uint8_t ID;

void inicializarIdentificador() {
  // Configuración de pines del identificador
  pinMode(pinBit0, INPUT_PULLUP);
  pinMode(pinBit1, INPUT_PULLUP);
  pinMode(pinBit2, INPUT_PULLUP);
  pinMode(pinBit3, INPUT_PULLUP);
  pinMode(pinBit4, INPUT_PULLUP);
  pinMode(pinBit5, INPUT_PULLUP);
}

// Función para leer la identificación de cada electrodo
void idElectrodo() {
  bool bit0ID = digitalRead(pinBit0);
  bool bit1ID = digitalRead(pinBit1);
  bool bit2ID = digitalRead(pinBit2);
  bool bit3ID = digitalRead(pinBit3);
  bool bit4ID = digitalRead(pinBit4);
  bool bit5ID = digitalRead(pinBit5);

  // Asignar los bits a la variable ID
  ID = 0;
  bitWrite(ID, 0, bit0ID);
  bitWrite(ID, 1, bit1ID);
  bitWrite(ID, 2, bit2ID);
  bitWrite(ID, 3, bit3ID);
  bitWrite(ID, 4, bit4ID);
  bitWrite(ID, 5, bit5ID);
}
