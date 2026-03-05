# =======================
# IMPORTS
# =======================
import sys
from PySide6.QtWidgets import QApplication

from core.main_window import LoginForm
    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = LoginForm()
    window.show()
    sys.exit(app.exec())