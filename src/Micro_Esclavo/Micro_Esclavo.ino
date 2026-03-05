/*
MICROCONTROLADOR ESCLAVO (ATMEGA168PA): ELECTRODO DE CONMUTACIÓN
Por: Miguel López Jiménez, Juan Álvarez Navarro, Alfredo Ghisays Ruiz.
Universidad del Atlántico.
Fecha: Junio 30, 2025.
Licencia: Este código es de dominio público.
*/

#include "identificador.h"
#include "comunicacion.h"
#include "conmutacion.h"

void setup() {
  inicializarIdentificador();
  inicializarComunicacion();
  inicializarElectrodosConmutacion();
  idElectrodo();
}

void loop() {
  lecturaMAX485();
  // Pequeña pausa para evitar sobrecarga
  delay(10);
}








