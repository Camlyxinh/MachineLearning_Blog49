from PyQt6.QtWidgets import QApplication, QMainWindow
from MainWindowEx import MainWindowEx

app=QApplication([])

mainWin = QMainWindow()
myWindow=MainWindowEx()
myWindow.setupUi(mainWin)
myWindow.connectMySQL()
myWindow.selectAllStudent()
myWindow.show()
app.exec()