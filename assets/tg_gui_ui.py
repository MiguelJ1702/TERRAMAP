# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TG_GUI.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QMainWindow,
    QPlainTextEdit, QPushButton, QRadioButton, QScrollArea,
    QSizePolicy, QSpacerItem, QSpinBox, QStackedWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)
import assets.icons_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(908, 709)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"*{\n"
"	border: none;\n"
"	background-color: transparent;\n"
"	color: #fff;\n"
"}\n"
"#centralwidget{\n"
"	background-color: #040f13;\n"
"	border-radius: 80px;\n"
"}")
        self.verticalLayout_10 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setStyleSheet(u"QFrame{\n"
"	background-color: #040f13;\n"
"\n"
"}")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame)
        self.verticalLayout_2.setSpacing(5)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(10, 5, 10, 10)
        self.frame_superior = QFrame(self.frame)
        self.frame_superior.setObjectName(u"frame_superior")
        self.frame_superior.setMinimumSize(QSize(0, 40))
        self.frame_superior.setMaximumSize(QSize(16777215, 40))
        self.frame_superior.setStyleSheet(u"QFrame{\n"
"	background-color: #040f13\n"
"}\n"
"\n"
"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: #040f13;\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgb(61,61, 61);\n"
"}")
        self.frame_superior.setFrameShape(QFrame.StyledPanel)
        self.frame_superior.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_superior)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(10, 0, 10, 0)
        self.boton_menu = QPushButton(self.frame_superior)
        self.boton_menu.setObjectName(u"boton_menu")
        self.boton_menu.setMinimumSize(QSize(0, 35))
        self.boton_menu.setMaximumSize(QSize(16777215, 35))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(11)
        font.setBold(True)
        self.boton_menu.setFont(font)
        self.boton_menu.setLayoutDirection(Qt.LeftToRight)
        self.boton_menu.setStyleSheet(u"QPushButton{\n"
"	border-radius: 5px;\n"
"}")
        icon = QIcon()
        icon.addFile(u":/Iconos/align-justify.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_menu.setIcon(icon)
        self.boton_menu.setIconSize(QSize(25, 25))

        self.horizontalLayout.addWidget(self.boton_menu)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.label_9 = QLabel(self.frame_superior)
        self.label_9.setObjectName(u"label_9")
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(20)
        font1.setBold(True)
        self.label_9.setFont(font1)
        self.label_9.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.label_9.setAlignment(Qt.AlignCenter)

        self.horizontalLayout.addWidget(self.label_9)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.boton_minimizar = QPushButton(self.frame_superior)
        self.boton_minimizar.setObjectName(u"boton_minimizar")
        self.boton_minimizar.setMinimumSize(QSize(38, 38))
        self.boton_minimizar.setMaximumSize(QSize(38, 38))
        self.boton_minimizar.setStyleSheet(u"")
        icon1 = QIcon()
        icon1.addFile(u":/Iconos/minus.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_minimizar.setIcon(icon1)
        self.boton_minimizar.setIconSize(QSize(25, 25))

        self.horizontalLayout.addWidget(self.boton_minimizar)

        self.boton_maximizar = QPushButton(self.frame_superior)
        self.boton_maximizar.setObjectName(u"boton_maximizar")
        self.boton_maximizar.setMinimumSize(QSize(38, 38))
        self.boton_maximizar.setMaximumSize(QSize(38, 38))
        icon2 = QIcon()
        icon2.addFile(u":/Iconos/maximize-2.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_maximizar.setIcon(icon2)
        self.boton_maximizar.setIconSize(QSize(25, 25))

        self.horizontalLayout.addWidget(self.boton_maximizar)

        self.boton_normal = QPushButton(self.frame_superior)
        self.boton_normal.setObjectName(u"boton_normal")
        self.boton_normal.setMinimumSize(QSize(38, 38))
        self.boton_normal.setMaximumSize(QSize(38, 38))
        icon3 = QIcon()
        icon3.addFile(u":/Iconos/minimize-2.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_normal.setIcon(icon3)
        self.boton_normal.setIconSize(QSize(25, 25))

        self.horizontalLayout.addWidget(self.boton_normal)

        self.boton_cerrar = QPushButton(self.frame_superior)
        self.boton_cerrar.setObjectName(u"boton_cerrar")
        self.boton_cerrar.setMinimumSize(QSize(38, 38))
        self.boton_cerrar.setMaximumSize(QSize(38, 38))
        icon4 = QIcon()
        icon4.addFile(u":/Iconos/x.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_cerrar.setIcon(icon4)
        self.boton_cerrar.setIconSize(QSize(25, 25))

        self.horizontalLayout.addWidget(self.boton_cerrar)


        self.verticalLayout_2.addWidget(self.frame_superior)

        self.frame_inferior = QFrame(self.frame)
        self.frame_inferior.setObjectName(u"frame_inferior")
        self.frame_inferior.setStyleSheet(u"background-color: #040f13")
        self.frame_inferior.setFrameShape(QFrame.StyledPanel)
        self.frame_inferior.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_inferior)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.menu = QFrame(self.frame_inferior)
        self.menu.setObjectName(u"menu")
        self.menu.setMinimumSize(QSize(200, 0))
        self.menu.setMaximumSize(QSize(0, 16777215))
        self.menu.setStyleSheet(u"QFrame{\n"
"	background-color: #040f13;\n"
"	border-radius: 20px;\n"
"}")
        self.menu.setFrameShape(QFrame.StyledPanel)
        self.menu.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.menu)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.boton_principal = QPushButton(self.menu)
        self.boton_principal.setObjectName(u"boton_principal")
        font2 = QFont()
        font2.setFamilies([u"Arial"])
        font2.setPointSize(10)
        font2.setBold(True)
        self.boton_principal.setFont(font2)
        self.boton_principal.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: #040f13;\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgb(61,61, 61);\n"
"	font: 87 10pt \"Arial Black\";\n"
"	color: rgb(218, 0, 55);\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u":/Iconos/home.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_principal.setIcon(icon5)

        self.verticalLayout.addWidget(self.boton_principal)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_3)

        self.boton_test = QPushButton(self.menu)
        self.boton_test.setObjectName(u"boton_test")
        self.boton_test.setFont(font2)
        self.boton_test.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: #040f13;\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgb(61,61, 61);\n"
"	font: 87 10pt \"Arial Black\";\n"
"	color: rgb(218, 0, 55);\n"
"}")
        icon6 = QIcon()
        icon6.addFile(u":/Iconos/slack.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_test.setIcon(icon6)

        self.verticalLayout.addWidget(self.boton_test)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_4)

        self.boton_tomografia = QPushButton(self.menu)
        self.boton_tomografia.setObjectName(u"boton_tomografia")
        self.boton_tomografia.setFont(font2)
        self.boton_tomografia.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: #040f13;\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgb(61,61, 61);\n"
"	font: 87 10pt \"Arial Black\";\n"
"	color: rgb(218, 0, 55);\n"
"}")
        icon7 = QIcon()
        icon7.addFile(u":/Iconos/pyramid.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_tomografia.setIcon(icon7)
        self.boton_tomografia.setIconSize(QSize(13, 13))

        self.verticalLayout.addWidget(self.boton_tomografia)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_5)

        self.verticalSpacer_19 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_19)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_8)

        self.verticalSpacer_24 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_24)

        self.verticalSpacer_12 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_12)

        self.verticalSpacer_11 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_11)

        self.verticalSpacer_9 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_9)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_7)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_6)

        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalSpacer_10 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_21.addItem(self.horizontalSpacer_10)

        self.label_23 = QLabel(self.menu)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMinimumSize(QSize(120, 120))
        self.label_23.setMaximumSize(QSize(120, 120))
        self.label_23.setPixmap(QPixmap(u":/Iconos/terramap.svg"))
        self.label_23.setScaledContents(True)

        self.horizontalLayout_21.addWidget(self.label_23)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_21.addItem(self.horizontalSpacer_9)


        self.verticalLayout.addLayout(self.horizontalLayout_21)

        self.label_25 = QLabel(self.menu)
        self.label_25.setObjectName(u"label_25")
        font3 = QFont()
        font3.setBold(True)
        self.label_25.setFont(font3)

        self.verticalLayout.addWidget(self.label_25)

        self.label_24 = QLabel(self.menu)
        self.label_24.setObjectName(u"label_24")

        self.verticalLayout.addWidget(self.label_24)

        self.label_26 = QLabel(self.menu)
        self.label_26.setObjectName(u"label_26")

        self.verticalLayout.addWidget(self.label_26)

        self.label_27 = QLabel(self.menu)
        self.label_27.setObjectName(u"label_27")

        self.verticalLayout.addWidget(self.label_27)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)


        self.horizontalLayout_2.addWidget(self.menu)

        self.frame_3 = QFrame(self.frame_inferior)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setStyleSheet(u"background-color: rgb(245, 245, 245);\n"
"border-radius: 10px;")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_3.setSpacing(6)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(2, 2, 2, 0)
        self.stackedWidget = QStackedWidget(self.frame_3)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"border-radius: 10px;")
        self.principal = QWidget()
        self.principal.setObjectName(u"principal")
        self.principal.setStyleSheet(u"")
        self.horizontalLayout_5 = QHBoxLayout(self.principal)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setSpacing(6)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.frame_6 = QFrame(self.principal)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setMinimumSize(QSize(250, 0))
        self.frame_6.setMaximumSize(QSize(250, 16777215))
        self.frame_6.setStyleSheet(u"QFrame{\n"
"	background-color: rgb(245, 245, 245);\n"
"}")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_6)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.frame_2 = QFrame(self.frame_6)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMinimumSize(QSize(0, 25))
        self.frame_2.setMaximumSize(QSize(16777215, 25))
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_16 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_16.setSpacing(0)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.frame_2)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(190, 0))
        self.label_2.setMaximumSize(QSize(190, 16777215))
        self.label_2.setFont(font)
        self.label_2.setStyleSheet(u"color: #0A008A\n"
"")
        self.label_2.setScaledContents(True)
        self.label_2.setAlignment(Qt.AlignHCenter|Qt.AlignTop)

        self.horizontalLayout_16.addWidget(self.label_2)


        self.verticalLayout_4.addWidget(self.frame_2)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_3 = QLabel(self.frame_6)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font2)
        self.label_3.setStyleSheet(u"background-color: rgb(245, 245, 245);\n"
"color: rgb(0,0,0);")

        self.horizontalLayout_7.addWidget(self.label_3)

        self.puerto_serial = QComboBox(self.frame_6)
        self.puerto_serial.setObjectName(u"puerto_serial")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.puerto_serial.sizePolicy().hasHeightForWidth())
        self.puerto_serial.setSizePolicy(sizePolicy)
        font4 = QFont()
        font4.setFamilies([u"Arial Black"])
        font4.setPointSize(10)
        font4.setBold(True)
        self.puerto_serial.setFont(font4)
        self.puerto_serial.setStyleSheet(u"QComboBox{\n"
"	background-color: rgb(255, 255, 255);\n"
"	border: 3px solid #111111;\n"
"	border-radius: 5px;\n"
"	min-width: 4.3em;\n"
"	color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"QComboBox::drop-down:{\n"
"	subcontrol-origin: padding;\n"
"	subcontrol-position: top right;\n"
"	width: 15px;\n"
"	border-left-width: 3px;\n"
"	border-left-color: #111111;\n"
"	border-left-style: solid;\n"
"	border-top-right-radius: 4px;\n"
"	border-bottom-right-radius: 4px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView{\n"
"	background: #2c2c2c;\n"
"	selection-background-color: #ff0037;\n"
"	color: #111111\n"
"}")

        self.horizontalLayout_7.addWidget(self.puerto_serial)


        self.verticalLayout_4.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.boton_conectar = QPushButton(self.frame_6)
        self.boton_conectar.setObjectName(u"boton_conectar")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.boton_conectar.sizePolicy().hasHeightForWidth())
        self.boton_conectar.setSizePolicy(sizePolicy1)
        font5 = QFont()
        font5.setFamilies([u"Arial Black"])
        font5.setPointSize(9)
        font5.setBold(True)
        self.boton_conectar.setFont(font5)
        self.boton_conectar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26;\n"
