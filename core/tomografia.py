# =======================
# IMPORTS
# =======================
import numpy as np
import scipy.stats
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.transforms as transforms
import pygimli as pg
from pygimli.physics import ert
from pygimli.physics.ert import show, ERTManager, createGeometricFactors, estimateError
from PySide6 import QtWidgets, QtCore
from PySide6.QtWidgets import QFileDialog
from PySide6.QtCore import QThread, Signal

class TomographyWorker(QThread):
    finished = Signal(object, object, float)  # data, mgr, profundidad_max
    error = Signal(str)
    progress = Signal(str)
    log = Signal(str)

    def __init__(self, archivo_txt, conf, refi, sep, titulo):
        super().__init__()
        self.archivo_txt = archivo_txt
        self.conf = conf
        self.refi = refi
        self.sep = sep
        self.titulo = titulo

    def run(self):
        try:
            self.progress.emit("Loading data...")
            data = ert.load(self.archivo_txt, verbose=False)

            self.progress.emit("Calculating parameters...")
            
            niveles_reales = np.unique(data['m'] - data['a'])
            num_tendidos = len(niveles_reales)

            profundidad_max = 0
            
            if self.conf == "Wenner":
                profundidad_max = 0.173 * 3 * (num_tendidos + 1) * self.sep

            elif self.conf == "Schlumberger":
                profundidad_max = 0.21 * 2*(num_tendidos + 1) * self.sep
            
            elif self.conf == "Dipolo-Dipolo":
                profundidad_max = 0.305 * (num_tendidos + 3) * self.sep

            if profundidad_max == 0:
                profundidad_max = 10.0

            if self.refi == 'Coarse':
                longitudHcelda = self.sep
                nodos = 0.3
            elif self.refi == 'Intermediate':
                longitudHcelda = self.sep / 4
                nodos = self.sep / 4
            elif self.refi == 'Fine':
                longitudHcelda = self.sep / 10
                nodos = self.sep / 10

            self.progress.emit("Calculating geometric factors...")
            data['k'] = createGeometricFactors(data, numerical=True)
            data['err'] = estimateError(data, relativeError=0.03, absoluteUError=1e-4)

            self.progress.emit("Performing inversion...")
            mgr = ERTManager(sr=False, verbose=False)
            mgr.invert(
                data,
                lam=10,
                verbose=False,
                paraDX=nodos,
                paraMaxCellSize=longitudHcelda,
                paraDepth=profundidad_max,
                quality=33.6
            )

            self.finished.emit(data, mgr, profundidad_max)

        except Exception as e:
            self.error.emit(f"Processing error: {str(e)}")

