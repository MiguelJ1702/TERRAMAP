# =======================
# IMPORTS
# =======================
import numpy as np
from PySide6.QtSerialPort import QSerialPort
from PySide6 import QtWidgets, QtCore

# =======================
# MIXINS
# =======================
class configuraciones:
    def cte_geometrica(self, n):
        if self.conf == "Wenner":
            K = 2*np.pi*self.sep*n
        elif self.conf == "Schlumberger":
            K = np.pi*self.sep*n*(n+1)
        elif self.conf == "Dipolo-Dipolo":
            K = np.pi*self.sep*n*(n+1)*(n+2)
        return K
    
    def ceros(self, i):
        # Formatear ID con ceros a la izquierda
        id = ""
        if i < 10:
            id = "00" + str(i)
        elif i < 100:
            id = "0" + str(i)
        else:
            id = str(i)
        return id

    def iniciar_adquisicion_wenner(self):
        try:
            self.serial.readyRead.disconnect()
        except:
            pass

        # --- Determinar modo ---
        if self.btn_adq_todo.isChecked():
            self.modo = "TODO"
            self.n = 1
            self.i = 1

        elif self.btn_adq_dato.isChecked():
            self.modo = "DATO"

            # Validaciones
            if (3*self.numTendidoAdq + 1) > self.num_elect:
                QtWidgets.QMessageBox.warning(
                    self, "Warning", "The data to be measured is incorrectly defined."
                )
                return

            if (self.numDatoAdq + 3*self.numTendidoAdq) > self.num_elect:
                QtWidgets.QMessageBox.warning(
                    self, "Warning", "The data to be measured is incorrectly defined."
                )
                return

            self.n = self.numTendidoAdq
            self.i = self.numDatoAdq

        else:
            QtWidgets.QMessageBox.warning(
                self, "Warning", "Select an acquisition mode."
            )
            return

        # --- Estado inicial ---
        self.estado = "CONMUTAR"

        self.serial.readyRead.connect(self.leer_serial)

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.paso_wenner)
        self.timer.start(10)


    def paso_wenner(self):
        if self.estado == "CONMUTAR":

            # --- Condición de fin SOLO para modo TODO ---
            if self.modo == "TODO":
                if (3*self.n + self.i) > self.num_elect:
                    self.i = 1
                    self.n += 1
                    if (3*self.n + 1) > self.num_elect:
                        self.timer.stop()
                        print("Acquisition completed.")
                        QtWidgets.QMessageBox.information(
                            self,
                            "Success",
                            f"Acquisition completed.",
                        )
                        return

            # --- Cálculo Wenner ---
            A = self.i
            M = self.i + self.n
            N = self.i + 2*self.n
            B = self.i + 3*self.n

            self.idA = self.ceros(A)
            self.idM = self.ceros(M)
            self.idN = self.ceros(N)
            self.idB = self.ceros(B)

            print(f"Conmutando: A={self.idA}, M={self.idM}, N={self.idN}, B={self.idB}")

            cmd = f"conmutar,{self.idA},{self.idM},{self.idN},{self.idB}"
            self.send_data(cmd)

            self.estado = "ESPERAR_CONMUTACION"
            QtCore.QTimer.singleShot(500, self.paso_wenner)

        elif self.estado == "ESPERAR_CONMUTACION":

            self.send_data(f"medir,{self.promedio},0,0,0")
            self.estado = "ESPERAR_DATO"



    def iniciar_adquisicion_schlumberger(self):
        try:
            self.serial.readyRead.disconnect()
        except:
            pass

        # --- Determinar modo ---
        if self.btn_adq_todo.isChecked():
            self.modo = "TODO"
            self.n = 1
            self.i = 1

        elif self.btn_adq_dato.isChecked():
            self.modo = "DATO"

            # Validaciones
            if (2*(self.numTendidoAdq + 1)) > self.num_elect:
                QtWidgets.QMessageBox.warning(
                    self, "Warning", "The data to be measured is incorrectly defined."
                )
                return

            if (2*self.numTendidoAdq + self.numDatoAdq + 1) > self.num_elect:
                QtWidgets.QMessageBox.warning(
                    self, "Warning", "The data to be measured is incorrectly defined."
                )
                return

            self.n = self.numTendidoAdq
            self.i = self.numDatoAdq

        else:
            QtWidgets.QMessageBox.warning(
                self, "Warning", "Select an acquisition mode."
            )
            return

        # --- Estado inicial ---
        self.estado = "CONMUTAR"

        self.serial.readyRead.connect(self.leer_serial)

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.paso_schlumberger)
        self.timer.start(10)


    def paso_schlumberger(self):
        if self.estado == "CONMUTAR":

            # --- Condición de fin SOLO para modo TODO ---
            if self.modo == "TODO":
                if (2*self.n + self.i + 1) > self.num_elect:
                    self.i = 1
                    self.n += 1
                    if (2*(self.n + 1)) > self.num_elect:
                        self.timer.stop()
                        print("Acquisition completed.")
                        QtWidgets.QMessageBox.information(
                            self,
                            "Success",
                            f"Acquisition completed.",
                        )
                        return

            # --- Cálculo Schlumberger ---
            A = self.i
            M = self.i + self.n
            N = self.i + self.n + 1
            B = self.i + 2*self.n + 1

            self.idA = self.ceros(A)
            self.idM = self.ceros(M)
            self.idN = self.ceros(N)
            self.idB = self.ceros(B)

            print(f"Conmutando: A={self.idA}, M={self.idM}, N={self.idN}, B={self.idB}")

            cmd = f"conmutar,{self.idA},{self.idM},{self.idN},{self.idB}"
            self.send_data(cmd)

            self.estado = "ESPERAR_CONMUTACION"
            QtCore.QTimer.singleShot(500, self.paso_schlumberger)

        elif self.estado == "ESPERAR_CONMUTACION":

            self.send_data(f"medir,{self.promedio},0,0,0")
            self.estado = "ESPERAR_DATO"
    
    def iniciar_adquisicion_dipolo(self):
        try:
            self.serial.readyRead.disconnect()
        except:
            pass

        # --- Determinar modo ---
        if self.btn_adq_todo.isChecked():
            self.modo = "TODO"
            self.n = 1
            self.i = 1

        elif self.btn_adq_dato.isChecked():
            self.modo = "DATO"

            # Validaciones
            if (self.numTendidoAdq + 3) > self.num_elect:
                QtWidgets.QMessageBox.warning(
                    self, "Warning", "The data to be measured is incorrectly defined."
                )
                return

            if (self.numTendidoAdq + self.numDatoAdq + 2) > self.num_elect:
                QtWidgets.QMessageBox.warning(
                    self, "Warning", "The data to be measured is incorrectly defined."
                )
                return

            self.n = self.numTendidoAdq
            self.i = self.numDatoAdq

        else:
            QtWidgets.QMessageBox.warning(
                self, "Warning", "Select an acquisition mode."
            )
            return

        # --- Estado inicial ---
        self.estado = "CONMUTAR"

        self.serial.readyRead.connect(self.leer_serial)

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.paso_dipolo)
        self.timer.start(10)


    def paso_dipolo(self):
        if self.estado == "CONMUTAR":

            # --- Condición de fin SOLO para modo TODO ---
            if self.modo == "TODO":
                if (self.n + self.i + 2) > self.num_elect:
                    self.i = 1
                    self.n += 1
                    if (self.n + 3) > self.num_elect:
                        self.timer.stop()
                        print("Acquisition completed")
                        QtWidgets.QMessageBox.information(
                            self,
                            "Success",
                            f"Acquisition completed.",
                        )
                        return

            # --- Cálculo Dipolo-Dipolo ---
            A = self.i
            B = self.i + 1
            N = self.i + self.n + 1
            M = self.i + self.n + 2

            self.idA = self.ceros(A)
            self.idM = self.ceros(M)
            self.idN = self.ceros(N)
            self.idB = self.ceros(B)

            print(f"Conmutando: A={self.idA}, M={self.idM}, N={self.idN}, B={self.idB}")

            cmd = f"conmutar,{self.idA},{self.idM},{self.idN},{self.idB}"
            self.send_data(cmd)

            self.estado = "ESPERAR_CONMUTACION"
            QtCore.QTimer.singleShot(500, self.paso_dipolo)

        elif self.estado == "ESPERAR_CONMUTACION":

            self.send_data(f"medir,{self.promedio},0,0,0")
            self.estado = "ESPERAR_DATO"

      
    def leer_serial(self):

        while self.serial.canReadLine():

            rx = self.serial.readLine()
            line = rx.data().decode().strip()

            if not line:
                return

            if getattr(self, "adquisicion_pausada", False):
                self.dato_pendiente = line
                print("📥 Data received during pause, stored.")
                return

            if self.estado == "ESPERAR_DATO":
                self._procesar_dato(line)
    

    def _procesar_dato(self, line):
        print(f"Data received: {line}")

        K = self.cte_geometrica(self.n)
        X = self.sep * self.i
        a = self.sep * self.n

        full_line = f"{self.i},{X:.2f},{a:.2f},{K:.4f},{line}"
        self.guardar_dato_bd(full_line)
        self.actualizar_tabla_desde_bd()
        #QtCore.QTimer.singleShot(500, lambda: self.procesar_datos_adquisicion(full_line))

        # Desconmutar
        self.send_data(
            f"desconmutar,{self.idA},{self.idM},{self.idN},{self.idB}"
        )

        # --- Avance según modo ---
        if self.modo == "TODO":
            self.i += 1
            self.estado = "CONMUTAR"

        else:  # modo DATO
            self.timer.stop()
            print("Data acquisition completed.")
            QtWidgets.QMessageBox.information(
                self,
                "Success",
                f"Acquisition for data {self.i} of tendido {self.n} completed.",
            )


    def guardar_dato_bd(self, line):
        datos = line.split(',')

        if len(datos) < 6:
            return

        dato = int(datos[0])
        x = float(datos[1])
        a = float(datos[2])
        k = float(datos[3])
        v = float(datos[4])
        i = float(datos[5])

        r = round(v / i, 4) if i != 0 else 0
        rho = round(k * v / i, 4) if i != 0 else 0

        self.cursor.execute("""
            INSERT INTO datos (dato, x, a, k, v, i, r, rho)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (dato, x, a, k, v, i, r, rho))

        self.conexion.commit()