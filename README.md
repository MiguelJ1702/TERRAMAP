# TERRAMAP

> **Software de adquisición geoeléctrica multielectródica para tomografía de resistividad eléctrica 2D**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![PySide6](https://img.shields.io/badge/GUI-PySide6%206.8-brightgreen?logo=qt)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/License-Academic-orange)
![Status](https://img.shields.io/badge/Status-Active%20Development-yellowgreen)

TERRAMAP automatiza el ciclo completo de adquisición de datos en **prospección geoeléctrica** mediante la conmutación controlada de electrodos, la medición diferencial de voltaje (V) y corriente (I), el cálculo de resistividad aparente, la validación del tendido electródico y la exportación directa de los datos en formato compatible con **Res2DInv** o la ejecución de inversión in situ mediante **pyGIMLi**, integrando todas estas funciones en una única interfaz de escritorio sin requerir herramientas de software comercial adicionales.

**Palabras clave:** `ERT` `electrical resistivity tomography` `resistivity meter` `geophysics` `geoelectrics` `Wenner` `Schlumberger` `dipole-dipole` `multielectrode` `Arduino` `PySide6` `pyGIMLi` `Res2DInv`

## Tabla de contenidos

1. [¿Por qué TERRAMAP?](#por-qué-terramap)
2. [Inicio rápido](#inicio-rápido)
3. [Capturas de pantalla](#capturas-de-pantalla)
4. [Alcance del proyecto](#1-alcance-del-proyecto)
5. [Funcionalidades implementadas](#2-funcionalidades-implementadas)
6. [Estructura del repositorio](#3-estructura-del-repositorio)
7. [Requisitos de entorno](#4-requisitos-de-entorno)
8. [Instalación y ejecución](#5-instalación-y-ejecución-desarrollo)
9. [Flujo de adquisición](#6-flujo-de-adquisición)
10. [Base de datos local](#7-base-de-datos-local)
11. [Página Test](#8-página-test-diagnóstico-de-electrodos)
12. [Exportación de datos](#9-exportación-de-datos)
13. [Tomografía e inversión](#10-tomografía-e-inversión)
14. [Protocolo de comunicación](#11-protocolo-de-comunicación-auditado-del-firmware)
15. [Firmware](#12-firmware)
16. [Empaquetado ejecutable](#13-empaquetado-ejecutable-pyinstaller)
17. [Regeneración UI y QRC](#14-regeneración-de-archivos-de-interfaz-qt)
18. [Troubleshooting](#15-troubleshooting-rápido)
19. [Estado actual](#16-estado-actual-auditoría-marzo-2026)
20. [Citar este trabajo](#citar-este-trabajo)
21. [Contribuir](#contribuir)
22. [Autores](#17-autores)
23. [Licenciamiento](#18-licenciamiento)

---

## ¿Por qué TERRAMAP?

| Característica | TERRAMAP | Alternativas típicas |
|---|---|---|
| Control de hardware + GUI | ✅ Integrado | Separado |
| Exportación directa a Res2DInv | ✅ Wenner / Schlumberger / Dipolo | Manual |
| Inversión in-situ (pyGIMLi) | ✅ Sin software externo de pago | Requiere licencia |
| Open source | ✅ | Rara vez |
| Plataforma | Windows / Linux / macOS | Generalmente Windows |
| Formato de salida adicional | CSV, XLSX, PDF, SVG | Limitado |

---

## Inicio rápido

```bash
# 1. Clonar
git clone https://github.com/<usuario>/TERRAMAP.git
cd TERRAMAP

# 2. Entorno virtual
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\activate         # Windows

# 3. Dependencias
pip install --upgrade pip
pip install -r requirements.txt

# 4. Ejecutar
python main.py
```

En menos de 5 minutos tendrás la interfaz corriendo. Para conectarla al hardware sigue la sección [Protocolo de comunicación](#11-protocolo-de-comunicación-auditado-del-firmware).

---

## Capturas de pantalla

> *(Las imágenes se añadirán en la próxima versión del repositorio)*

| Página principal (adquisición) | Página Test | Tomografía invertida |
|---|---|---|
| *(screenshot)* | *(screenshot)* | *(screenshot)* |

---

## 1) Alcance del proyecto

TERRAMAP integra tres capas:

1. **Aplicación de escritorio (Python + PySide6)**
   - Control de adquisición (Wenner, Schlumberger, Dipolo-Dipolo).
   - Pruebas de electrodos (todo, rango, único).
   - Exportación de datos (`.csv`, `.xlsx`, Res2DInv y formato general).
   - Inversión tomográfica y visualización de resultados.

2. **Microcontrolador maestro (Arduino Pro Micro)**
   - Recibe comandos seriales desde la GUI.
   - Envía tramas RS-485 a electrodos esclavos.
   - Ejecuta mediciones de voltaje/corriente con LTC2440.

3. **Microcontrolador esclavo por electrodo (ATmega168PA)**
   - Se identifica por DIP-switch.
   - Conmuta estados A/B/M/N según comando recibido.

## 2) Funcionalidades implementadas

- Conexión serial desde la GUI a `115200` baudios.
- Descubrimiento de puertos disponibles.
- Adquisición en dos modos:
  - **Acquire All** (barrido completo).
  - **Acquire Data** (dato puntual por tendido y dato).
- Cálculo en software de:
  - Factor geométrico `K`.
  - Resistencia `R = V/I`.
  - Resistividad aparente `ρ = K·V/I`.
- Persistencia en SQLite local (`base_datos.db`).
- Tabla de resultados actualizada en tiempo real.
- Test de electrodos con timeout de seguridad por electrodo.
- Inversión ERT con `pygimli` (malla coarse/intermediate/fine).
- Exportación de figuras de tomografía en `PDF` y `SVG`.

## 3) Estructura del repositorio

```text
TERRAMAP/
├── main.py                       # Punto de entrada GUI
├── requirements.txt
├── README.md
├── assets/
│   ├── TG_GUI.ui                 # UI original Qt Designer
│   ├── tg_gui_ui.py              # UI compilada con pyside6-uic
│   ├── icons_rc.py               # Recursos compilados con pyside6-rcc
│   └── terramap.ico
├── core/
│   ├── main_window.py            # Ventana principal y wiring de botones
│   ├── principal.py              # Adquisición, BD, exportaciones
│   ├── conf_electrodicas.py      # Lógica de Wenner/Schlumberger/Dipolo
│   ├── test.py                   # Rutina de test de electrodos
│   ├── tomografia.py             # Inversión y visualización ERT
│   └── runtime_hook.py           # Hook para PyInstaller
├── notes/
│   ├── CodigoPyinstaller.txt
│   ├── ConvertirQRCtoPY.txt
│   └── ConvertirUiToPy.txt
└── src/
    ├── Micro_Maestro/            # Firmware maestro
    └── Micro_Esclavo/            # Firmware esclavo
```

## 4) Requisitos de entorno

### Software

- Python **3.10+**
- Dependencias del archivo `requirements.txt`:
  - `numpy==2.2.1`
  - `matplotlib==3.10.0`
  - `scipy==1.14.1`
  - `openpyxl==3.1.5`
  - `pyqtgraph==0.13.7`
  - `PySide6==6.8.1`
  - `pygimli==1.5.3`

### Hardware (según código fuente)

- PC con puerto serial USB.
- Maestro: Arduino Pro Micro (Serial USB + Serial1 a RS-485).
- Esclavos: ATmega168PA.
- Transceptor RS-485.
- ADC LTC2440 (lectura por SPI).
- Electrónica de relés para canales de medición/conmutación.

## 5) Instalación y ejecución (desarrollo)

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

Al iniciar:

1. Actualiza lista de puertos.
2. Selecciona el puerto del maestro.
3. Conecta.
4. Configura número de electrodos, separación y promedios.
5. Ejecuta adquisición o test.

## 6) Flujo de adquisición

La adquisición vive principalmente en `core/principal.py` + `core/conf_electrodicas.py`.

### Configuraciones soportadas

- **Wenner**
- **Schlumberger**
- **Dipolo-Dipolo**

### Modos

- **TODO**: recorre automáticamente todas las combinaciones válidas.
- **DATO**: adquiere un solo dato (`num_tendido_adq`, `num_dato_adq`) con validaciones de rango.

### Secuencia operativa por dato

1. `conmutar,A,M,N,B`
2. Espera estabilización.
3. `medir,promedio,0,0,0`
4. Guarda respuesta `V,I`.
5. Calcula `R` y `ρ`.
6. `desconmutar,A,M,N,B`

## 7) Base de datos local

Se crea automáticamente `base_datos.db` con la tabla:

- `id`
- `dato`
- `x`
- `a`
- `k`
- `v`
- `i`
- `r`
- `rho`

Los registros se insertan durante adquisición y se reflejan en la tabla de la GUI.

## 8) Página Test (diagnóstico de electrodos)

Ubicada en `core/test.py`.

Modos:

- Test total.
- Test por rango.
- Test individual.

Comando enviado: `TEST,ID` (ID con formato de 3 dígitos).

Comportamiento:

- Avance secuencial por electrodo.
- Espera respuesta serial por cada paso.
- Timeout de seguridad de 6000 ms.
- Posibilidad de detener manualmente.

## 9) Exportación de datos

Implementada en `core/principal.py`.

Opciones:

- `CSV (.csv)`
- `Excel (.xlsx)`
- `Res2DInv (.txt)`
- `Formato General (.txt)`

Se exporta desde el contenido de la tabla en GUI, omitiendo filas no numéricas (`--`) en formatos de inversión.

## 10) Tomografía e inversión

Implementación en `core/tomografia.py`.

Capacidades:

- Carga archivo de resistividad (`.txt`, `.dat`).
- Detección de arreglo desde encabezado (códigos 1, 7, 3 y 11-general).
- Inversión con `pygimli.physics.ert.ERTManager` en hilo separado (`QThread`).
- Ajuste de refinamiento de malla:
  - `Coarse`
  - `Intermediate`
  - `Fine`
- Visualización de:
  - Pseudosección medida.
  - Pseudosección calculada.
  - Modelo invertido.
  - Modelo suavizado por puntos.
  - Gráficas de error (obs vs model + histograma de residuales).
- Exportación de figuras a `PDF` o `SVG`.

## 11) Protocolo de comunicación (auditado del firmware)

### GUI ↔ Maestro (USB Serial)

Comandos en texto (terminados en nueva línea):

- `conmutar,idA,idM,idN,idB`
- `desconmutar,idA,idM,idN,idB`
- `medir,promedio,0,0,0`
- `TEST,id`

Respuesta de medición esperada por GUI:

- `V,I` (dos valores flotantes separados por coma).

### Maestro ↔ Esclavos (RS-485 binario)

Trama enviada por maestro (5 bytes):

- `[0xAA, ID, ORDEN, TIEMPO, CHECKSUM]`
- `CHECKSUM = ID ^ ORDEN ^ TIEMPO`

Órdenes usadas por esclavo:

- `0x01` activar A
- `0x02` activar B
- `0x03` activar M
- `0x04` activar N
- `0x05` secuencia de test (A/B/M/N)
- `0x06` apagar todo

## 12) Firmware

### Maestro (`src/Micro_Maestro`)

- `Micro_Maestro.ino`: loop principal.
- `lectura.cpp`: parser de comandos, conmutación, rutina de medida, inversión de polaridad y respuesta `V,I`.
- `comunicacion.cpp`: manejo Serial/Serial1, RS-485 y lectura LTC2440 vía SPI.

### Esclavo (`src/Micro_Esclavo`)

- `identificador.cpp`: lectura de ID por DIP-switch (6 bits).
- `conmutacion.cpp`: ejecución de órdenes de conmutación.
- `comunicacion.cpp`: recepción de tramas y validación checksum.

## 13) Empaquetado ejecutable (PyInstaller)

El proyecto incluye una referencia funcional en `notes/CodigoPyinstaller.txt`.

Comando (adaptar rutas según SO):

```bash
pyinstaller --onedir --windowed --clean --name TERRAMAP \
  --icon assets/terramap.ico \
  --add-data "assets;assets" \
  --collect-all pygimli --collect-all matplotlib --collect-all scipy \
  --collect-all numpy --collect-all pyqtgraph \
  --hidden-import pygimli.physics.ert \
  --hidden-import matplotlib.backends.backend_qt5agg \
  --hidden-import PySide6.QtSerialPort \
  --hidden-import sqlite3 \
  --runtime-hook core/runtime_hook.py main.py
```

> Nota: el separador en `--add-data` cambia según plataforma (`;` en Windows, `:` en Linux/macOS).

## 14) Regeneración de archivos de interfaz Qt

Según `notes/`:

```bash
pyside6-uic assets/TG_GUI.ui -o assets/tg_gui_ui.py
pyside6-rcc assets/Iconos/Icons.qrc -o assets/icons_rc.py
```

## 15) Troubleshooting rápido

- **No aparecen puertos**: verificar driver USB/serial y permisos del sistema.
- **No conecta**: confirmar baudios del maestro (`115200`) y puerto correcto.
- **Test con timeout**: revisar IDs, cableado RS-485, alimentación esclavos y polaridad A/B del bus.
- **Tomografía no inicia**: validar encabezado del archivo y código de configuración compatible.
- **Error con `pygimli`**: reinstalar dependencias en entorno limpio y confirmar versión de Python.

## 16) Estado actual (auditoría marzo 2026)

### Implementado

- Flujo completo adquisición → exportación → inversión.
- Integración GUI + serial + firmware.
- Persistencia local en SQLite.

### Pendiente recomendado

- Añadir **LICENSE** formal en el repositorio (archivo dedicado).
- Añadir pruebas automáticas (actualmente no hay suite de tests).
- Documentar BOM eléctrica detallada y diagrama de conexionado de campo.

## Citar este trabajo

Si usas TERRAMAP en una publicación científica, por favor cítalo:

```bibtex
@software{terramap2026,
  author    = {López Jiménez, Miguel Ángel and
               Álvarez Navarro, Juan Carlos and
               Ghisays Ruiz, Alfredo},
  title     = {{TERRAMAP}: Automated Mapping of Subsurface Electrical Resistivity},
  year      = {2026},
  institution = {Universidad del Atlántico},
  url       = {https://github.com/MiguelJ1702/TERRAMAP}
}
```

---

## Contribuir

Las contribuciones son bienvenidas. Para ello:

1. Haz un fork del repositorio.
2. Crea una rama: `git checkout -b feature/nombre-de-la-mejora`
3. Realiza los cambios y haz commit con mensajes descriptivos.
4. Abre un Pull Request explicando el problema que resuelve.

Reporta errores o solicita funcionalidades usando [GitHub Issues](#).

---

## 17) Autores

- **Miguel Ángel López Jiménez** — Estudiante de Física, Universidad del Atlántico.
- **PhD. Juan Carlos Álvarez Navarro** — Profesor de Física, Universidad del Atlántico.
- **MSc. Alfredo Ghisays Ruiz** — Profesor de Física, Universidad del Atlántico.

## 18) Licenciamiento

El código se ha desarrollado con fines académicos y de investigación. Actualmente no existe un archivo de licencia estándar (`LICENSE`) en el repositorio.
