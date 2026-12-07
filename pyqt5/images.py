import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("First Pop Up")
        self.setGeometry(300, 100, 700, 500) #x, y, width, height (cordinates, size)
        self.setWindowIcon(QIcon("icon.jpeg"))
        self.initUI()

    def initUI(self): 
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        # Image
        label = QLabel(self)
        label.setGeometry(0, 0, 250, 250) # container size, check how to set the image size
        pixmap = QPixmap("icon.jpeg")
        label.setPixmap(pixmap)
        label.setScaledContents(True)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) # stay the pop up screen  

if __name__ == "__main__":
    main()