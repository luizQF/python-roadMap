# button
import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.label1 = QLabel("#1", self)
        self.button = QPushButton("Click Me", self)
        self.setWindowTitle("First Pop Up")
        self.setGeometry(300, 100, 700, 500) #x, y, width, height (cordinates, size)
        self.setWindowIcon(QIcon("icon.jpeg"))
        self.initUI()

    def initUI(self):
        self.button.setGeometry(300, 400, 100, 50)
        self.button.clicked.connect(self.on_click)

    def on_click(self):
        self.label1.setText("botao clicado")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) # stay the pop up screen

if __name__ == "__main__":
    main()