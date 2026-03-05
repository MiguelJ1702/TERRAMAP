#include "lectura.h"
#include "comunicacion.h"

String mensajeSerialPort;
String partes[10];  // Arreglo para guardar hasta 10 partes
String accion, promedio;
uint8_t idA, idB, idM, idN;
volatile bool respuestaRecibida;

void lecturaSerialPort()
{

  while (Serial.available()) 
  {

    lectura();
    uint8_t tiempo = 0x01; // delay de leds indicadores en test

    if (accion == "TEST")
    {
      String id = partes[1];
      uint8_t ID = (uint8_t) id.toInt();

      // Encender led A
      uint8_t orden_A = 0x01;
      uint8_t CHK_A = ID ^ orden_A ^ tiempo;
      uint8_t msg_A[] = {0xAA, ID, orden_A, tiempo, CHK_A};
      enviarMAX485(msg_A);
      delay(10);
      enviarMAX485(msg_A);
      delay(tiempo*1000); // Esperar entre comandos
      
      // Apagar led A
      orden_A = 0x06;
      CHK_A = ID ^ orden_A ^ tiempo;
      msg_A[2] = orden_A;
      msg_A[4] = CHK_A;
      enviarMAX485(msg_A);
      delay(10);
      enviarMAX485(msg_A);
      delay(10); // Esperar entre comandos

      // Encender led B
      uint8_t orden_B = 0x02;
      uint8_t CHK_B = ID ^ orden_B ^ tiempo;
      uint8_t msg_B[] = {0xAA, ID, orden_B, tiempo, CHK_B};
      enviarMAX485(msg_B);
      delay(10);
      enviarMAX485(msg_B);
      delay(tiempo*1000); // Esperar entre comandos

      // Apagar led B
      orden_B = 0x06;
      CHK_B = ID ^ orden_B ^ tiempo;
      msg_B[2] = orden_B;
      msg_B[4] = CHK_B;
      enviarMAX485(msg_B);
      delay(10);
      enviarMAX485(msg_B);
      delay(10); // Esperar entre comandos

      // Encender led M
      uint8_t orden_M = 0x03;
      uint8_t CHK_M = ID ^ orden_M ^ tiempo;
      uint8_t msg_M[] = {0xAA, ID, orden_M, tiempo, CHK_M};
      enviarMAX485(msg_M);
      delay(10);
      enviarMAX485(msg_M);
      delay(tiempo*1000); // Esperar entre comandos

      // Apagar led M
      orden_M = 0x06;
      CHK_M = ID ^ orden_M ^ tiempo;
      msg_M[2] = orden_M;
      msg_M[4] = CHK_M;
      enviarMAX485(msg_M);
      delay(10);
      enviarMAX485(msg_M);
      delay(10); // Esperar entre comandos
      
      // Encender led N
      uint8_t orden_N = 0x04;
      uint8_t CHK_N = ID ^ orden_N ^ tiempo;
      uint8_t msg_N[] = {0xAA, ID, orden_N, tiempo, CHK_N};
      enviarMAX485(msg_N);
      delay(10);
      enviarMAX485(msg_N);
      delay(tiempo*1000);
      
      // Apagar led N
      orden_N = 0x06;
      CHK_N = ID ^ orden_N ^ tiempo;
      msg_N[2] = orden_N;
      msg_N[4] = CHK_N;
      enviarMAX485(msg_N);
      delay(10);
      enviarMAX485(msg_N);
      delay(10);
    }

    if (accion == "conmutar") 
    {

      // Enviar comandos con delays entre ellos
      uint8_t orden_A = 0x01;
      uint8_t CHK_A = idA ^ orden_A ^ tiempo;
      uint8_t msg_A[] = {0xAA, idA, orden_A, tiempo, CHK_A};
      enviarMAX485(msg_A);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_A);
      delay(10); // Esperar entre comandos
      
      uint8_t orden_B = 0x02;
      uint8_t CHK_B = idB ^ orden_B ^ tiempo;
      uint8_t msg_B[] = {0xAA, idB, orden_B, tiempo, CHK_B};
      enviarMAX485(msg_B);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_B);
      delay(10); // Esperar entre comandos

      uint8_t orden_M = 0x03;
      uint8_t CHK_M = idM ^ orden_M ^ tiempo;
      uint8_t msg_M[] = {0xAA, idM, orden_M, tiempo, CHK_M};
      enviarMAX485(msg_M);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_M);
      delay(10); // Esperar entre comandos
      
      uint8_t orden_N = 0x04;
      uint8_t CHK_N = idN ^ orden_N ^ tiempo;
      uint8_t msg_N[] = {0xAA, idN, orden_N, tiempo, CHK_N};
      enviarMAX485(msg_N);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_N);
      delay(10); // Esperar entre comandos
    }

    if (accion == "desconmutar")
    {

      uint8_t orden_A = 0x06;
      uint8_t CHK_A = idA ^ orden_A ^ tiempo;
      uint8_t msg_A[] = {0xAA, idA, orden_A, tiempo, CHK_A};
      enviarMAX485(msg_A);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_A);
      delay(10); // Esperar entre comandos

      uint8_t orden_B = 0x06;
      uint8_t CHK_B = idB ^ orden_B ^ tiempo;
      uint8_t msg_B[] = {0xAA, idB, orden_B, tiempo, CHK_B};
      enviarMAX485(msg_B);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_B);
      delay(10); // Esperar entre comandos
      
      uint8_t orden_M = 0x06;
      uint8_t CHK_M = idM ^ orden_M ^ tiempo;
      uint8_t msg_M[] = {0xAA, idM, orden_M, tiempo, CHK_M};
      enviarMAX485(msg_M);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_M);
      delay(10); // Esperar entre comandos
      
      uint8_t orden_N = 0x06;
      uint8_t CHK_N = idN ^ orden_N ^ tiempo;
      uint8_t msg_N[] = {0xAA, idN, orden_N, tiempo, CHK_N};
      enviarMAX485(msg_N);
      delay(10); // Esperar entre comandos
      enviarMAX485(msg_N);
      delay(10); // Esperar entre comandos   
  
    }
    
    if (accion == "medir")
    {
      digitalWrite(PCB_INV_VOLT, HIGH);
      delay(500); // Pequeña pausa para estabilizar
      float V = medirVoltaje();
      delay(100); // Pequeña pausa para estabilizar
      float I = medirCorriente();
      delay(10); // Pequeña pausa para estabilizar
      digitalWrite(PCB_INV_VOLT, LOW);
      delay(1000); // Pequeña pausa para estabilizar

      // INVERSION DE POLARIDAD
      digitalWrite(INV_VOLT, HIGH);
      delay(500); // Pequeña pausa para estabilizar
      digitalWrite(PCB_INV_VOLT, HIGH);
      delay(500); // Pequeña pausa para estabilizar
      float Vinv = medirVoltaje();
      delay(10); // Pequeña pausa para estabilizar
      float Iinv = medirCorriente();
      delay(10); // Pequeña pausa para estabilizar
      digitalWrite(PCB_INV_VOLT, LOW);
      delay(100); // Pequeña pausa para estabilizar
      digitalWrite(INV_VOLT, LOW);
      delay(10);

      // Enviar 
      String resp = String((V + Vinv)/2, 6) + "," + String((I + Iinv)/2, 6);
      Serial.println(resp);
    }
  }
}


