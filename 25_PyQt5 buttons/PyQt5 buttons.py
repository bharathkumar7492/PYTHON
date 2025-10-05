# PyQt5 buttons

import sys
from pickletools import bytes_types

from PyQt5.QtWidgets import QMainWindow, QApplication, QPushButton,QLabel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button = QPushButton("Click me!", self)
        self.setGeometry(200,100,500,500)
        self.label = QLabel("Hello", self)
        self.initUI()


    def initUI(self):
        self.button.setGeometry(150,200,200,100)
        self.button.setStyleSheet("font-size: 30px;"
                                  "background-color: green;"
                                  "color: white;")
        self.button.clicked.connect(self.on_click)                   # to make connect - signal.connect(slot)

        self.label.setGeometry(150,300,300,200)
        self.label.setStyleSheet("font-size: 50px")

    def on_click(self):
        print("Button clicked!")
        self.button.setText("Clicked!")
        self.button.setDisabled(True)
        self.button.setStyleSheet("font-size: 30px;"
                                  "background-color: red;"
                                  "color: white;")

        self.label.setText("Good Bye!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())