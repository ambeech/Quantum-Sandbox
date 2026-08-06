# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtCore import QFile, QIODevice
from PySide6.QtUiTools import QUiLoader

# open a window given a ui file name
def openWindow(window_file_name):
    window_file = QFile(window_file_name)
    if not window_file.open(QIODevice.ReadOnly):
        print(f"Cannot open {window_file}: ")
        sys.exit(-1)
    loader = QUiLoader()
    window = loader.load(window_file)
    window_file.close()
    if not window:
        print(loader.errorString())
        sys.exit(-1)
    return window

# show a window, passed as an argument
def showWindow(window):
    window.show()