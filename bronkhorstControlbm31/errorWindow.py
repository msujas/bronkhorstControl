from PyQt6 import QtCore, QtGui, QtWidgets

class ErrorWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Error Message')
        self.textbox = QtWidgets.QPlainTextEdit()
        self.textbox.setObjectName('self.textbox')
        self.setCentralWidget(self.textbox)

    def write_show(self,text):
        self.textbox.setPlainText(text)
        self.show()