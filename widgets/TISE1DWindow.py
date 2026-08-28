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

    # connect all signals and slots for TISE1DWindow
    # ALL SIGNALS AND SLOTS DEFINED IN THIS CLASS MUST BE ADDED TO THIS METHOD IN ORDER TO BE CONNECTED
    def __connectSignalsAndSlots__(self):
        pass

    # set up dock area (pass proportions of the dock area and central widget area as arguments)
    # TODO
    def __setupDockArea__(self, leftDockScale, rightDockScale, centralWidgetScale):
        # set position of tabs in dock areas, when QDockWidgets are in tabbed mode
        self.window.setTabPosition(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea, QTabWidget.TabPosition.North)

    # set up MDI area contents
    def __setupMDIArea__(self):
        # create the MDIPlotArea and set as the central widget
        self.mdiArea = MdiPlotArea()
        self.window.setCentralWidget(self.mdiArea)

    # fetch the window's child widgets and assign variable names
    def __getChildWidgets__(self):
        self.xMinLineEdit = self.window.findChild(QLineEdit, "xMinLineEdit")
        self.xMaxLineEdit = self.window.findChild(QLineEdit, "xMaxLineEdit")
        self.VMinLineEdit = self.window.findChild(QLineEdit, "VMinLineEdit")
        self.VMaxLineEdit = self.window.findChild(QLineEdit, "VMaxLineEdit")
        self.solnMinLineEdit = self.window.findChild(QLineEdit, "solnMinLineEdit")
        self.solnMaxLineEdit = self.window.findChild(QLineEdit, "solnMaxLineEdit")
        self.autoRangePushButton = self.window.findChild(QPushButton, "autoRangePushButton")
        self.showGridCheckBox = self.window.findChild(QCheckBox, "showGridCheckBox")
        self.showAxesCheckBox = self.window.findChild(QCheckBox, "showAxesCheckBox")
        self.showAxisLabelsCheckBox = self.window.findChild(QCheckBox, "showAxisLabelsCheckBox")
        self.showXTicks = self.window.findChild(QCheckBox, "showXTicksCheckBox")
        self.showVTicks = self.window.findChild(QCheckBox, "showVTicksCheckBox")
        self.showSolnTicks = self.window.findChild(QCheckBox, "showSolnTicksCheckBox")
        self.showLegend = self.window.findChild(QCheckBox, "showLegendCheckBox")
        self.VFunctionTextEdit = self.window.findChild(QPlainTextEdit, "VFunctionTextEdit")