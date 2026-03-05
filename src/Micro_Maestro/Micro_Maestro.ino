/*
MICROCONTROLADOR MAESTRO (ARDUINO PRO MICRO): CONTROL Y ADQUISICIÓN
Por: Miguel López, Juan Álvarez & Alfredo Ghisays.
Universidad del Atlántico.
Fecha: Febrero 2, 2026.
Licencia: Este código es de dominio público.
*/

#include "comunicacion.h"
#include "lectura.h"

void setup() {
  inicializarComunicacion();
}

void loop() {
  lecturaSerialPort();
}