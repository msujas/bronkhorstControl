from PyQt6 import QtCore, QtGui, QtWidgets
import os
from .bronkhorstClient import getdtstring

iconfile = f'{os.path.dirname(os.path.realpath(__file__))}/images/drawing.ico'
class ErrorWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('MFC Error Log')
        self.setWindowIcon(QtGui.QIcon(iconfile))
        self.textbox = QtWidgets.QPlainTextEdit()
        self.textbox.setObjectName('self.textbox')
        self.textbox.setReadOnly(True)
        self.setCentralWidget(self.textbox)
        self.resize(600,200)
    def write_show(self,text):
        self.textbox.setPlainText(f'{getdtstring()} {text}')
        
        self.show()
        self.activateWindow()
    def append_show(self,text):
        self.textbox.appendPlainText(f'{getdtstring()} {text}')
        self.show()
        self.activateWindow()