"	font: 87 9pt \"Arial Black\";\n"
"}")
        icon8 = QIcon()
        icon8.addFile(u":/Iconos/play_blanco.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_conectar.setIcon(icon8)
        self.boton_conectar.setIconSize(QSize(16, 16))
        self.boton_conectar.setCheckable(False)
        self.boton_conectar.setAutoRepeat(False)

        self.horizontalLayout_10.addWidget(self.boton_conectar)

        self.boton_actualizar = QPushButton(self.frame_6)
        self.boton_actualizar.setObjectName(u"boton_actualizar")
        sizePolicy1.setHeightForWidth(self.boton_actualizar.sizePolicy().hasHeightForWidth())
        self.boton_actualizar.setSizePolicy(sizePolicy1)
        self.boton_actualizar.setFont(font5)
        self.boton_actualizar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26;\n"
"	font: 87 9pt \"Arial Black\";\n"
"}")
        icon9 = QIcon()
        icon9.addFile(u":/Iconos/refresh_blanco.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_actualizar.setIcon(icon9)

        self.horizontalLayout_10.addWidget(self.boton_actualizar)


        self.verticalLayout_4.addLayout(self.horizontalLayout_10)

        self.boton_desconectar = QPushButton(self.frame_6)
        self.boton_desconectar.setObjectName(u"boton_desconectar")
        sizePolicy1.setHeightForWidth(self.boton_desconectar.sizePolicy().hasHeightForWidth())
        self.boton_desconectar.setSizePolicy(sizePolicy1)
        self.boton_desconectar.setFont(font5)
        self.boton_desconectar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: #071e26;\n"
"	font: 87 9pt \"Arial Black\";\n"
"}")
        icon10 = QIcon()
        icon10.addFile(u":/Iconos/square_blanco.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_desconectar.setIcon(icon10)

        self.verticalLayout_4.addWidget(self.boton_desconectar)

        self.label_5 = QLabel(self.frame_6)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font)
        self.label_5.setStyleSheet(u"color: #0A008A")
        self.label_5.setAlignment(Qt.AlignCenter)

        self.verticalLayout_4.addWidget(self.label_5)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_6 = QLabel(self.frame_6)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font2)
        self.label_6.setStyleSheet(u"color: rgb(0,0,0);")

        self.horizontalLayout_11.addWidget(self.label_6)

        self.conf_electrodica = QComboBox(self.frame_6)
        self.conf_electrodica.setObjectName(u"conf_electrodica")
        sizePolicy.setHeightForWidth(self.conf_electrodica.sizePolicy().hasHeightForWidth())
        self.conf_electrodica.setSizePolicy(sizePolicy)
        self.conf_electrodica.setFont(font4)
        self.conf_electrodica.setStyleSheet(u"QComboBox{\n"
"	background-color: rgb(255, 255, 255);\n"
"	border: 3px solid #111111;\n"
"	border-radius: 5px;\n"
"	min-width: 4.3em;\n"
"	color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"QComboBox::drop-down:{\n"
"	subcontrol-origin: padding;\n"
"	subcontrol-position: top right;\n"
"	width: 15px;\n"
"	border-left-width: 3px;\n"
"	border-left-color: #111111;\n"
"	border-left-style: solid;\n"
"	border-top-right-radius: 4px;\n"
"	border-bottom-right-radius: 4px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView{\n"
"	background: #2c2c2c;\n"
"	selection-background-color: #ff0037;\n"
"	color: #111111\n"
"}")

        self.horizontalLayout_11.addWidget(self.conf_electrodica)


        self.verticalLayout_4.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_7 = QLabel(self.frame_6)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font2)
        self.label_7.setStyleSheet(u"color: rgb(0,0,0);")

        self.horizontalLayout_12.addWidget(self.label_7)

        self.num_electrodos = QSpinBox(self.frame_6)
        self.num_electrodos.setObjectName(u"num_electrodos")
        sizePolicy1.setHeightForWidth(self.num_electrodos.sizePolicy().hasHeightForWidth())
        self.num_electrodos.setSizePolicy(sizePolicy1)
        self.num_electrodos.setFont(font4)
        self.num_electrodos.setStyleSheet(u"QSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}\n"
"")
        self.num_electrodos.setMaximum(255)

        self.horizontalLayout_12.addWidget(self.num_electrodos)


        self.verticalLayout_4.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_8 = QLabel(self.frame_6)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font2)
        self.label_8.setStyleSheet(u"color: rgb(0,0,0);")

        self.horizontalLayout_13.addWidget(self.label_8)

        self.sep_interelectrodica = QDoubleSpinBox(self.frame_6)
        self.sep_interelectrodica.setObjectName(u"sep_interelectrodica")
        sizePolicy1.setHeightForWidth(self.sep_interelectrodica.sizePolicy().hasHeightForWidth())
        self.sep_interelectrodica.setSizePolicy(sizePolicy1)
        self.sep_interelectrodica.setFont(font4)
        self.sep_interelectrodica.setStyleSheet(u"QDoubleSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QDoubleSpinBox::up-button,\n"
"QDoubleSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}")
        self.sep_interelectrodica.setMaximum(1000.000000000000000)

        self.horizontalLayout_13.addWidget(self.sep_interelectrodica)


        self.verticalLayout_4.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_13 = QLabel(self.frame_6)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setFont(font2)
        self.label_13.setStyleSheet(u"color: rgb(0,0,0);\n"
"")

        self.horizontalLayout_17.addWidget(self.label_13)

        self.promedio_medidas = QSpinBox(self.frame_6)
        self.promedio_medidas.setObjectName(u"promedio_medidas")
        sizePolicy1.setHeightForWidth(self.promedio_medidas.sizePolicy().hasHeightForWidth())
        self.promedio_medidas.setSizePolicy(sizePolicy1)
        self.promedio_medidas.setFont(font4)
        self.promedio_medidas.setStyleSheet(u"QSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}")
        self.promedio_medidas.setMaximum(1000)

        self.horizontalLayout_17.addWidget(self.promedio_medidas)


        self.verticalLayout_4.addLayout(self.horizontalLayout_17)

        self.label = QLabel(self.frame_6)
        self.label.setObjectName(u"label")
        self.label.setFont(font)
        self.label.setStyleSheet(u"color: #0A008A")
        self.label.setAlignment(Qt.AlignCenter)

        self.verticalLayout_4.addWidget(self.label)

        self.boton_iniciar = QPushButton(self.frame_6)
        self.boton_iniciar.setObjectName(u"boton_iniciar")
        sizePolicy1.setHeightForWidth(self.boton_iniciar.sizePolicy().hasHeightForWidth())
        self.boton_iniciar.setSizePolicy(sizePolicy1)
        font6 = QFont()
        font6.setFamilies([u"Arial Black"])
        font6.setPointSize(9)
        font6.setBold(True)
        font6.setItalic(False)
        self.boton_iniciar.setFont(font6)
        self.boton_iniciar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26;\n"
