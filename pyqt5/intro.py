# PyQt5 introduction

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
        # label

        # label = QLabel("Hello World.", self)
        # label.setFont(QFont("Arial", 30)) # font size
        # label.setGeometry(100, 100, 500, 100) # container size
        # label.setStyleSheet("color: blue;"
                 #           "background: black;")
        #Align -> Top, Bottom, VCenter(vertically center), Right, HCenter(horizontally center), Left
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # CENTER TOP

        # Image
        # label = QLabel(self)
        # label.setGeometry(self.width() - label.width(), self.height() - label.height(), 250, 250) # container size, check how to set the image size
        # pixmap = QPixmap("icon.jpeg")
        # label.setPixmap(pixmap)
        # label.setScaledContents(True)

        # layout manager
    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        
        label2 = QLabel("#2", self)
        label3 = QLabel("#3", self)
        label4 = QLabel("#4", self)

        self.label1.setStyleSheet("background-color: red;")
        label2.setStyleSheet("background-color: green;")
        label3.setStyleSheet("background-color: blue;")
        label4.setStyleSheet("background-color: yellow;")

        vbox = QGridLayout() # vertical align. QHBoxLayout horizontal align, QVBoxLayout vertical align, QGridLayout grid align

        vbox.addWidget(self.label1, 0, 0) # row and column position
        vbox.addWidget(label2, 0, 2)
        vbox.addWidget(label3, 1, 0)
        vbox.addWidget(label4, 1, 1)

        central_widget.setLayout(vbox)

        # button

        self.button.setGeometry(300, 400, 100, 50)
        vbox.addWidget(self.button, 0, 1) # row, column, row span, column span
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