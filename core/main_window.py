# =======================
# IMPORTS
# =======================
from PySide6 import QtWidgets, QtCore
from PySide6.QtWidgets import QMainWindow
from PySide6.QtCore import QPoint, QPropertyAnimation, QEasingCurve
from PySide6.QtSerialPort import QSerialPort
from PySide6.QtWidgets import QHeaderView, QVBoxLayout
import pyqtgraph as pg

from assets.tg_gui_ui import Ui_MainWindow
from core.principal import Adquisicion
from core.conf_electrodicas import configuraciones
from core.test import TestElectrodos
from core.tomografia import ERT

class LoginForm(QMainWindow, Ui_MainWindow, Adquisicion, configuraciones, TestElectrodos, ERT):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Menu
        self.boton_menu.clicked.connect(self.mover_menu)

        # Conexión con botones del menu
        self.boton_principal.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.principal))
        self.boton_test.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.test))
        self.boton_tomografia.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.tomografia))

        # Tabla se ajusta a pantalla
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        # Botones para ampliar, minimizar y cerrar ventana
        self.boton_normal.hide()
        self.posicion_click = QPoint()
        self.boton_minimizar.clicked.connect(lambda :self.showMinimized())
        self.boton_normal.clicked.connect(self.control_boton_normal)
        self.boton_maximizar.clicked.connect(self.control_boton_maximizar)
        self.boton_cerrar.clicked.connect(lambda :self.close())

        # Eliminar barra de titulo y opacidad
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)

        # SizeGrip
        self.gripSize = 10
        self.grip = QtWidgets.QSizeGrip(self)
        self.grip.resize(self.gripSize, self.gripSize)

        # Mover ventana
        self.frame_superior.mouseMoveEvent = self.mover_ventana

        # Control connect
        self.serial = QSerialPort()
        self.boton_actualizar.clicked.connect(self.read_ports)
        self.boton_conectar.clicked.connect(self.serial_connect)
        self.boton_desconectar.clicked.connect(lambda:self.serial.close())


        # Botones de adquisición
        self.boton_iniciar.clicked.connect(self.iniciar)
        self.boton_guardar.clicked.connect(self.exportar_datos)
        self.boton_limpiar.clicked.connect(self.limpiar_tabla)
        self.boton_pausar.clicked.connect(self.pausar)
        self.boton_reanudar.clicked.connect(self.reanudar)

        self.num_tendido_adq.setValue(1)
        self.num_dato_adq.setValue(1)
        self.num_electrodos.setValue(4)
        self.sep_interelectrodica.setValue(1)
        self.promedio_medidas.setValue(1)

        # RadioButton
        self.btn_adq_dato.toggled.connect(self.CambiarEstadoDatoTendido)

        # SpinBox (inicialmente deshabilitado)
        self.num_tendido_adq.setEnabled(False)
        self.num_dato_adq.setEnabled(False)

        self.centrar_ventana()
        self.read_ports()
        self.tendido()
        self.inicializar_bd()

        #######################################################
        ############# TEST ##########################

        # Botones de adquisición
        self.iniciar_test.clicked.connect(self.inicio_test)
        self.limpiar_test.clicked.connect(self.consola_test.clear)
        self.detener_test.clicked.connect(self.det_test)

        self.electrodo_unico.setValue(1)
        self.electrodo_inicial.setValue(1)
        self.electrodo_final.setValue(1)

        # RadioButton
        self.btn_test_rango.toggled.connect(self.CambiarEstadoDatoTestRango)
        self.btn_test_uno.toggled.connect(self.CambiarEstadoDatoTestUnico)

        # SpinBox (inicialmente deshabilitado)
        self.electrodo_inicial.setEnabled(False)
        self.electrodo_final.setEnabled(False)
        self.electrodo_unico.setEnabled(False)

        #######################################################
        ############# Tomografía ##########################

        # Botones
        self.importar_datos.clicked.connect(self.seleccionar_archivo_txt)
        self.iniciar_inversion.clicked.connect(self.generar_tomografia)
        self.guardar_tomografia.clicked.connect(self.guardar_imagen)

        self.archivo_txt = None  # Ruta al archivo cargado

        # CORREGIDO: Usar el widget que YA EXISTE en la UI, NO crear uno nuevo
        if self.tomografia_widget.layout() is None:
            self.scroll_layout = QVBoxLayout(self.tomografia_widget)
        else:
            self.scroll_layout = self.tomografia_widget.layout()

        # El QScrollArea ya está configurado en la UI para usar tomografia_widget
        # Solo nos aseguramos de que sea redimensionable
        self.tomografia_area.setWidgetResizable(True)

        self.refinamiento()

        # Inicializar estado de procesamiento
        self.processing = False

    ##########################################################################
    # Métodos
    ##########################################################################

    def mover_menu(self):
        if True:
            width = self.menu.width()
            normal = 0
            if width == 0:
                extender = 200
            else:
                extender = normal
            self.animacion = QPropertyAnimation(self.menu, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QEasingCurve.InOutQuart)
            self.animacion.start()

    def control_boton_normal(self):
        self.showNormal()
        self.boton_normal.hide()
        self.boton_maximizar.show()

    def control_boton_maximizar(self):
        self.showMaximized()
        self.boton_maximizar.hide()
        self.boton_normal.show()

    ## SizeGrip
    def resizeEvent(self, event):
        rect = self.rect()
        self.grip.move(rect.right() - self.gripSize, rect.bottom() - self.gripSize)

    ## mover ventana
    def mousePressEvent(self, event):
        self.posicion_click = event.globalPos()
    
    def mover_ventana(self, event):
        if self.isMaximized() == False:
            if event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.posicion_click)
                self.posicion_click = event.globalPos()
                event.accept()
        if event.globalPos().y() <= 5 or event.globalPos().x() <= 5:
            self.showMaximized()
            self.boton_maximizar.hide()
            self.boton_normal.show()
        else:
            self.showNormal()
            self.boton_normal.hide()
            self.boton_maximizar.show()

    def centrar_ventana(self):
        pantalla = QtWidgets.QApplication.primaryScreen().availableGeometry()
        ventana = self.frameGeometry()
        ventana.moveCenter(pantalla.center())
        self.move(ventana.topLeft())