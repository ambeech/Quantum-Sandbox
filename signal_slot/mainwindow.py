# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QPushButton

from custom_fn.general import createAndResizeWindow, createAboutAppMsgBox, createAboutQtMsgBox
from signal_slot.general import showWindowOnButtonClick

# connect all signals and slots for mainwindow
# ALL SIGNAL-SLOT CONNECTIONS DEFINED BELOW MUST BE CALLED IN THIS METHOD
def mainWindowConnectSigSlot(app, main_window):
    openAboutApp(main_window)
    openAboutQt(main_window)
    openTise1D(app, main_window)


# open settings on corresponding button click

# open about popup on corresponding button click
def openAboutApp(main_window):
    button = main_window.findChild(QPushButton, "aboutAppButton")
    button.clicked.connect(lambda : createAboutAppMsgBox(main_window))

# open Qt info popup on corresponding button click
def openAboutQt(main_window):
    button = main_window.findChild(QPushButton, "aboutQtButton")
    button.clicked.connect(lambda : createAboutQtMsgBox(main_window))

# open TISE 1D window on corresponding button click
def openTise1D(app, main_window):
    tise_1D_window = createAndResizeWindow(app, "tise1Dwindow")
    showWindowOnButtonClick(main_window, tise_1D_window, "tise1DStartButton")