"	font: 87 9pt \"Arial Black\";\n"
"}")
        self.boton_iniciar.setIcon(icon8)

        self.verticalLayout_4.addWidget(self.boton_iniciar)

        self.boton_pausar = QPushButton(self.frame_6)
        self.boton_pausar.setObjectName(u"boton_pausar")
        sizePolicy1.setHeightForWidth(self.boton_pausar.sizePolicy().hasHeightForWidth())
        self.boton_pausar.setSizePolicy(sizePolicy1)
        self.boton_pausar.setFont(font6)
        self.boton_pausar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26;\n"
"	font: 87 9pt \"Arial Black\";\n"
"}")
        icon11 = QIcon()
        icon11.addFile(u":/Iconos/pause_blanco.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_pausar.setIcon(icon11)

        self.verticalLayout_4.addWidget(self.boton_pausar)

        self.boton_reanudar = QPushButton(self.frame_6)
        self.boton_reanudar.setObjectName(u"boton_reanudar")
        sizePolicy1.setHeightForWidth(self.boton_reanudar.sizePolicy().hasHeightForWidth())
        self.boton_reanudar.setSizePolicy(sizePolicy1)
        self.boton_reanudar.setFont(font5)
        self.boton_reanudar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26;\n"
"	font: 87 9pt \"Arial Black\";\n"
"}")
        icon12 = QIcon()
        icon12.addFile(u":/Iconos/refresh-cw_blanco.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_reanudar.setIcon(icon12)

        self.verticalLayout_4.addWidget(self.boton_reanudar)

        self.frame_8 = QFrame(self.frame_6)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setMinimumSize(QSize(0, 100))
        self.frame_8.setMaximumSize(QSize(16777215, 100))
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_15 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_15.setSpacing(0)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.logo = QLabel(self.frame_8)
        self.logo.setObjectName(u"logo")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Maximum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.logo.sizePolicy().hasHeightForWidth())
        self.logo.setSizePolicy(sizePolicy2)
        self.logo.setMinimumSize(QSize(220, 90))
        self.logo.setMaximumSize(QSize(220, 100))
        self.logo.setPixmap(QPixmap(u":/Iconos/LogosGruposDeInvestigacion.svg"))
        self.logo.setScaledContents(True)
        self.logo.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_15.addWidget(self.logo)


        self.verticalLayout_4.addWidget(self.frame_8)


        self.horizontalLayout_4.addWidget(self.frame_6)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.frame_4 = QFrame(self.principal)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setStyleSheet(u"QFrame{\n"
"	background-color: rgb(245, 245, 245);\n"
"}")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_4)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_10 = QLabel(self.frame_4)
        self.label_10.setObjectName(u"label_10")
        font7 = QFont()
        font7.setFamilies([u"Arial"])
        font7.setPointSize(12)
        font7.setBold(True)
        self.label_10.setFont(font7)
        self.label_10.setStyleSheet(u"color: #0A008A")
        self.label_10.setAlignment(Qt.AlignCenter)

        self.verticalLayout_5.addWidget(self.label_10)

        self.tabla = QTableWidget(self.frame_4)
        if (self.tabla.columnCount() < 8):
            self.tabla.setColumnCount(8)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        self.tabla.setObjectName(u"tabla")
        self.tabla.setStyleSheet(u"QTableWidget{\n"
"	background-color: rgb(255, 255, 255);\n"
"	color: rgb(0, 0, 0);\n"
"	gridline-color: rgb(0, 206, 151);\n"
"	font-size: 12pt;\n"
"	color: #000000;\n"
"	border: 1px solid #444;\n"
"	border-radius: 0px;\n"
"}\n"
"\n"
"QHeaderView::section{\n"
"	background-color: rgb(0, 206, 151);\n"
"	border: 1px solid rgb(0, 0, 0);\n"
"	font-size: 12px;\n"
"}\n"
"\n"
"QTableWidget QTableCornerButton::section{\n"
"	background-color: rgb(0, 0, 0);\n"
"	border: 1px solid rgb(0, 206, 151);\n"
"}")

        self.verticalLayout_5.addWidget(self.tabla)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.btn_adq_todo = QRadioButton(self.frame_4)
        self.btn_adq_todo.setObjectName(u"btn_adq_todo")
        font8 = QFont()
        font8.setFamilies([u"Arial"])
        font8.setPointSize(9)
        font8.setBold(True)
        self.btn_adq_todo.setFont(font8)
        self.btn_adq_todo.setStyleSheet(u"background-color: rgb(245, 245, 245);\n"
"color: rgb(0,0,0);")

        self.horizontalLayout_14.addWidget(self.btn_adq_todo)

        self.btn_adq_dato = QRadioButton(self.frame_4)
        self.btn_adq_dato.setObjectName(u"btn_adq_dato")
        self.btn_adq_dato.setFont(font8)
        self.btn_adq_dato.setStyleSheet(u"background-color: rgb(245, 245, 245);\n"
"color: rgb(0,0,0);")

        self.horizontalLayout_14.addWidget(self.btn_adq_dato)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_3)

        self.boton_limpiar = QPushButton(self.frame_4)
        self.boton_limpiar.setObjectName(u"boton_limpiar")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.boton_limpiar.sizePolicy().hasHeightForWidth())
        self.boton_limpiar.setSizePolicy(sizePolicy3)
        self.boton_limpiar.setMinimumSize(QSize(0, 30))
        font9 = QFont()
        font9.setFamilies([u"Arial"])
        font9.setPointSize(9)
        font9.setBold(True)
        font9.setItalic(False)
        self.boton_limpiar.setFont(font9)
        self.boton_limpiar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        icon13 = QIcon()
        icon13.addFile(u":/Iconos/limpiar.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_limpiar.setIcon(icon13)
        self.boton_limpiar.setIconSize(QSize(20, 20))

        self.horizontalLayout_14.addWidget(self.boton_limpiar)

        self.boton_guardar = QPushButton(self.frame_4)
        self.boton_guardar.setObjectName(u"boton_guardar")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.boton_guardar.sizePolicy().hasHeightForWidth())
        self.boton_guardar.setSizePolicy(sizePolicy4)
        self.boton_guardar.setMinimumSize(QSize(0, 30))
        self.boton_guardar.setMaximumSize(QSize(16777215, 30))
        self.boton_guardar.setFont(font8)
        self.boton_guardar.setLayoutDirection(Qt.LeftToRight)
        self.boton_guardar.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        icon14 = QIcon()
        icon14.addFile(u":/Iconos/save.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boton_guardar.setIcon(icon14)
        self.boton_guardar.setIconSize(QSize(15, 15))

        self.horizontalLayout_14.addWidget(self.boton_guardar)


        self.verticalLayout_5.addLayout(self.horizontalLayout_14)

        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.label_18 = QLabel(self.frame_4)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setFont(font8)
        self.label_18.setStyleSheet(u"color: #000000;")

        self.horizontalLayout_25.addWidget(self.label_18)

        self.num_tendido_adq = QSpinBox(self.frame_4)
        self.num_tendido_adq.setObjectName(u"num_tendido_adq")
        self.num_tendido_adq.setFont(font4)
        self.num_tendido_adq.setStyleSheet(u"QSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}\n"
"\n"
"QSpinBox:disabled {\n"
"	background-color: rgb(230, 230, 230);\n"
"	color: rgb(150, 150, 150);\n"
"	border: 3px solid #888888;\n"
"}\n"
"")
        self.num_tendido_adq.setMaximum(1000)

        self.horizontalLayout_25.addWidget(self.num_tendido_adq)


        self.horizontalLayout_27.addLayout(self.horizontalLayout_25)

        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.label_19 = QLabel(self.frame_4)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setFont(font8)
        self.label_19.setStyleSheet(u"color: #000000")

        self.horizontalLayout_26.addWidget(self.label_19)

        self.num_dato_adq = QSpinBox(self.frame_4)
        self.num_dato_adq.setObjectName(u"num_dato_adq")
        self.num_dato_adq.setFont(font4)
        self.num_dato_adq.setStyleSheet(u"QSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}\n"
"\n"
"QSpinBox:disabled {\n"
"	background-color: rgb(230, 230, 230);\n"
"	color: rgb(150, 150, 150);\n"
"	border: 3px solid #888888;\n"
"}\n"
"")
        self.num_dato_adq.setMaximum(1000)

        self.horizontalLayout_26.addWidget(self.num_dato_adq)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_26.addItem(self.horizontalSpacer_4)


        self.horizontalLayout_27.addLayout(self.horizontalLayout_26)


        self.verticalLayout_5.addLayout(self.horizontalLayout_27)


        self.verticalLayout_3.addWidget(self.frame_4)


        self.horizontalLayout_4.addLayout(self.verticalLayout_3)


        self.horizontalLayout_5.addLayout(self.horizontalLayout_4)

        self.stackedWidget.addWidget(self.principal)
        self.test = QWidget()
        self.test.setObjectName(u"test")
        self.verticalLayout_8 = QVBoxLayout(self.test)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.frame_9 = QFrame(self.test)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setMinimumSize(QSize(0, 35))
        self.frame_9.setStyleSheet(u"QFrame{\n"
"	background-color: rgb(245, 245, 245);\n"
"}")
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_22 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.label_11 = QLabel(self.frame_9)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMinimumSize(QSize(0, 0))
        self.label_11.setMaximumSize(QSize(16777215, 16777215))
        self.label_11.setFont(font7)
        self.label_11.setStyleSheet(u"color: #0A008A")
        self.label_11.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_22.addWidget(self.label_11)


        self.verticalLayout_8.addWidget(self.frame_9)

        self.frame_7 = QFrame(self.test)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setStyleSheet(u"QFrame{\n"
"	background-color: rgb(245, 245, 245);\n"
"}\n"
"")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_7)

        self.btn_test_todo = QRadioButton(self.frame_7)
        self.btn_test_todo.setObjectName(u"btn_test_todo")
        self.btn_test_todo.setFont(font2)
        self.btn_test_todo.setStyleSheet(u"background-color: rgb(245, 245, 245);\n"
"color: #000000")

        self.horizontalLayout_6.addWidget(self.btn_test_todo)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_5)

        self.btn_test_rango = QRadioButton(self.frame_7)
        self.btn_test_rango.setObjectName(u"btn_test_rango")
        self.btn_test_rango.setFont(font2)
        self.btn_test_rango.setStyleSheet(u"color: #000000;\n"
"background-color: rgb(245, 245, 245);")

        self.horizontalLayout_6.addWidget(self.btn_test_rango)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_6)

        self.btn_test_uno = QRadioButton(self.frame_7)
        self.btn_test_uno.setObjectName(u"btn_test_uno")
        self.btn_test_uno.setFont(font2)
        self.btn_test_uno.setStyleSheet(u"background-color: rgb(245, 245, 245);\n"
"color: #000000;")

        self.horizontalLayout_6.addWidget(self.btn_test_uno)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_8)


        self.verticalLayout_8.addWidget(self.frame_7)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.frame_12 = QFrame(self.test)
        self.frame_12.setObjectName(u"frame_12")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.frame_12.sizePolicy().hasHeightForWidth())
        self.frame_12.setSizePolicy(sizePolicy5)
        self.frame_12.setMinimumSize(QSize(300, 0))
        self.frame_12.setStyleSheet(u"QFrame{\n"
"	background-color: rgb(245, 245, 245);\n"
"}")
        self.frame_12.setFrameShape(QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.frame_12)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_4 = QLabel(self.frame_12)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font)
        self.label_4.setStyleSheet(u"color: #0A008A\n"
"")
        self.label_4.setAlignment(Qt.AlignCenter)

        self.verticalLayout_7.addWidget(self.label_4)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_22 = QLabel(self.frame_12)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setFont(font2)
        self.label_22.setStyleSheet(u"color: #000000")

        self.horizontalLayout_18.addWidget(self.label_22)

        self.electrodo_unico = QSpinBox(self.frame_12)
        self.electrodo_unico.setObjectName(u"electrodo_unico")
        sizePolicy1.setHeightForWidth(self.electrodo_unico.sizePolicy().hasHeightForWidth())
        self.electrodo_unico.setSizePolicy(sizePolicy1)
        self.electrodo_unico.setFont(font4)
        self.electrodo_unico.setStyleSheet(u"QSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}\n"
"\n"
"QSpinBox:disabled {\n"
"	background-color: rgb(230, 230, 230);\n"
"	color: rgb(150, 150, 150);\n"
"	border: 3px solid #888888;\n"
"}")
        self.electrodo_unico.setMaximum(255)

        self.horizontalLayout_18.addWidget(self.electrodo_unico)


        self.verticalLayout_7.addLayout(self.horizontalLayout_18)

        self.verticalSpacer_25 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_7.addItem(self.verticalSpacer_25)

        self.label_15 = QLabel(self.frame_12)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setMaximumSize(QSize(16777215, 30))
        self.label_15.setFont(font)
        self.label_15.setStyleSheet(u"color: #0A008A")
        self.label_15.setAlignment(Qt.AlignCenter)

        self.verticalLayout_7.addWidget(self.label_15)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.label_16 = QLabel(self.frame_12)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setFont(font2)
        self.label_16.setStyleSheet(u"color: #000000")

        self.horizontalLayout_19.addWidget(self.label_16)

        self.electrodo_inicial = QSpinBox(self.frame_12)
        self.electrodo_inicial.setObjectName(u"electrodo_inicial")
        sizePolicy1.setHeightForWidth(self.electrodo_inicial.sizePolicy().hasHeightForWidth())
        self.electrodo_inicial.setSizePolicy(sizePolicy1)
        self.electrodo_inicial.setFont(font4)
        self.electrodo_inicial.setStyleSheet(u"QSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}\n"
"\n"
"QSpinBox:disabled {\n"
"	background-color: rgb(230, 230, 230);\n"
"	color: rgb(150, 150, 150);\n"
"	border: 3px solid #888888;\n"
"}")
        self.electrodo_inicial.setMaximum(255)

        self.horizontalLayout_19.addWidget(self.electrodo_inicial)


        self.verticalLayout_7.addLayout(self.horizontalLayout_19)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.label_17 = QLabel(self.frame_12)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setFont(font2)
        self.label_17.setStyleSheet(u"color: #000000")

        self.horizontalLayout_20.addWidget(self.label_17)

        self.electrodo_final = QSpinBox(self.frame_12)
        self.electrodo_final.setObjectName(u"electrodo_final")
        sizePolicy1.setHeightForWidth(self.electrodo_final.sizePolicy().hasHeightForWidth())
        self.electrodo_final.setSizePolicy(sizePolicy1)
        self.electrodo_final.setFont(font4)
        self.electrodo_final.setStyleSheet(u"QSpinBox {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 3px solid #111111;\n"
"    border-radius: 5px;\n"
"    min-width: 3em;\n"
"    color: rgb(0, 0, 0);\n"
"\n"
"    padding-right: 24px;   /* \u2190 ESTO ES LA CLAVE */\n"
"}\n"
"\n"
"/* Botones (no flechas) */\n"
"QSpinBox::up-button,\n"
"QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"}\n"
"\n"
"QSpinBox:disabled {\n"
"	background-color: rgb(230, 230, 230);\n"
"	color: rgb(150, 150, 150);\n"
"	border: 3px solid #888888;\n"
"}")
        self.electrodo_final.setMaximum(255)

        self.horizontalLayout_20.addWidget(self.electrodo_final)


        self.verticalLayout_7.addLayout(self.horizontalLayout_20)

        self.iniciar_test = QPushButton(self.frame_12)
        self.iniciar_test.setObjectName(u"iniciar_test")
        sizePolicy1.setHeightForWidth(self.iniciar_test.sizePolicy().hasHeightForWidth())
        self.iniciar_test.setSizePolicy(sizePolicy1)
        self.iniciar_test.setMinimumSize(QSize(0, 0))
        self.iniciar_test.setMaximumSize(QSize(16777215, 16777215))
        self.iniciar_test.setFont(font8)
        self.iniciar_test.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        self.iniciar_test.setIcon(icon8)
        self.iniciar_test.setIconSize(QSize(14, 14))

        self.verticalLayout_7.addWidget(self.iniciar_test)

        self.detener_test = QPushButton(self.frame_12)
        self.detener_test.setObjectName(u"detener_test")
        sizePolicy1.setHeightForWidth(self.detener_test.sizePolicy().hasHeightForWidth())
        self.detener_test.setSizePolicy(sizePolicy1)
        self.detener_test.setMinimumSize(QSize(0, 0))
        self.detener_test.setMaximumSize(QSize(16777215, 16777215))
        self.detener_test.setFont(font8)
        self.detener_test.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        self.detener_test.setIcon(icon10)

        self.verticalLayout_7.addWidget(self.detener_test)

        self.limpiar_test = QPushButton(self.frame_12)
        self.limpiar_test.setObjectName(u"limpiar_test")
        sizePolicy1.setHeightForWidth(self.limpiar_test.sizePolicy().hasHeightForWidth())
        self.limpiar_test.setSizePolicy(sizePolicy1)
        self.limpiar_test.setFont(font8)
        self.limpiar_test.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        self.limpiar_test.setIcon(icon13)
        self.limpiar_test.setIconSize(QSize(20, 20))

        self.verticalLayout_7.addWidget(self.limpiar_test)

        self.label_20 = QLabel(self.frame_12)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMinimumSize(QSize(220, 90))
        self.label_20.setMaximumSize(QSize(220, 90))
        self.label_20.setPixmap(QPixmap(u":/Iconos/LogosGruposDeInvestigacion.svg"))
        self.label_20.setScaledContents(True)
        self.label_20.setAlignment(Qt.AlignCenter)

        self.verticalLayout_7.addWidget(self.label_20)


        self.horizontalLayout_8.addWidget(self.frame_12)

        self.frame_11 = QFrame(self.test)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setStyleSheet(u"QFrame{\n"
"	background-color: rgb(61, 61, 61);\n"
"}")
        self.frame_11.setFrameShape(QFrame.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.frame_11)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.widget = QWidget(self.frame_11)
        self.widget.setObjectName(u"widget")
        self.verticalLayout_14 = QVBoxLayout(self.widget)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.consola_test = QPlainTextEdit(self.widget)
        self.consola_test.setObjectName(u"consola_test")
        self.consola_test.setStyleSheet(u"QPlainTextEdit {\n"
"    background-color: #0b0b0b;\n"
"    color: #00ff7f;\n"
"    font-family: Consolas;\n"
"    font-size: 10pt;\n"
"	border-radius:0px;\n"
"}\n"
"")
        self.consola_test.setUndoRedoEnabled(False)
        self.consola_test.setLineWrapMode(QPlainTextEdit.NoWrap)
        self.consola_test.setReadOnly(True)

        self.verticalLayout_14.addWidget(self.consola_test)


        self.verticalLayout_12.addWidget(self.widget)


        self.horizontalLayout_8.addWidget(self.frame_11)


        self.verticalLayout_8.addLayout(self.horizontalLayout_8)

        self.stackedWidget.addWidget(self.test)
        self.tomografia = QWidget()
        self.tomografia.setObjectName(u"tomografia")
        self.verticalLayout_6 = QVBoxLayout(self.tomografia)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.frame_10 = QFrame(self.tomografia)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setStyleSheet(u"QFrame{\n"
"	background-color: rgb(245, 245, 245);\n"
"}")
        self.frame_10.setFrameShape(QFrame.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.frame_10)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.label_12 = QLabel(self.frame_10)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setFont(font7)
        self.label_12.setStyleSheet(u"color: #0A008A")
        self.label_12.setAlignment(Qt.AlignCenter)

        self.verticalLayout_11.addWidget(self.label_12)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.tomografia_area = QScrollArea(self.frame_10)
        self.tomografia_area.setObjectName(u"tomografia_area")
        self.tomografia_area.setStyleSheet(u"border: 1px solid #444;\n"
"border-radius: 0px;\n"
"background-color: rgb(255, 255, 255);")
        self.tomografia_area.setWidgetResizable(True)
        self.tomografia_widget = QWidget()
        self.tomografia_widget.setObjectName(u"tomografia_widget")
        self.tomografia_widget.setGeometry(QRect(0, 0, 416, 582))
        self.tomografia_area.setWidget(self.tomografia_widget)

        self.horizontalLayout_9.addWidget(self.tomografia_area)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.label_14 = QLabel(self.frame_10)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMaximumSize(QSize(16777215, 20))
        self.label_14.setFont(font)
        self.label_14.setStyleSheet(u"color:#0A008A")
        self.label_14.setAlignment(Qt.AlignCenter)

        self.verticalLayout_13.addWidget(self.label_14)

        self.lista_refinado = QComboBox(self.frame_10)
        self.lista_refinado.setObjectName(u"lista_refinado")
        sizePolicy.setHeightForWidth(self.lista_refinado.sizePolicy().hasHeightForWidth())
        self.lista_refinado.setSizePolicy(sizePolicy)
        self.lista_refinado.setFont(font4)
        self.lista_refinado.setStyleSheet(u"QComboBox{\n"
"	background-color: rgb(255, 255, 255);\n"
"	border: 3px solid #111111;\n"
"	border-radius: 5px;\n"
"	min-width: 4.3em;\n"
"	color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"QComboBox::drop-down:{\n"
"	subcontrol-origin: padding;\n"
"	subcontrol-position: top right;\n"
"	width: 15px;\n"
"	border-left-width: 3px;\n"
"	border-left-color: #111111;\n"
"	border-left-style: solid;\n"
"	border-top-right-radius: 4px;\n"
"	border-bottom-right-radius: 4px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView{\n"
"	background: #2c2c2c;\n"
"	selection-background-color: #ff0037;\n"
"	color: #111111\n"
"}")

        self.verticalLayout_13.addWidget(self.lista_refinado)


        self.verticalLayout_9.addLayout(self.verticalLayout_13)

        self.importar_datos = QPushButton(self.frame_10)
        self.importar_datos.setObjectName(u"importar_datos")
        sizePolicy1.setHeightForWidth(self.importar_datos.sizePolicy().hasHeightForWidth())
        self.importar_datos.setSizePolicy(sizePolicy1)
        self.importar_datos.setFont(font8)
        self.importar_datos.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        icon15 = QIcon()
        icon15.addFile(u":/Iconos/file-text.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.importar_datos.setIcon(icon15)
        self.importar_datos.setIconSize(QSize(15, 15))

        self.verticalLayout_9.addWidget(self.importar_datos)

        self.iniciar_inversion = QPushButton(self.frame_10)
        self.iniciar_inversion.setObjectName(u"iniciar_inversion")
        sizePolicy1.setHeightForWidth(self.iniciar_inversion.sizePolicy().hasHeightForWidth())
        self.iniciar_inversion.setSizePolicy(sizePolicy1)
        self.iniciar_inversion.setFont(font8)
        self.iniciar_inversion.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        self.iniciar_inversion.setIcon(icon8)
        self.iniciar_inversion.setIconSize(QSize(14, 14))

        self.verticalLayout_9.addWidget(self.iniciar_inversion)

        self.guardar_tomografia = QPushButton(self.frame_10)
        self.guardar_tomografia.setObjectName(u"guardar_tomografia")
        sizePolicy1.setHeightForWidth(self.guardar_tomografia.sizePolicy().hasHeightForWidth())
        self.guardar_tomografia.setSizePolicy(sizePolicy1)
        self.guardar_tomografia.setFont(font8)
        self.guardar_tomografia.setStyleSheet(u"QPushButton{\n"
"	padding: 10px;\n"
"	background-color: rgb(80, 80, 80);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: #071e26\n"
"}")
        self.guardar_tomografia.setIcon(icon14)

        self.verticalLayout_9.addWidget(self.guardar_tomografia)

        self.label_21 = QLabel(self.frame_10)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setMinimumSize(QSize(220, 90))
        self.label_21.setMaximumSize(QSize(220, 90))
        self.label_21.setPixmap(QPixmap(u":/Iconos/LogosGruposDeInvestigacion.svg"))
        self.label_21.setScaledContents(True)
        self.label_21.setAlignment(Qt.AlignCenter)
        self.label_21.setWordWrap(True)

        self.verticalLayout_9.addWidget(self.label_21)


        self.horizontalLayout_9.addLayout(self.verticalLayout_9)


        self.verticalLayout_11.addLayout(self.horizontalLayout_9)


        self.verticalLayout_6.addWidget(self.frame_10)

        self.stackedWidget.addWidget(self.tomografia)

        self.horizontalLayout_3.addWidget(self.stackedWidget)


        self.horizontalLayout_2.addWidget(self.frame_3)


        self.verticalLayout_2.addWidget(self.frame_inferior)

        self.frame_inferior.raise_()
        self.frame_superior.raise_()

        self.verticalLayout_10.addWidget(self.frame)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.boton_menu.setText(QCoreApplication.translate("MainWindow", u"MENU", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"TERRAMAP", None))
        self.boton_minimizar.setText("")
        self.boton_maximizar.setText("")
        self.boton_normal.setText("")
        self.boton_cerrar.setText("")
        self.boton_principal.setText(QCoreApplication.translate("MainWindow", u"Home", None))
        self.boton_test.setText(QCoreApplication.translate("MainWindow", u"Test", None))
        self.boton_tomografia.setText(QCoreApplication.translate("MainWindow", u"Tomography", None))
        self.label_23.setText("")
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"Authors:", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"Miguel \u00c1ngel L\u00f3pez Jim\u00e9nez", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"PhD. Juan Carlos \u00c1lvarez Navarro", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"MSc. Alfredo Ghisays Ruiz", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"SERIAL COMMUNICATION", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Serial Port:", None))
        self.boton_conectar.setText(QCoreApplication.translate("MainWindow", u"Connect", None))
        self.boton_actualizar.setText(QCoreApplication.translate("MainWindow", u"Refresh", None))
        self.boton_desconectar.setText(QCoreApplication.translate("MainWindow", u"Disconnect", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"SURVEY DATA", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Device:", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"No. of Electrodes:", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Elec. Spacing [m]:", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Measurement Avg:", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"ACQUISITION", None))
        self.boton_iniciar.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.boton_pausar.setText(QCoreApplication.translate("MainWindow", u"Pause", None))
        self.boton_reanudar.setText(QCoreApplication.translate("MainWindow", u"Resume", None))
        self.logo.setText("")
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"ACQUISITION DATA", None))
        ___qtablewidgetitem = self.tabla.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"N\u00b0", None));
        ___qtablewidgetitem1 = self.tabla.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"X [m]", None));
        ___qtablewidgetitem2 = self.tabla.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"a [m]", None));
        ___qtablewidgetitem3 = self.tabla.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"K", None));
        ___qtablewidgetitem4 = self.tabla.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"\u0394V [V]", None));
        ___qtablewidgetitem5 = self.tabla.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"I [A]", None));
        ___qtablewidgetitem6 = self.tabla.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"R [\u03a9]", None));
        ___qtablewidgetitem7 = self.tabla.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"\u03c1 [\u03a9m]", None));
        self.btn_adq_todo.setText(QCoreApplication.translate("MainWindow", u"Acquire All", None))
        self.btn_adq_dato.setText(QCoreApplication.translate("MainWindow", u"Acquire Data:", None))
        self.boton_limpiar.setText(QCoreApplication.translate("MainWindow", u"Clear", None))
        self.boton_guardar.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Survey No:", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Data:", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"ADDRESSABLE ELECTRODE COMMUNICATION CHECK", None))
        self.btn_test_todo.setText(QCoreApplication.translate("MainWindow", u"Test All Electrodes", None))
        self.btn_test_rango.setText(QCoreApplication.translate("MainWindow", u"Test Electrode Range", None))
        self.btn_test_uno.setText(QCoreApplication.translate("MainWindow", u"Test Single Electrode", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"ELECTRODE", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"Electrodo:", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"ELECTRODE RANGE", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Start Electrode:", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"End Electrode:", None))
        self.iniciar_test.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.detener_test.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.limpiar_test.setText(QCoreApplication.translate("MainWindow", u"Clear", None))
        self.label_20.setText("")
        self.consola_test.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Console Output...", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"ELECTRICAL RESISTIVITY TOMOGRAPHY", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"MESH REFINEMENT", None))
        self.importar_datos.setText(QCoreApplication.translate("MainWindow", u"Import Data", None))
        self.iniciar_inversion.setText(QCoreApplication.translate("MainWindow", u"Start Inversion", None))
        self.guardar_tomografia.setText(QCoreApplication.translate("MainWindow", u"Save Tomography", None))
        self.label_21.setText("")
    # retranslateUi

