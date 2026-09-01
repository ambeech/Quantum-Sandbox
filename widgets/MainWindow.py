# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QPushButton, QMessageBox

from widgets.AbstractUIFileWindow import AbstractUIFileWindow

from widgets.TISE1DWindow import TISE1DWindow


class MainWindow(AbstractUIFileWindow):
    def __init__(self, app, ui_name):
        super().__init__(app, ui_name)
        self.__createAndResizeWindow__()
        self.__getChildWidgets__()
        self.__connectSignalsAndSlots__()
        return

    # fetch the window's child widgets and assign variable names
    def __getChildWidgets__(self):
        self.widget_dict = dict()
        self.widget_dict["aboutAppButton"] = self.window.findChild(QPushButton, "aboutAppButton")
        self.widget_dict["aboutQtButton"] = self.window.findChild(QPushButton, "aboutQtButton")
        self.widget_dict["tise1DStartButton"] = self.window.findChild(QPushButton, "tise1DStartButton")
        return

    # connect all signals and slots for MainWindow
    # ALL SIGNALS AND SLOTS DEFINED IN THIS CLASS MUST BE ADDED TO THIS METHOD IN ORDER TO BE CONNECTED
    def __connectSignalsAndSlots__(self):
        self.__openAboutApp__()
        self.__openAboutQt__()
        self.__openTise1D__()
        return

    # open about popup on corresponding button click
    def __openAboutApp__(self):
        def createAboutAppMsgBox(window):
            text = "TODO"
            QMessageBox.about(window, "About Quantum Sandbox", text)
        self.widget_dict["aboutAppButton"].clicked.connect(lambda : createAboutAppMsgBox(self.window))
        return

    # open Qt info popup on corresponding button click
    def __openAboutQt__(self):
        self.widget_dict["aboutQtButton"].clicked.connect(lambda : QMessageBox.aboutQt(self.window))
        return

    # open TISE 1D window on corresponding button click
    # MDI area is configured before the window is displayed
    def __openTise1D__(self):
        tise_1D_window = TISE1DWindow(self.app, "tise1Dwindow")
        self.__showOtherWindowOnButtonClick__(tise_1D_window, "tise1DStartButton")
        return