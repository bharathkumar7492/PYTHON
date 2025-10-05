# PyQt5 introduction

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtGui import QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My first python GUI")              # for GUi title
        self.setGeometry(200,100, 500, 500)                       # for GUI positioning(x,y,width,height) like css
        self.setWindowIcon(QIcon("ironman.jfif"))
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()                               #Default behaviour of window is hide so we use this
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()