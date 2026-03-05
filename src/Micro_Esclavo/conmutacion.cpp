#include "conmutacion.h"
#include "identificador.h"
#include "comunicacion.h"


// Electrodo de conmutación
#define A 14
#define M 15
#define N 16
#define B 17

void inicializarElectrodosConmutacion() {
  // Configuración de pines de conmutación
  pinMode(A, OUTPUT);
  pinMode(M, OUTPUT);
  pinMode(N, OUTPUT);
  pinMode(B, OUTPUT);
  
  // INICIALIZAR TODOS EN LOW
  digitalWrite(A, LOW);
  digitalWrite(M, LOW);
  digitalWrite(N, LOW);
  digitalWrite(B, LOW);
}

void conmutacionElectrodica(uint8_t accion, uint8_t tiempo)
{ 
  // PRIMERO: Limpiar todos los pines antes de cualquier acción
  digitalWrite(A, LOW);
  digitalWrite(M, LOW);
  digitalWrite(N, LOW);
  digitalWrite(B, LOW);
  
  delay(10); // Pequeña pausa para estabilizar
  
  if (accion == 0x05)
  {
    uint8_t CHK = ID ^ 0x05;
    uint8_t resp[] = {0xAA, ID, 0x05, CHK};
    delay(1);

    digitalWrite(A, HIGH);
    delay(tiempo * 1000);
    digitalWrite(A, LOW);
    delay(1);
    digitalWrite(B, HIGH);
    delay(tiempo * 1000);
    digitalWrite(B, LOW);
    delay(1);
    digitalWrite(M, HIGH);
    delay(tiempo * 1000);
    digitalWrite(M, LOW);
    delay(1);
    digitalWrite(N, HIGH);
    delay(tiempo * 1000);
    digitalWrite(N, LOW);
    
    delay(1);
    Respuesta(resp);
  }
  else if (accion == 0x01)
  {
    digitalWrite(A, HIGH);
  }
  else if (accion == 0x02)
  {
    digitalWrite(B, HIGH);
  }
  else if (accion == 0x03)
  {
    digitalWrite(M, HIGH);
  }
  else if (accion == 0x04)
  {
    digitalWrite(N, HIGH);
  }
  else if (accion == 0x06)
  {
    digitalWrite(A, LOW);
    digitalWrite(M, LOW);
    digitalWrite(N, LOW);
    digitalWrite(B, LOW);
  }
  else
  {
    uint8_t CHK = ID ^ 0x00;
    uint8_t resp[] = {0xAA, ID, 0x00, CHK};
    Respuesta(resp);
  }
}