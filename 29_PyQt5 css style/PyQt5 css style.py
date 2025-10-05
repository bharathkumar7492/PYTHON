# PyQt5 css style

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QHBoxLayout, QWidget



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1 = QPushButton("#1")
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")
        self.initUI()

    ''' Normally can't add layout manager to our main window with main window widgets,
     there already have specified layout & format'''
    ''' So we add layout manager to "central_widget" and this widget will be added to the MainWindow()'''

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_widget.setLayout(hbox)

        ''' To select button individually, we have set "ObjectName" like css "id"'''
        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")

        self.setStyleSheet("""
        QPushButton{
            font-size: 40px;
            font-family: Arial;
            padding: 20px 40px;
            margin: 20px;
            border: 3px solid black;
            border-radius: 10px;
        }
        
        QPushButton#button1{
            background-color: red;
        }
        QPushButton#button2{
            background-color: yellow;
        }
        QPushButton#button3{
            background-color: green;
        }
        
        QPushButton#button1:hover{
             background-color: orange;
        }
        QPushButton#button2:hover{
            background-color: pink;
        }
        QPushButton#button3:hover{
            background-color: blue;
        }
        
        """)




if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


