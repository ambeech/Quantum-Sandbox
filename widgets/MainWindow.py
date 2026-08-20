# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QPushButton, QMessageBox

from widgets.AbstractUIFileWindow import AbstractUIFileWindow

from widgets.TISE1DWindow import TISE1DWindow


class MainWindow(AbstractUIFileWindow):
    def __init__(self, app, ui_name):
        super().__init__(app, ui_name)
        self.__createAndResizeWindow__()
        self.__connectSignalsAndSlots__()

    # connect all signals and slots for MainWindow
    # ALL SIGNALS AND SLOTS DEFINED IN THIS CLASS MUST BE ADDED TO THIS METHOD IN ORDER TO BE CONNECTED
    def __connectSignalsAndSlots__(self):
        self.__openAboutApp__()
        self.__openAboutQt__()
        self.__openTise1D__()

    # open about popup on corresponding button click
    def __openAboutApp__(self):
        button = self.window.findChild(QPushButton, "aboutAppButton")
        def createAboutAppMsgBox(window):
            text = "TODO"
            QMessageBox.about(window, "About Quantum Sandbox", text)
        button.clicked.connect(lambda : createAboutAppMsgBox(self.window))

    # open Qt info popup on corresponding button click
    def __openAboutQt__(self):
        button = self.window.findChild(QPushButton, "aboutQtButton")
        button.clicked.connect(lambda : QMessageBox.aboutQt(self.window))

    # open TISE 1D window on corresponding button click
    # MDI area is configured before the window is displayed
    def __openTise1D__(self):
        tise_1D_window = TISE1DWindow(self.app, "tise1Dwindow")
        self.__showOtherWindowOnButtonClick__(tise_1D_window, "tise1DStartButton")
