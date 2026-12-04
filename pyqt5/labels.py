import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
 # label

        # label = QLabel("Hello World.", self)
        # label.setFont(QFont("Arial", 30)) # font size
        # label.setGeometry(100, 100, 500, 100) # container size
        # label.setStyleSheet("color: blue;"
                 #           "background: black;")
        #Align -> Top, Bottom, VCenter(vertically center), Right, HCenter(horizontally center), Left
                # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # CENTER TOP
        
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Label Example")
        self.setGeometry(300, 100, 700, 500) # x, y, width, height (coordinates, size)
        self.initUI()
    # Label + layout manager
    def initUI(self):
        first_label = QLabel("First Label", self)
        first_label.setFont(QFont("Arial", 20)) # font size
        first_label.setGeometry(100, 100, 200, 50) # container size (x, y, width, height)
        first_label.setStyleSheet("background-color: red; color: white; font-size: 20px;") # style sheet for background color, text color, and font size

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()