void lectura()
{
  mensajeSerialPort = Serial.readStringUntil('\n');  // Leer hasta salto de línea

  int index = 0;
  int fromIndex = 0;
  int comaPos = mensajeSerialPort.indexOf(',');

  // Separar los datos por coma
  while (comaPos != -1 && index < 10) 
  {
    partes[index] = mensajeSerialPort.substring(fromIndex, comaPos);
    fromIndex = comaPos + 1;
    comaPos = mensajeSerialPort.indexOf(',', fromIndex);
    index++;
  }
  partes[index] = mensajeSerialPort.substring(fromIndex);  // último dato

  accion = partes[0];
  if ((accion == "conmutar") || (accion == "desconmutar"))
  {
    idA = (uint8_t) partes[1].toInt();
    idM = (uint8_t) partes[2].toInt();
    idN = (uint8_t) partes[3].toInt();
    idB = (uint8_t) partes[4].toInt();
  }
  else if (accion == "medir")
  {
    promedio = partes[1];
  }
}

// Convierte los datos crudos en voltaje real
float convertToVoltage(long rawData) {
    rawData = (rawData >> 5) & 0xFFFFFF;  // Extraer los 24 bits útiles

    if (rawData & 0x800000) {  // Si el bit de signo está activo
        rawData -= 0x1000000;  // Ajuste para representar número negativo
    }

    float voltage = (rawData * VREF) / 16777215.0; // 16777215.0 = (2^24)-1
    return voltage;
}

