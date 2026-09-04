# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QPushButton, QMessageBox

from widgets.AbstractUIFileWindow import AbstractUIFileWindow

from widgets.TISE1DWindow import TISE1DWindow


class MainWindow(AbstractUIFileWindow):
    def __init__(self, app, ui_name):
        super().__init__(app, ui_name)
        self._createAndResizeWindow()
        self._getChildWidgets()
        self._connectSignalsAndSlots()
        return

    # fetch the window's child widgets and assign variable names
    def _getChildWidgets(self):
        self.widget_dict = dict()
        self.widget_dict["aboutAppButton"] = self.window.findChild(QPushButton, "aboutAppButton")
        self.widget_dict["aboutQtButton"] = self.window.findChild(QPushButton, "aboutQtButton")
        self.widget_dict["tise1DStartButton"] = self.window.findChild(QPushButton, "tise1DStartButton")
        return

    # connect all signals and slots for MainWindow
    # ALL SIGNALS AND SLOTS DEFINED IN THIS CLASS MUST BE ADDED TO THIS METHOD IN ORDER TO BE CONNECTED
    def _connectSignalsAndSlots(self):
        self._openAboutApp()
        self._openAboutQt()
        self._openTise1D()
        return

    # open about popup on corresponding button click
    def _openAboutApp(self):
        def signal(window):
            text = "TODO"
            QMessageBox.about(window, "About Quantum Sandbox", text)
        self.widget_dict["aboutAppButton"].clicked.connect(lambda : signal(self.window))
        return

    # open Qt info popup on corresponding button click
    def _openAboutQt(self):
        self.widget_dict["aboutQtButton"].clicked.connect(lambda : QMessageBox.aboutQt(self.window))
        return

    # open TISE 1D window on corresponding button click
    # MDI area is configured before the window is displayed
    def _openTise1D(self):
        tise_1D_window = TISE1DWindow(self.app, "tise1Dwindow")
        self._showOtherWindowOnButtonClick(tise_1D_window, "tise1DStartButton")
        return