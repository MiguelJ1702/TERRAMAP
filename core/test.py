from PySide6 import QtWidgets
from PySide6.QtSerialPort import QSerialPort
from PySide6.QtCore import QTimer

class TestElectrodos:
    def CambiarEstadoDatoTestRango(self, estado):
        self.electrodo_inicial.setEnabled(estado)
        self.electrodo_final.setEnabled(estado)

    def CambiarEstadoDatoTestUnico(self, estado):
        self.electrodo_unico.setEnabled(estado)
        
    def inicio_test(self):
        try:
            self.serial.readyRead.disconnect()
        except TypeError:
            pass

        num_elect = self.num_electrodos.value()
        elect_inicial = self.electrodo_inicial.value()
        elect_final = self.electrodo_final.value()
        elect_unico = self.electrodo_unico.value()

        if ((elect_inicial > num_elect) or (elect_final > num_elect)):
            QtWidgets.QMessageBox.warning(self, "Warning", "Electrode range exceeds array length.")
            return
        elif (elect_inicial > elect_final):
            QtWidgets.QMessageBox.warning(self, "Warning", "End electrode must be ≥ start electrode.")
            return
        elif elect_unico > num_elect:
            QtWidgets.QMessageBox.warning(self, "Warning", "Selected electrode is out of array range.")
            return

        if self.btn_test_todo.isChecked():
            self.rango_test = list(range(1, num_elect + 1))
        elif self.btn_test_rango.isChecked():
            self.rango_test = list(range(elect_inicial, elect_final + 1))
        elif self.btn_test_uno.isChecked():
            self.rango_test = [elect_unico]
        else:
            return

        self.idx_test = 0
        self.test_en_curso = True

        self._enviar_siguiente_test()



    def _enviar_siguiente_test(self):
        if not self.test_en_curso:
            return

        if self.idx_test >= len(self.rango_test):
            self.consola_test.appendPlainText("Test completed")
            print("Test completed")
            return

        i = self.rango_test[self.idx_test]
        self.enviar_test(i)

    


    def enviar_test(self, i):
        id = f"{i:03d}"
        info = f"TEST,{id}"

        # Delay de 1 segundo antes de enviar
        QTimer.singleShot(100, lambda: self._enviar_test_con_delay(info))

    def _enviar_test_con_delay(self, info):
        self.send_data(info)
        self.consola_test.appendPlainText(f"Sent: {info}")
        print(f"Sent: {info}")

        self.serial.clear(QSerialPort.Input)

        try:
            self.serial.readyRead.disconnect()
        except TypeError:
            pass

        self.serial.readyRead.connect(self.read_data_test)

        # Timeout de seguridad (por electrodo)
        self.timer_timeout = QTimer(self)
        self.timer_timeout.setSingleShot(True)
        self.timer_timeout.timeout.connect(self._timeout_test)
        self.timer_timeout.start(6000)  # ms



    def det_test(self):
        self.test_en_curso = False
        try:
            self.serial.readyRead.disconnect()
        except:
            pass

        self.consola_test.appendPlainText("Test stopped by user.")
        print("Test stopped by user.")


    def read_data_test(self):
        if not self.serial.canReadLine():
            return

        rx = self.serial.readLine()
        line = str(rx, 'utf-8').strip()

        print("RX:", line)
        self.consola_test.appendPlainText(f"RX: {line}")

        if hasattr(self, "timer_timeout"):
            self.timer_timeout.stop()

        # 🔑 AVANZAR SOLO CUANDO LLEGA RESPUESTA
        self.idx_test += 1

        QTimer.singleShot(100, self._enviar_siguiente_test)


    def _timeout_test(self):
        i = self.rango_test[self.idx_test]
        self.consola_test.appendPlainText(f"{i:03d} → Timeout")
        print(f"{i:03d} → Timeout")

        self.idx_test += 1
        self._enviar_siguiente_test()
