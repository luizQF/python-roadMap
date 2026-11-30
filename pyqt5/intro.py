# PyQt5 introduction

import sys

from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("First Pop Up")
        self.setGeometry(300, 100, 700, 500) #x, y, width, height (cordinates, size)
        self.setWindowIcon(QIcon("icon.jpeg"))
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) # stay the pop up screen
if __name__ == "__main__":
    main()