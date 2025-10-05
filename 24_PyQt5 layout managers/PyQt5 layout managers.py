# PyQt5 layouts

import sys
from cProfile import label

from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel,
                             QWidget, QVBoxLayout, QHBoxLayout,QGridLayout)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(200,100,500,500)
        self.initUI()

    ''' Normally can't add layout manager to our main window with main window widgets,
     there already have specified layout & format'''
    ''' So we add layout manager to "central_widget" and this widget will be added to the MainWindow()'''

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        label1 = QLabel("#1",self)
        label2 = QLabel("#2",self)
        label3 = QLabel("#3",self)
        label4 = QLabel("#4",self)
        label5 = QLabel("#5",self)

        label1.setStyleSheet("background-color: red")
        label2.setStyleSheet("background-color: yellow")
        label3.setStyleSheet("background-color: green")
        label4.setStyleSheet("background-color: blue")
        label5.setStyleSheet("background-color: purple")

        # vbox = QVBoxLayout()
        #
        # vbox.addWidget(label1)
        # vbox.addWidget(label2)
        # vbox.addWidget(label3)
        # vbox.addWidget(label4)
        # vbox.addWidget(label5)
        #
        # central_widget.setLayout(vbox)

        # hbox = QHBoxLayout()
        #
        # hbox.addWidget(label1)
        # hbox.addWidget(label2)
        # hbox.addWidget(label3)
        # hbox.addWidget(label4)
        # hbox.addWidget(label5)
        #
        # central_widget.setLayout(hbox)

        gridbox = QGridLayout()
        #
        # gridbox.addWidget(label1)
        # gridbox.addWidget(label2)
        # gridbox.addWidget(label3)
        # gridbox.addWidget(label4)
        # gridbox.addWidget(label5)


        gridbox.addWidget(label1,0,0)                       # gridbox.addWidget(label1,'row','column')
        gridbox.addWidget(label2,0,1)
        gridbox.addWidget(label3,1,0)
        gridbox.addWidget(label4,1,1)
        gridbox.addWidget(label5,2,2)

        central_widget.setLayout(gridbox)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