class ERT:
    def __init__(self):
        self.worker = None
        self.processing = False

    def seleccionar_archivo_txt(self):
        archivo, _ = QFileDialog.getOpenFileName(
            self, "Select resistivity file", "", "Text files (*.txt);;DAT Files (*.dat);;All files (*)"
        )
        if archivo:
            self.archivo_txt = archivo
            QtWidgets.QMessageBox.information(self, "File loaded", f"File selected:\n{archivo}")

    def refinamiento(self):
        self.refinado = ['Coarse', 'Intermediate', 'Fine']
        self.lista_refinado.addItems(self.refinado)
        self.lista_refinado.setCurrentText('Coarse')

    def generar_tomografia(self):
        if not hasattr(self, 'archivo_txt') or not self.archivo_txt:
            QtWidgets.QMessageBox.warning(self, "Warning", "Please import a file first")
            return

        if self.processing:
            QtWidgets.QMessageBox.warning(self, "Warning", "Processing already in progress")
            return

        # Deshabilitar botones durante el procesamiento
        self.set_processing_ui_state(False)
        self.processing = True

        # -----------------------------
        # Leer header manualmente
        # -----------------------------
        with open(self.archivo_txt, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        titulo = lines[0].strip() # toma la primera fila
        sep = float(lines[1].split()[0])  # toma la segunda fila, primera columna
        codigo_conf = int(lines[2].split()[0])  # toma la tercera fila, primera columna

        conf_map = {1: "Wenner", 7: "Schlumberger", 3: "Dipolo-Dipolo", 11: "General"}
        conf = conf_map.get(codigo_conf, "Unknown")

        if conf == "General":
            codigo_conf = int(lines[3].split()[0])  # toma la cuarta fila, primera columna
            conf = conf_map.get(codigo_conf, "Unknown")

        # 🔴 Validación final
        if conf == "Unknown":
            QtWidgets.QMessageBox.critical(
                self,
                "Error",
                "The electrode configuration is not defined."
            )
            self.set_processing_ui_state(True)
            self.processing = False
            return  # Cancela la inversión
        
        refi = self.lista_refinado.currentText()

        # ==============================
        # CARGAR DATA SOLO PARA INFO
        # ==============================
        try:
            data_preview = ert.load(self.archivo_txt, verbose=False)

            xpos = pg.x(data_preview)
            xpos_min = min(xpos)
            xpos_max = max(xpos)
            num_electrodos = data_preview.sensorCount()
            niveles_reales = np.unique(data_preview['m'] - data_preview['a'])
            num_tendidos = len(niveles_reales)
            num_datos = data_preview.size()

        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error",
                f"Could not read file:\n{str(e)}"
            )
            self.set_processing_ui_state(True)
            self.processing = False
            return
        
        mensaje = (
            f"{titulo}\n\n"
            f"Electrode spacing: {sep} m\n"
            f"Array: {conf}\n"
            f"Total number of datum points: {num_datos}\n"
            f"Total number of data levels: {num_tendidos}\n"
            f"Total number of electrodes: {num_electrodos}\n"
            f"First electrode is located at: {xpos_min} m\n"
            f"Last electrode is located at: {xpos_max} m\n\n"
            f"Do you want to start the inversion?"
        )

        respuesta = QtWidgets.QMessageBox.question(
            self,
            "Survey Information",
            mensaje,
            QtWidgets.QMessageBox.Ok | QtWidgets.QMessageBox.Cancel
        )

        if respuesta == QtWidgets.QMessageBox.Cancel:
            self.set_processing_ui_state(True)
            self.processing = False
            return

        self.sep_actual = sep
        self.titulo_actual = titulo         

        # Crear y configurar el worker
        self.worker = TomographyWorker(self.archivo_txt, conf, refi, sep, titulo)
        self.worker.finished.connect(self.on_tomography_finished)
        self.worker.error.connect(self.on_tomography_error)
        self.worker.progress.connect(self.update_progress_status)
        self.worker.log.connect(self.log_tomografia)
        
        # Crear y mostrar un diálogo de progreso
        self.progress_dialog = QtWidgets.QProgressDialog(
            "Generating tomography...", "Cancel", 0, 0, self
        )
        self.progress_dialog.setWindowTitle("Processing")
        self.progress_dialog.setWindowModality(QtCore.Qt.WindowModal)
        self.progress_dialog.canceled.connect(self.cancel_processing)
        self.progress_dialog.show()

        # Iniciar el worker
        self.worker.start()

    def cancel_processing(self):
        if self.worker and self.worker.isRunning():
            self.worker.terminate()
            self.worker.wait()
        self.set_processing_ui_state(True)
        self.processing = False
        self.progress_dialog.close()

    def on_tomography_finished(self, data, mgr, profundidad_max):
        self.progress_dialog.close()
        self.set_processing_ui_state(True)
        self.processing = False
        
        # Mostrar resultados
        self.mostrar_tomografias_en_gui(data, mgr, profundidad_max)
        QtWidgets.QMessageBox.information(self, "Completed", "Tomography generated successfully")

    def on_tomography_error(self, error_message):
        self.progress_dialog.close()
        self.set_processing_ui_state(True)
        self.processing = False
        QtWidgets.QMessageBox.critical(self, "Error", error_message)

    def update_progress_status(self, message):
        if hasattr(self, 'progress_dialog'):
            self.progress_dialog.setLabelText(message)

    def set_processing_ui_state(self, enabled):
        """Habilitar/deshabilitar controles de UI durante el procesamiento"""
        self.importar_datos.setEnabled(enabled)
        self.iniciar_inversion.setEnabled(enabled)
        self.guardar_tomografia.setEnabled(enabled)
        self.lista_refinado.setEnabled(enabled)
  
    def mostrar_tomografias_en_gui(self, data, mgr, profundidad_max):
        # Limpiar contenido anterior del layout
        for i in reversed(range(self.scroll_layout.count())):
            widget = self.scroll_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # ======= RESISTIVIDAD APARENTE (MEDIDA + MODELO) =======
        self.fig_aparente = Figure(figsize=(10, 6))

        ax_obs = self.fig_aparente.add_subplot(211)  # Medida
        ax_cal = self.fig_aparente.add_subplot(212, sharex=ax_obs)  # Calculada

        # ---- Medida ----
        show(
            data,
            ax=ax_obs,
            cMin=np.min(data['rhoa']),
            cMax=np.max(data['rhoa']),
            colorBar=True
        )
        plt.close()  # 🔒 Cierra figuras internas de pygimli

        fig1 = ax_obs.figure
        cax1 = fig1.axes[-1]   # colorbar
        cax1.set_xlabel(r"Apparent Resistivity ($\Omega$m)")

        # --- TITULO PRINCIPAL CENTRADO ARRIBA ---
        ax_obs.set_title(self.titulo_actual,
                        fontsize=12, weight='bold', y=1.05)

        # --- TEXTO IZQUIERDA (iteraciones) ---
        ax_obs.text(
            0.0, 1.0,
            'Measured Apparent Resistivity Pseudosection',
            transform=ax_obs.transAxes,
            fontsize=9,
            ha='left'
        )

        ax_obs.set_xlabel("Distance (m)")

        # ---- Resistividad aparente calculada (modelo) ----
        data_calc = data.copy()
        data_calc['rhoa'] = mgr.inv.response

        show(
            data_calc,
            ax=ax_cal,
            cMin=np.min(data['rhoa']),
            cMax=np.max(data['rhoa']),
            colorBar=False
        )
        plt.close()  # 🔒 Cierra figuras internas de pygimli

        # --- TITULO PRINCIPAL CENTRADO ARRIBA ---
        ax_cal.set_title(self.titulo_actual,
                        fontsize=12, weight='bold', y=1.05)

        # --- TEXTO IZQUIERDA (iteraciones) ---
        ax_cal.text(
            0.0, 1.0,
            'Calculated Apparent Resistivity Pseudosection',
            transform=ax_cal.transAxes,
            fontsize=9,
            ha='left'
        )

        ax_cal.set_xlabel("Distance (m)")

        self.fig_aparente.tight_layout()

        canvas1 = FigureCanvas(self.fig_aparente)
        canvas1.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Preferred
        )
        canvas1.draw()
        dpi = self.fig_aparente.dpi
        altura_pixels = self.fig_aparente.get_size_inches()[1] * dpi
        canvas1.setMinimumHeight(int(altura_pixels))

        self.scroll_layout.addWidget(canvas1)


        # ======= TOMOGRAFÍA INVERTIDA =======

        self.fig_invertida = Figure(figsize=(10, 4))  # Ajusta altura según lo que necesites
        ax2 = self.fig_invertida.add_subplot(111)
        mgr.showResult(ax=ax2, colorBar=True)

        # 🔑 obtener la figura y la colorbar
        fig2 = ax2.figure
        cax2 = fig2.axes[-1]   # la última axes es la colorbar

        # Cambiar etiqueta (estaba en inglés)
        cax2.set_xlabel(r"Resistivity ($\Omega$m)")

        # Limitar profundidad si se da
        if profundidad_max is not None:
            ax2.set_ylim(-profundidad_max, 0)

        # --- TITULO PRINCIPAL CENTRADO ARRIBA ---
        ax2.text(
            0.5, 1.2,
            self.titulo_actual,
            transform=ax2.transAxes,
            fontsize=12,
            weight='bold',
            ha='center'
        )

        # --- TEXTO IZQUIERDA (iteraciones) ---
        ax2.text(
            0.0, 1.05,
            f"Iterations: {mgr.inv.iter}   |   Abs. RMS = {mgr.inv.absrms():.2f} %",
            transform=ax2.transAxes,
            fontsize=9,
            ha='left'
        )

        # --- TEXTO DERECHA ---
        ax2.text(
            1.0, 1.05,
            "Inverse Model Resistivity Section",
            transform=ax2.transAxes,
            fontsize=9,
            ha='right'
        )

        ax2.set_ylabel("Depth (m)")
        ax2.set_xlabel("Distance (m)")
        
        self.fig_invertida.tight_layout()

        canvas2 = FigureCanvas(self.fig_invertida)
        canvas2.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Preferred
        )
        canvas2.draw()  # 🔧 Forzar que se renderice el título

        dpi = self.fig_invertida.dpi
        altura_pixels = self.fig_invertida.get_size_inches()[1] * dpi
        canvas2.setMinimumHeight(int(altura_pixels))

        self.scroll_layout.addWidget(canvas2)



        # ======= TOMOGRAFÍA INVERTIDA PUNTOS =======
        res_points = pg.core.cellDataToPointData(mgr.paraDomain, mgr.model)
        rmin = min(mgr.model)
        rmax = max(mgr.model)

        self.fig_invertida_suavizada = Figure(figsize=(10, 4))
        ax3 = self.fig_invertida_suavizada.add_subplot(111)

        ax3, cbar = pg.show(
            mgr.paraDomain,
            res_points,
            ax=ax3,
            nLevs=12,
            cMin=rmin,
            cMax=rmax,
            cMap="RdYlBu_r",
            logScale=True,
            linewidths=.5,
            colorBar=True
        )

        pg.viewer.mpl.drawSensors(ax3, data.sensorPositions(), 
                                sm='o', diam=self.sep_actual/3, color='m', alpha=1)
        
        # --- TITULO PRINCIPAL CENTRADO ARRIBA ---
        ax3.text(
            0.5, 1.2,
            self.titulo_actual,
            transform=ax3.transAxes,
            fontsize=12,
            weight='bold',
            ha='center'
        )

        # --- TEXTO IZQUIERDA (iteraciones) ---
        ax3.text(
            0.0, 1.05,
            f"Iterations: {mgr.inv.iter}   |   Abs. RMS = {mgr.inv.absrms():.2f} %",
            transform=ax3.transAxes,
            fontsize=9,
            ha='left'
        )

        # --- TEXTO DERECHA ---
        ax3.text(
            1.0, 1.05,
            "Inverse Model Resistivity Section",
            transform=ax3.transAxes,
            fontsize=9,
            ha='right'
        )

        ax3.set_ylabel('Depth (m)')
        ax3.set_xlabel('Distance (m)')
        # ax.set_aspect(aspect=1)
        cbar.set_label('Resistivity ($\Omega$m)')

        self.fig_invertida_suavizada.tight_layout()

        canvas3 = FigureCanvas(self.fig_invertida_suavizada)
        canvas3.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Preferred
        )
        canvas3.draw()

        dpi = self.fig_invertida_suavizada.dpi
        altura_pixels = self.fig_invertida_suavizada.get_size_inches()[1] * dpi
        canvas3.setMinimumHeight(int(altura_pixels))

        self.scroll_layout.addWidget(canvas3)

        # ======= GRAFICA ERROR =======
        obsRES = np.array(data['rhoa'])
        modRES = np.array(mgr.inv.response)
        resRES = obsRES - modRES

        r, p = scipy.stats.pearsonr(obsRES, modRES)

        self.fig_error = Figure(figsize=(10, 5))
        ax_err1 = self.fig_error.add_subplot(121)
        ax_err2 = self.fig_error.add_subplot(122)

        # Scatter Obs vs Mod
        ax_err1.scatter(obsRES, modRES, alpha=0.2, s=20)
        ax_err1.axline((0, 0), slope=1, color='k', linestyle='--', linewidth=0.8)
        ax_err1.set_xlabel(r'Observed Apparent Resistivities ($\Omega$m)')
        ax_err1.set_ylabel(r'Modeled Apparent Resistivities ($\Omega$m)')
        # Título principal
        ax_err1.set_title('Observed vs. Modeled Resistivities', 
                      fontsize=12, weight='bold', loc='center')
        # Texto dentro de la gráfica (esquina superior izquierda)
        ax_err1.text(
            0.05, 0.95,
            f'r = {r:.3f}',
            transform=ax_err1.transAxes,   # coordenadas relativas al eje
            fontsize=10,
            verticalalignment='top',
            bbox=dict(
                boxstyle='round',
                facecolor='white',
                alpha=0.7,
                edgecolor='none'
            )
        )

        # Histograma de residuos
        ax_err2.hist(resRES, edgecolor='k')
        ax_err2.set_xlabel(r'Observed - Modeled Residuals ($\Omega$m)')
        ax_err2.set_ylabel('Frequency')
        ax_err2.set_title('Residual Histogram', 
                          fontsize=12, weight='bold', loc='center')

        self.fig_error.tight_layout()

        canvas_error = FigureCanvas(self.fig_error)
        canvas_error.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Preferred
        )
        canvas_error.draw()

        dpi = self.fig_error.dpi
        altura_pixels = self.fig_error.get_size_inches()[1] * dpi
        canvas_error.setMinimumHeight(int(altura_pixels))

        self.scroll_layout.addWidget(canvas_error)

        self.scroll_layout.addStretch()

        # Espaciado
        self.scroll_layout.setSpacing(30)
        self.scroll_layout.setContentsMargins(20, 20, 20, 20)

        # 🔥 Forzar recalculo real de altura
        self.tomografia_widget.adjustSize()
        self.tomografia_widget.updateGeometry()
        self.tomografia_widget.repaint()

        self.tomografia_area.verticalScrollBar().setValue(0)

        plt.close('all')  # Cerrar todas las figuras abiertas

    def guardar_imagen(self):
        figuras = {
            "Inverted Tomography": getattr(self, 'fig_invertida', None),
            "Smoothed Inverted Tomography": getattr(self, 'fig_invertida_suavizada', None),
            "Apparent Resistivity": getattr(self, 'fig_aparente', None),
            "Error Plot": getattr(self, 'fig_error', None),
        }

        # Solo figuras que existen
        figuras_disponibles = {k: v for k, v in figuras.items() if v is not None}

        if not figuras_disponibles:
            QtWidgets.QMessageBox.warning(
                self, "Warning", "Please generate the tomography first."
            )
            return

        # Selector de figura
        opcion, ok = QtWidgets.QInputDialog.getItem(
            self,
            "Select figure",
            "What would you like to export?",
            list(figuras_disponibles.keys()),
            editable=False
        )

        if not ok or not opcion:
            return

        # Ruta de guardado
        ruta, filtro = QFileDialog.getSaveFileName(
            self,
            "Save as...",
            "",
            "PDF (*.pdf);;SVG (*.svg)"
        )

        if not ruta:
            return

        # Formato
        if ruta.endswith('.pdf'):
            formato = 'pdf'
        elif ruta.endswith('.svg'):
            formato = 'svg'
        else:
            if "PDF" in filtro:
                formato = 'pdf'
                ruta += ".pdf"
            else:
                formato = 'svg'
                ruta += ".svg"

        # Guardar
        fig = figuras_disponibles[opcion]
        fig.savefig(ruta, format=formato, bbox_inches='tight')

        QtWidgets.QMessageBox.information(
            self,
            "Saved",
            f"{opcion} exported as {formato.upper()}."
        )

    def log_tomografia(self, text):
        self.consola_tomografia.appendPlainText(text)
        self.consola_tomografia.verticalScrollBar().setValue(
            self.consola_tomografia.verticalScrollBar().maximum()
        )
