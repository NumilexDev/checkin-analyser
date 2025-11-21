import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
from ui import MainWindow

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setApplicationName("reports-generator-app")
    app.setWindowIcon(QIcon('icon.ico'))
    window = MainWindow()
    window.setFixedHeight(300)
    window.setFixedWidth(400)
    window.show()
    sys.exit(app.exec())