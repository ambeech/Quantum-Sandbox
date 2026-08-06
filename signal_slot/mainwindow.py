# This Python file uses the following encoding: utf-8
from custom_fn.general import *
from signal_slot.general import *

# connect all signals and slots for mainwindow
def mainWindowConnectSigSlot(main_window):
    openTise1D(main_window)


# open TISE 1D window on corresponding button click
def openTise1D(main_window):
    tise_1D_window = openWindow("ui/tise1Dwindow.ui")
    showWindowOnButtonClick(main_window, tise_1D_window, "tise1DStartButton")