# PyQt5 introduction

import sys
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("First Pop Up")
        self.setGeometry(300, 100, 700, 500) #x, y, width, height (cordinates, size)
        self.setWindowIcon(QIcon("icon.jpeg"))

        label = QLabel("Hello World.", self)
        label.setFont(QFont("Arial", 30)) # font size
        label.setGeometry(100, 100, 500, 100) # container size
        label.setStyleSheet("color: blue;"
                            "background: black;")
        #Align -> Top, Bottom, VCenter(vertically center), Right, HCenter(horizontally center), Left
        label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # CENTER TOP
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) # stay the pop up screen
if __name__ == "__main__":
    main()