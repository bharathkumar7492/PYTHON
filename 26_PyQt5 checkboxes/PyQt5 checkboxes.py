# PyQt5 checkboxes

import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QCheckBox
from PyQt5.QtCore import Qt

class ManiWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(200,100,500,500)
        self.checkbox = QCheckBox("Do Yo Like Food?", self)
        self.initUI()

    def initUI(self):
        self.checkbox.setStyleSheet("font-size: 30px")
        self.checkbox.setGeometry(100,100,500,100)
        # self.checkbox.setChecked(True)                          # make a checkbox already checked(default)
        self.checkbox.setChecked(False)                           # make a checkbox already unchecked(default)

        self.checkbox.stateChanged.connect(self.checkbox_changed)           # to make connect - signal.connect(slot)





    def checkbox_changed(self, state):
        # print("You like food!")
        # print(state)                              # for checked value= 2 / unchecked value= 0

        if state == Qt.Checked:
            print("You like food!")
        else:
            print("You Do Not Like food!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ManiWindow()
    window.show()
    sys.exit(app.exec_())