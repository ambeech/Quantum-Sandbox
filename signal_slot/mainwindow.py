# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QPushButton, QMdiArea

from custom_fn.general import createAndResizeWindow, createAboutAppMsgBox, createAboutQtMsgBox
from custom_fn.tise1Dwindow import setUpMDIArea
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
# MDI area is configured before the window is displayed
def openTise1D(app, main_window):
    tise_1D_window = createAndResizeWindow(app, "tise1Dwindow")
    mdi_area = tise_1D_window.findChild(QMdiArea, "plotsMDI")
    setUpMDIArea(mdi_area)
    showWindowOnButtonClick(main_window, tise_1D_window, "tise1DStartButton")

# TODO: ALL METHODS NEED TO BE REDEFINED; WIDGETS ARE CURRENTLY CREATED BEFORE BUTTON IS CLICKED
# Consider a class inherited from QMainWindow for each window, in order to make code more organized