from PyQt6 import QtCore, QtGui, QtWidgets
import os

iconfile = f'{os.path.dirname(os.path.abspath(__file__))}/images/drawing.ico'
class ErrorWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowIcon(QtGui.QIcon(iconfile))
        self.setWindowTitle('Error Message')
        self.textbox = QtWidgets.QPlainTextEdit()
        self.textbox.setObjectName('self.textbox')
        self.textbox.setReadOnly(True)
        self.setCentralWidget(self.textbox)

    def write_show(self,text):
        self.textbox.setPlainText(text)
        self.show()