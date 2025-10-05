# PyQt5 QLabels

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QFont                       # text handling
from PyQt5.QtCore import Qt                         # alignment


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 labels")
        self.setGeometry(200,100,500,500)

        label = QLabel("Hello world", self)                     # self refers to window object
        label.setFont(QFont("Arial",30))                        # QFont("font type", size)
        label.setGeometry(0,0,500,100)
        label.setStyleSheet("color: red;"                       
                            "background-color: yellow;"
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline;")

        # label.setAlignment(Qt.AlignTop)                    # VERTICALLY TOP
        # label.setAlignment((Qt.AlignBottom))               # VERTICALLY BOTTOM
        # label.setAlignment(Qt.AlignVCenter)                # VERTICALLY CENTER

        # label.setAlignment(Qt.AlignRight)                     # HORIZONTALLY RIGHT
        # label.setAlignment(Qt.AlignLeft)                      # HORIZONTALLY LEFT
        # label.setAlignment(Qt.AlignHCenter)                   # HORIZONTALLY CENTER

        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)         # HORIZONTALLY CENTER & VERTICALLY TOP
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)      # HORIZONTALLY CENTER & VERTICALLY BOTTOM
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)      # HORIZONTALLY CENTER & VERTICALLY CENTER
        label.setAlignment(Qt.AlignCenter)                          # HORIZONTALLY CENTER & VERTICALLY CENTER


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
