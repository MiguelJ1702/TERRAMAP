# =======================
# IMPORTS
# =======================
import sqlite3, csv
from PySide6 import QtCore, QtWidgets
from PySide6.QtSerialPort import QSerialPortInfo
from PySide6.QtCore import QIODevice
from openpyxl import Workbook

# =======================
# MIXINS
# =======================
class Adquisicion:
    def CambiarEstadoDatoTendido(self, estado):
        self.num_tendido_adq.setEnabled(estado)
        self.num_dato_adq.setEnabled(estado)
        
    def read_ports(self):
        portList = []
        ports = QSerialPortInfo().availablePorts()
        for i in ports:
            portList.append(i.portName())
        
        self.puerto_serial.clear()
        self.puerto_serial.addItems(portList)

    def tendido(self):
        self.configuraciones = ['Wenner', 'Schlumberger', 'Dipolo-Dipolo']
        
        self.conf_electrodica.addItems(self.configuraciones)
        self.conf_electrodica.setCurrentText('Wenner')

    def serial_connect(self):
        self.serial.waitForReadyRead(100)
        self.port = self.puerto_serial.currentText()
        self.baud = '115200'
        self.serial.setBaudRate(int(self.baud))
        self.serial.setPortName(self.port)

        try:
            if self.serial.open(QIODevice.ReadWrite):
                # 👇 Activar líneas de control como hace el Arduino IDE
                self.serial.setDataTerminalReady(True)
                self.serial.setRequestToSend(True)
                QtWidgets.QMessageBox.information(self, "Connection established", f"Connected to port {self.port} at {self.baud} baud.")
            else:
                raise Exception("Could not open the port.")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Connection error", f"Could not establish the connection.\n\nDetails:\n{e}")

    def iniciar(self):
        try:
            self.serial.readyRead.disconnect()
        except TypeError:
            pass  # No estaba conectado aún
        
        # 👇 Estado global de adquisición
        self.adquisicion_pausada = False
        self.dato_pendiente = None

        self.conf = self.conf_electrodica.currentText()
        self.num_elect = self.num_electrodos.value()
        self.sep = self.sep_interelectrodica.value()
        self.promedio = self.promedio_medidas.value()
        self.numDatoAdq = self.num_dato_adq.value()
        self.numTendidoAdq = self.num_tendido_adq.value()

        if self.conf == "Wenner":
            self.iniciar_adquisicion_wenner()
        elif self.conf == "Schlumberger":
            self.iniciar_adquisicion_schlumberger()
        elif self.conf == "Dipolo-Dipolo":
            self.iniciar_adquisicion_dipolo()

    def pausar(self):
        if hasattr(self, "timer") and self.timer.isActive():
            self.timer.stop()

        self.adquisicion_pausada = True
        print("⏸ Acquisition paused")
        QtWidgets.QMessageBox.information(self, "Acquisition paused", "Data acquisition has been paused. Click 'Resume' to continue.")

    def reanudar(self):
        if not self.adquisicion_pausada:
            return

        self.adquisicion_pausada = False
        print("▶ Acquisition resumed")

        # 👇 Procesar dato pendiente si existe
        if self.dato_pendiente is not None:
            print("▶ Processing pending data after resuming")
            self._procesar_dato(self.dato_pendiente)
            self.dato_pendiente = None

        if hasattr(self, "timer"):
            self.timer.start(10)


    def inicializar_bd(self):
        self.conexion = sqlite3.connect("base_datos.db")
        self.cursor = self.conexion.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS datos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dato INTEGER,
                x REAL,
                a REAL,
                k REAL,
                v REAL,
                i REAL,
                r REAL,
                rho REAL
            )
        """)

        self.conexion.commit()
    
    def actualizar_tabla_desde_bd(self):
        self.cursor.execute("""
            SELECT dato, x, a, k, v, i, r, rho
            FROM datos
            ORDER BY id DESC
            LIMIT 1
        """)
        
        fila = self.cursor.fetchone()
        if not fila:
            return
        
        # Convertir la fila a lista para facilitar su manipulación
        datos = list(fila)
        
        # Extraer identificadores (tendido y dato)
        try:
            dato_num = int(datos[0])  # número de dato (columna 0)
            a_val = float(datos[2])   # 'a' corresponde al tendido (columna 2)
        except:
            dato_num = -1
            a_val = -1
        
        # Buscar si ya existe esa combinación de tendido y dato
        fila_existente = None
        for r in range(self.tabla.rowCount()):
            celda_dato = self.tabla.item(r, 0)
            celda_a = self.tabla.item(r, 2)
            if celda_dato and celda_a:
                try:
                    if int(celda_dato.text()) == dato_num and float(celda_a.text()) == a_val:
                        fila_existente = r
                        break
                except:
                    pass
        
        if fila_existente is not None:
            # ✅ Actualizar fila existente
            for col, valor in enumerate(datos):
                self.tabla.setItem(fila_existente, col, QtWidgets.QTableWidgetItem(str(valor)))
            print(f"Updated spread={a_val}, data={dato_num} in row {fila_existente}")
        else:
            # ➕ Insertar Encabezado de tendido si es el primer dato del tendido
            if dato_num == 1:
                # Calcular el número de tendido (asumiendo que self.sep existe)
                try:
                    tendido_num = int(a_val / self.sep) if hasattr(self, 'sep') else int(a_val)
                except:
                    tendido_num = int(a_val)
                
                InfoTendido = [f"Spread {tendido_num}", '--', '--', '--', '--', '--', '--', '--']
                row = self.tabla.rowCount()
                self.tabla.insertRow(row)
                for col, valor in enumerate(InfoTendido):
                    self.tabla.setItem(row, col, QtWidgets.QTableWidgetItem(valor))
            
            # ➕ Insertar nueva fila si no existe
            row = self.tabla.rowCount()
            self.tabla.insertRow(row)
            for col, valor in enumerate(datos):
                self.tabla.setItem(row, col, QtWidgets.QTableWidgetItem(str(valor)))
            print(f"Added new data spread={a_val}, data={dato_num} in row {row}")
        
        # 🔄 Actualizar interfaz inmediatamente
        QtWidgets.QApplication.processEvents()

    def cargar_tabla(self):
        try:
            conexion = sqlite3.connect('base_datos.db')
            cursor = conexion.cursor()
            self.cursor.execute("SELECT dato, x, a, k, v, i, r, rho FROM datos")
            registros = cursor.fetchall()
            self.tabla.setRowCount(0)
            for row_data in registros:
                row = self.tabla.rowCount()
                self.tabla.insertRow(row)
                for col, dato in enumerate(row_data):
                    self.tabla.setItem(row, col, QtWidgets.QTableWidgetItem(str(dato)))
            conexion.close()
        except Exception as e:
            print(f"Error loading table: {e}")

    def limpiar_tabla(self):
        self.tabla.setRowCount(0)

    def send_data(self, data):
        data = data +',\n'
        print(data)
        if self.serial.isOpen():
            self.serial.write(data.encode())   
            self.serial.flush()  # Asegurar que se envía


    def exportar_datos(self):
        if self.tabla.rowCount() == 0:
            QtWidgets.QMessageBox.warning(self, "Warning", "No data to export")
            return

        menu = QtWidgets.QMenu(self)

        xlsx_action = menu.addAction("Export to Excel format (.xlsx)")
        res2dinv_action = menu.addAction("Export to Res2DInv format (.txt)")
        formato_general = menu.addAction("Export to General format (.txt)")
        csv_action = menu.addAction("Export to CSV format (.csv)")

        action = menu.exec_(
            self.boton_guardar.mapToGlobal(
                QtCore.QPoint(0, self.boton_guardar.height())
            )
        )

        if action == csv_action:
            self.exportar_csv()
        elif action == xlsx_action:
            self.exportar_xlsx()
        elif action == res2dinv_action:
            self.exportar_res2dinv()
        elif action == formato_general:
            self.exportar_formato_general()



    def exportar_xlsx(self):
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "Save as Excel",
            "",
            "Excel Files (*.xlsx)"
        )

        if not path:
            return

        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "Datos"

            # ---- Encabezados ----
            headers = []
            for col in range(self.tabla.columnCount()):
                header_item = self.tabla.horizontalHeaderItem(col)
                headers.append(header_item.text() if header_item else "")
            ws.append(headers)

            # ---- Datos ----
            for row in range(self.tabla.rowCount()):
                fila = []
                for col in range(self.tabla.columnCount()):
                    item = self.tabla.item(row, col)
                    if item:
                        texto = item.text()
                        # Intentar convertir a número
                        try:
                            texto = float(texto)
                        except ValueError:
                            pass
                        fila.append(texto)
                    else:
                        fila.append("")
                ws.append(fila)

            wb.save(path)

            QtWidgets.QMessageBox.information(
                self,
                "Success",
                "Data successfully exported to Excel (.xlsx)."
            )

        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error",
                f"Failed to export the Excel file:\n{e}"
            )

    def exportar_csv(self):
        """Exportar datos en formato CSV (método original)"""
        path, _ = QtWidgets.QFileDialog.getSaveFileName(self, "Save as CSV", "", "CSV Files (*.csv)")
        if path:
            try:
                with open(path, mode='w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    # Escribir encabezados
                    headers = []
                    for column in range(self.tabla.columnCount()):
                        headers.append(self.tabla.horizontalHeaderItem(column).text())
                    writer.writerow(headers)

                    # Escribir datos fila por fila
                    for row in range(self.tabla.rowCount()):
                        row_data = []
                        for column in range(self.tabla.columnCount()):
                            item = self.tabla.item(row, column)
                            row_data.append(item.text() if item else '')
                        writer.writerow(row_data)

                QtWidgets.QMessageBox.information(self, "Success", "Data successfully saved in CSV format.")
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, "Error", f"Failed to export the CSV file:\n{e}")

    def exportar_res2dinv(self):
        """Exportar datos en formato RES2DINV para Wenner"""
        # Verificar que la configuración sea Wenner
                
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Save as Res2DInv", "", "Text Files (*.txt)"
        )
        if not path:
            return

        try:

            if self.conf == "Wenner":
                num_datos = 0
                i = 1
                while 3*i <= self.num_elect:
                    num_datos += (self.num_elect - 3*i)
                    i += 1

                with open(path, 'w', encoding='utf-8') as file:
                    # Encabezado RES2DINV
                    file.write("TerraMap - Wenner Resistivity Data\n")
                    file.write(f"{self.sep}\n")
                    file.write("1\n")  # Configuración Wenner
                    file.write(f"{num_datos}\n")
                    file.write("0\n")
                    file.write("0\n")

                    # Escribir datos: X, a, rho
                    for row in range(self.tabla.rowCount()):
                        try:
                            x_item = self.tabla.item(row, 1)  # X (m)
                            a_item = self.tabla.item(row, 2)  # a (m)
                            rho_item = self.tabla.item(row, 7)  # ρ (Ωm)

                            if not x_item or not a_item or not rho_item:
                                continue

                            x_val = x_item.text().strip()
                            a_val = a_item.text().strip()
                            rho_val = rho_item.text().strip()

                            # Ignorar filas vacías o con '--'
                            if '--' in (x_val, a_val, rho_val) or '' in (x_val, a_val, rho_val):
                                continue

                            # Convertir a float y formatear con una cifra decimal
                            x = float(x_val)
                            a = float(a_val)
                            rho = float(rho_val)
                            file.write(f"{x:.2f}\t{a:.2f}\t{rho:.4f}\n")

                        except ValueError:
                            print(f"Error processing row {row + 1}: invalid values")
                            continue
                        except Exception as e:
                            print(f"Error processing row {row + 1}: {e}")
                            continue

                    # Final de archivo RES2DINV
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")

            elif self.conf == "Schlumberger":
                num_datos = 0
                i = 0
                while (2*i + 3) <= self.num_elect:
                    num_datos += (self.num_elect - 2*i - 3)
                    i += 1

                with open(path, 'w', encoding='utf-8') as file:
                    # Encabezado RES2DINV
                    file.write("TerraMap - Schlumberger Resistivity Data\n")
                    file.write(f"{self.sep}\n")
                    file.write("7\n")  # Configuración Schlumberger
                    file.write(f"{num_datos}\n")
                    file.write("0\n")
                    file.write("0\n")

                    # Escribir datos: X, a, rho
                    for row in range(self.tabla.rowCount()):
                        try:
                            x_item = self.tabla.item(row, 1)  # X (m)
                            a_item = self.tabla.item(row, 2)  # a (m)
                            rho_item = self.tabla.item(row, 7)  # ρ (Ωm)

                            if not x_item or not a_item or not rho_item:
                                continue

                            x_val = x_item.text().strip()
                            a_val = a_item.text().strip()
                            rho_val = rho_item.text().strip()

                            # Ignorar filas vacías o con '--'
                            if '--' in (x_val, a_val, rho_val) or '' in (x_val, a_val, rho_val):
                                continue

                            # Convertir a float y formatear con una cifra decimal
                            x = float(x_val)
                            a = float(a_val)
                            n = a/self.sep  # Calcular n para Schlumberger
                            rho = float(rho_val)
                            file.write(f"{x:.2f}\t{self.sep:.2f}\t{n:.0f}\t{rho:.4f}\n")

                        except ValueError:
                            print(f"Error processing row {row + 1}: invalid values")
                            continue
                        except Exception as e:
                            print(f"Error processing row {row + 1}: {e}")
                            continue

                    # Final de archivo RES2DINV
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")

            elif self.conf == "Dipolo-Dipolo":
                num_datos = 0
                i = 0
                while (i + 3) <= self.num_elect:
                    num_datos += (self.num_elect - i - 3)
                    i += 1

                with open(path, 'w', encoding='utf-8') as file:
                    # Encabezado RES2DINV
                    file.write("TerraMap - Dipolo-Dipolo Resistivity Data\n")
                    file.write(f"{self.sep}\n")
                    file.write("3\n")  # Configuración Dipolo-Dipolo
                    file.write(f"{num_datos}\n")
                    file.write("0\n")
                    file.write("0\n")

                    # Escribir datos: X, a, rho
                    for row in range(self.tabla.rowCount()):
                        try:
                            x_item = self.tabla.item(row, 1)  # X (m)
                            a_item = self.tabla.item(row, 2)  # a (m)
                            rho_item = self.tabla.item(row, 7)  # ρ (Ωm)

                            if not x_item or not a_item or not rho_item:
                                continue

                            x_val = x_item.text().strip()
                            a_val = a_item.text().strip()
                            rho_val = rho_item.text().strip()

                            # Ignorar filas vacías o con '--'
                            if '--' in (x_val, a_val, rho_val) or '' in (x_val, a_val, rho_val):
                                continue

                            # Convertir a float y formatear con una cifra decimal
                            x = float(x_val)
                            a = float(a_val)
                            n = a/self.sep # Calcular n para Dipolo-Dipolo
                            rho = float(rho_val)
                            file.write(f"{x:.2f}\t{self.sep:.2f}\t{n:.0f}\t{rho:.4f}\n")

                        except ValueError:
                            print(f"Error processing row {row + 1}: invalid values")
                            continue
                        except Exception as e:
                            print(f"Error processing row {row + 1}: {e}")
                            continue

                    # Final de archivo RES2DINV
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")


            QtWidgets.QMessageBox.information(
                self,
                "Success",
                f"Data successfully exported in Res2DInv format:\n{path}"
            )

        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error",
                f"Failed to export Res2DInv file:\n{e}"
            )

    def exportar_formato_general(self):
        """Exportar datos en formato General para cualquier configuración"""
        
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Guardar archivo Formato General", "", "Archivos de texto (*.txt)"
        )
        if not path:
            return

        try:
            if self.conf == "Wenner":
                num_datos = 0
                i = 1
                while 3*i <= self.num_elect:
                    num_datos += (self.num_elect - 3*i)
                    i += 1
                with open(path, 'w', encoding='utf-8') as file:
                    # Encabezado RES2DINV
                    file.write("TerraMap - Wenner Resistivity Data\n")
                    file.write(f"{self.sep}\n")
                    file.write("11\n")  # formato general para cualquier configuración
                    file.write("1\n")  # arreglo wenner
                    file.write("Type of measurement (0=app. resistivity,1=resistance)\n") # Cabecera
                    file.write("0\n")
                    file.write(f"{num_datos}\n")
                    file.write("1\n")
                    file.write("0\n")

                    # Escribir datos: X, a, rho
                    for row in range(self.tabla.rowCount()):
                        try:
                            x_item = self.tabla.item(row, 1)  # X (m)
                            a_item = self.tabla.item(row, 2)  # a (m)
                            rho_item = self.tabla.item(row, 7)  # ρ (Ωm)

                            if not x_item or not a_item or not rho_item:
                                continue

                            x_val = x_item.text().strip()
                            a_val = a_item.text().strip()
                            rho_val = rho_item.text().strip()

                            # Ignorar filas vacías o con '--'
                            if '--' in (x_val, a_val, rho_val) or '' in (x_val, a_val, rho_val):
                                continue

                            # Convertir a float y formatear con una cifra decimal
                            x = float(x_val)
                            a = float(a_val)
                            rho = float(rho_val)
                            file.write(f"4\t{x:.2f}\t0.00\t{x+3*a:.2f}\t0.00\t{x+a:.2f}\t0.00\t{x+2*a:.2f}\t0.00\t{rho:.4f}\n")

                        except ValueError:
                            print(f"Error processing row {row + 1}: invalid values")
                            continue
                        except Exception as e:
                            print(f"Error processing row {row + 1}: {e}")
                            continue

                    # Final de archivo RES2DINV
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
            
            elif self.conf == "Schlumberger":
                num_datos = 0
                i = 0
                while (2*i + 3) <= self.num_elect:
                    num_datos += (self.num_elect - 2*i - 3)
                    i += 1
                with open(path, 'w', encoding='utf-8') as file:
                    # Encabezado RES2DINV
                    file.write("TerraMap - Schlumberger Resistivity Data\n")
                    file.write(f"{self.sep}\n")
                    file.write("11\n")  # formato general para cualquier configuración
                    file.write("7\n")  # arreglo schlumberger
                    file.write("Type of measurement (0=app. resistivity,1=resistance)\n") # Cabecera
                    file.write("0\n")
                    file.write(f"{num_datos}\n")
                    file.write("1\n")
                    file.write("0\n")

                    # Escribir datos: X, a, rho
                    for row in range(self.tabla.rowCount()):
                        try:
                            x_item = self.tabla.item(row, 1)  # X (m)
                            a_item = self.tabla.item(row, 2)  # a (m)
                            rho_item = self.tabla.item(row, 7)  # ρ (Ωm)

                            if not x_item or not a_item or not rho_item:
                                continue

                            x_val = x_item.text().strip()
                            a_val = a_item.text().strip()
                            rho_val = rho_item.text().strip()

                            # Ignorar filas vacías o con '--'
                            if '--' in (x_val, a_val, rho_val) or '' in (x_val, a_val, rho_val):
                                continue

                            # Convertir a float y formatear con una cifra decimal
                            x = float(x_val)
                            a = float(a_val)
                            rho = float(rho_val)
                            file.write(f"4\t{x:.2f}\t0.00\t{x+2*a+self.sep:.2f}\t0.00\t{x+a:.2f}\t0.00\t{x+a+self.sep:.2f}\t0.00\t{rho:.4f}\n")

                        except ValueError:
                            print(f"Error processing row {row + 1}: invalid values")
                            continue
                        except Exception as e:
                            print(f"Error processing row {row + 1}: {e}")
                            continue

                    # Final de archivo RES2DINV
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")

            elif self.conf == "Dipolo-Dipolo":
                num_datos = 0
                i = 0
                while (i + 3) <= self.num_elect:
                    num_datos += (self.num_elect - i - 3)
                    i += 1
                with open(path, 'w', encoding='utf-8') as file:
                    # Encabezado RES2DINV
                    file.write("TerraMap - Dipole-Dipole Resistivity Data\n")
                    file.write(f"{self.sep}\n")
                    file.write("11\n")  # formato general para cualquier configuración
                    file.write("3\n")  # arreglo dipolo
                    file.write("Type of measurement (0=app. resistivity,1=resistance)\n") # Cabecera
                    file.write("0\n")
                    file.write(f"{num_datos}\n")
                    file.write("1\n")
                    file.write("0\n")

                    # Escribir datos: X, a, rho
                    for row in range(self.tabla.rowCount()):
                        try:
                            x_item = self.tabla.item(row, 1)  # X (m)
                            a_item = self.tabla.item(row, 2)  # a (m)
                            rho_item = self.tabla.item(row, 7)  # ρ (Ωm)

                            if not x_item or not a_item or not rho_item:
                                continue

                            x_val = x_item.text().strip()
                            a_val = a_item.text().strip()
                            rho_val = rho_item.text().strip()

                            # Ignorar filas vacías o con '--'
                            if '--' in (x_val, a_val, rho_val) or '' in (x_val, a_val, rho_val):
                                continue

                            # Convertir a float y formatear con una cifra decimal
                            x = float(x_val)
                            a = float(a_val)
                            rho = float(rho_val)
                            file.write(f"4\t{x:.2f}\t0.00\t{x+self.sep:.2f}\t0.00\t{x+a+2*self.sep:.2f}\t0.00\t{x+a+self.sep:.2f}\t0.00\t{rho:.4f}\n")

                        except ValueError:
                            print(f"Error processing row {row + 1}: invalid values")
                            continue
                        except Exception as e:
                            print(f"Error processing row {row + 1}: {e}")
                            continue

                    # Final de archivo RES2DINV
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")
                    file.write("0\n")

            QtWidgets.QMessageBox.information(
                self,
                "Success",
                f"Data successfully exported in Res2DInv format:\n{path}"
            )

        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error",
                f"Failed to export Res2DInv file:\n{e}"
            )