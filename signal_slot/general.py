# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QPushButton

from custom_fn.general import showWindow


# show a window upon clicking a button
def showWindowOnButtonClick(windowOfButton, windowToShow, buttonNameStr):
    button = windowOfButton.findChild(QPushButton, buttonNameStr)
    button.clicked.connect(lambda : showWindow(windowToShow))
