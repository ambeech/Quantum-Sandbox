# This Python file uses the following encoding: utf-8
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTabWidget, QLineEdit, QPushButton, QCheckBox, QPlainTextEdit

from widgets.AbstractUIFileWindow import AbstractUIFileWindow
from widgets.MdiPlotArea import MdiPlotArea
#from widgets.MdiPlotWindow import MdiPlotWindow


class TISE1DWindow(AbstractUIFileWindow):
    def __init__(self, app, ui_name):
        super().__init__(app, ui_name)
        self.__createAndResizeWindow__()
        self.__setupDockArea__(leftDockScale = 1, rightDockScale = 1, centralWidgetScale = 2)
        self.__setupMDIArea__()
        self.__getChildWidgets__()
        self.__connectSignalsAndSlots__()
        return

    # fetch the window's child widgets and assign variable names
    def __getChildWidgets__(self):
        self.widget_dict = dict()
        self.widget_dict["xMinLineEdit"] = self.window.findChild(QLineEdit, "xMinLineEdit")
        self.widget_dict["xMaxLineEdit"] = self.window.findChild(QLineEdit, "xMaxLineEdit")
        self.widget_dict["VMinLineEdit"] = self.window.findChild(QLineEdit, "VMinLineEdit")
        self.widget_dict["VMaxLineEdit"] = self.window.findChild(QLineEdit, "VMaxLineEdit")
        self.widget_dict["solnMinLineEdit"] = self.window.findChild(QLineEdit, "solnMinLineEdit")
        self.widget_dict["solnMaxLineEdit"] = self.window.findChild(QLineEdit, "solnMaxLineEdit")
        self.widget_dict["autoRangePushButton"] = self.window.findChild(QPushButton, "autoRangePushButton")
        self.widget_dict["showGridCheckBox"] = self.window.findChild(QCheckBox, "showGridCheckBox")
        self.widget_dict["showAxesCheckBox"] = self.window.findChild(QCheckBox, "showAxesCheckBox")
        self.widget_dict["showAxisLabelsCheckBox"] = self.window.findChild(QCheckBox, "showAxisLabelsCheckBox")
        self.widget_dict["showXTicks"] = self.window.findChild(QCheckBox, "showXTicksCheckBox")
        self.widget_dict["showVTicks"] = self.window.findChild(QCheckBox, "showVTicksCheckBox")
        self.widget_dict["showSolnTicks"] = self.window.findChild(QCheckBox, "showSolnTicksCheckBox")
        self.widget_dict["showLegend"] = self.window.findChild(QCheckBox, "showLegendCheckBox")
        self.widget_dict["VFunctionTextEdit"] = self.window.findChild(QPlainTextEdit, "VFunctionTextEdit")
        return

    # connect all signals and slots for TISE1DWindow
    # ALL SIGNALS AND SLOTS DEFINED IN THIS CLASS MUST BE ADDED TO THIS METHOD IN ORDER TO BE CONNECTED
    def __connectSignalsAndSlots__(self):
        self.__setXMin__()
        self.__setXMax__()
        self.__setVMin__()
        self.__setVMax__()
        self.__setSolnMin__()
        self.__setSolnMax__()
        return

    def __setXMin__(self):
        self.widget_dict["xMinLineEdit"].textChanged.connect(lambda : print("Hello"))
        return

    def __setXMax__(self):
        return

    def __setVMin__(self):
        return

    def __setVMax__(self):
        return

    def __setSolnMin__(self):
        return

    def __setSolnMax__(self):
        return

    # set up dock area (pass proportions of the dock area and central widget area as arguments)
    # TODO
    def __setupDockArea__(self, leftDockScale, rightDockScale, centralWidgetScale):
        # set position of tabs in dock areas, when QDockWidgets are in tabbed mode
        self.window.setTabPosition(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea, QTabWidget.TabPosition.North)
        return

    # set up MDI area contents
    def __setupMDIArea__(self):
        # create the MDIPlotArea and set as the central widget
        self.mdiArea = MdiPlotArea()
        self.window.setCentralWidget(self.mdiArea)
        return