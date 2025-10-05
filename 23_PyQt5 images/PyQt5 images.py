# PyQt5 images

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QPixmap                     # handling images


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(200,100,500,500)                               # - app positioning

        label = QLabel(self)
        label.setGeometry(0,0, 260,260)                                 # - object positioning

        pixmap = QPixmap("images.jfif")
        label.setPixmap(pixmap)                                         # to insert image into label

        label.setScaledContents(True)

        label.setGeometry((self.width() - label.width()) // 2,
                          (self.height() - label.height()) // 2,
                          label.width(),
                          label.height())

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()