float medirVoltaje() {
  // Configurar relés para voltaje
  digitalWrite(RELE_SHUNT, LOW);
  delay(10);
  digitalWrite(RELE_VI, LOW);
  delay(10);  // pequeño tiempo para estabilizar hardware

  float V = 0;
  float V1 = 0;
  float Vp = 0;
  int prom = promedio.toInt();
  for (int i=1; i<=prom; i++) {
    // Descartar la primera conversión (todavía es del estado anterior)
    readLTC2440();  
    delay(200); // esperar el tiempo de conversión del LTC2440

    long rawData = readLTC2440();  // ahora sí, conversión válida
    delay(200); // esperar el tiempo de conversión del LTC2440
    Vp = convertToVoltage(rawData);
    delay(10);

    if (Vp > 2.0) {
      digitalWrite(RELE_VOLT_DOWN, HIGH);
      delay(10);  // pequeño tiempo para estabilizar hardware
      // Descartar la primera conversión (todavía es del estado anterior)
      readLTC2440();  
      delay(200); // esperar el tiempo de conversión del LTC2440

      long rawData1 = readLTC2440();  // ahora sí, conversión válida
      delay(200); // esperar el tiempo de conversión del LTC2440
      V1 += (1.0312*convertToVoltage(rawData1)*5 - 0.02283);
      digitalWrite(RELE_VOLT_DOWN, LOW);
    }
    else {
      V += (1.02769*Vp - 0.0005877);
    }
    delay(100);
  }

  // VALOR RETORNADO
  if (Vp > 2.0) {
    return V1/prom;
  }
  else {
    return V/prom;
  }
}

float medirCorriente() {
  // Configurar relés para corriente
  digitalWrite(RELE_SHUNT, HIGH);
  delay(100);
  digitalWrite(RELE_VI, HIGH);
  delay(100);  // pequeño tiempo para estabilizar hardware

  float I = 0;
  float I1 = 0;
  float Ip = 0;
  int prom = promedio.toInt();

  for (int i=1; i<=prom; i++) {
    // Descartar la primera conversión
    readLTC2440();  
    delay(200); // esperar el tiempo de conversión del LTC2440

    long rawData = readLTC2440();  // ahora sí, conversión válida
    delay(200); // esperar el tiempo de conversión del LTC2440
    float Ip = 1.02449*convertToVoltage(rawData) + 0.00032295;
    delay(10);

    if (Ip > 0.1) {
      // Descartar la primera conversión
      readLTC2440();  
      delay(200); // esperar el tiempo de conversión del LTC2440

      long rawData1 = readLTC2440();  // ahora sí, conversión válida
      delay(200);

      float voltage1 = convertToVoltage(rawData1);
      I1 += (1.02366*voltage1 + 0.00067452);
    }

    else {
      I += Ip;
    }
    delay(100);
  }

  digitalWrite(RELE_VI, LOW);
  delay(10);
  digitalWrite(RELE_SHUNT, LOW);
  delay(10);

  if (Ip > 0.1) {
    return I1/prom;
  }
  else {
    return I/prom;
  }
}