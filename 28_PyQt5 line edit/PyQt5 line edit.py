# PyQt5 line edit

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(200, 100, 500, 500)
        self.line_edit = QLineEdit(self)
        self.button = QPushButton("Submit", self)
        self.initUI()

    def initUI(self):
        self.line_edit.setGeometry(20,100,300,50)
        self.line_edit.setStyleSheet("font-size: 25px;"
                                     "font-family: Arial")
        self.button.setGeometry(220,100,100,50)
        self.button.setStyleSheet("font-size: 25px;"
                                  "font-family: Arial;"
                                  "background-color: red;"
                                  "color: white;")
        self.button.clicked.connect(self.submit)            # signal.connect(slot)
        self.line_edit.setPlaceholderText("Enter your name")


    def submit(self):
        # print("you clicked the button")

        text = self.line_edit.text()
        print(f"Hello {text}😃")






if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())