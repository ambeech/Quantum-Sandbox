# This Python file uses the following encoding: utf-8
import numpy as np
import sympy as sp

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTabWidget, QLineEdit, QPushButton, QCheckBox, QPlainTextEdit

from widgets.AbstractUIFileWindow import AbstractUIFileWindow
from widgets.MdiPlotArea import MdiPlotArea
#from widgets.MdiPlotWindow import MdiPlotWindow

from classes.PlotState import PlotState


class TISE1DWindow(AbstractUIFileWindow):
    def __init__(self, app, ui_name):
        super().__init__(app, ui_name)
        self._createAndResizeWindow()
        self._setupDockArea(leftDockScale = 1, rightDockScale = 1, centralWidgetScale = 2)
        self._setupMDIArea()
        self._getChildWidgets()
        self._connectSignalsAndSlots()
        return

    # fetch the window's child widgets and assign variable names
    def _getChildWidgets(self):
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
        self.widget_dict["showXTicksCheckBox"] = self.window.findChild(QCheckBox, "showXTicksCheckBox")
        self.widget_dict["showVTicksCheckBox"] = self.window.findChild(QCheckBox, "showVTicksCheckBox")
        self.widget_dict["showSolnTicksCheckBox"] = self.window.findChild(QCheckBox, "showSolnTicksCheckBox")
        self.widget_dict["showBoldVZeroLineCheckBox"] = self.window.findChild(QCheckBox, "showBoldVZeroLineCheckBox")
        self.widget_dict["showBoldSolnZeroLineCheckBox"] = self.window.findChild(QCheckBox, "showBoldSolnZeroLineCheckBox")
        self.widget_dict["showLegendCheckBox"] = self.window.findChild(QCheckBox, "showLegendCheckBox")
        self.widget_dict["VFunctionTextEdit"] = self.window.findChild(QPlainTextEdit, "VFunctionTextEdit")
        return

    # connect all signals and slots for TISE1DWindow
    # ALL SIGNALS AND SLOTS DEFINED IN THIS CLASS MUST BE ADDED TO THIS METHOD IN ORDER TO BE CONNECTED
    def _connectSignalsAndSlots(self):
        self._setXMin()
        self._setXMax()
        self._setVMin()
        self._setVMax()
        self._setSolnMin()
        self._setSolnMax()

        self._setVFunction()
        return

    def _setXMin(self):
        def signal():
            if (not self.widget_dict["xMinLineEdit"].text()):
                xmin = self.mdiArea.wavefnXMinDefault
            else:
                xmin = float(self.widget_dict["xMinLineEdit"].text())
            if (not self.widget_dict["xMaxLineEdit"].text()):
                xmax = self.mdiArea.wavefnXMaxDefault
            else:
                xmax = float(self.widget_dict["xMaxLineEdit"].text())
            if (xmax <= xmin):
                xmin = self.mdiArea.wavefnXMinDefault
                xmax = self.mdiArea.wavefnXMaxDefault
            self.mdiArea.plotItems["wavefnPlotItem"].setXRange(xmin, xmax, padding=0)
            return
        self.widget_dict["xMinLineEdit"].textChanged.connect(signal)
        return

    def _setXMax(self):
        def signal():
            if (not self.widget_dict["xMinLineEdit"].text()):
                xmin = self.mdiArea.wavefnXMinDefault
            else:
                xmin = float(self.widget_dict["xMinLineEdit"].text())
            if (not self.widget_dict["xMaxLineEdit"].text()):
                xmax = self.mdiArea.wavefnXMaxDefault
            else:
                xmax = float(self.widget_dict["xMaxLineEdit"].text())
            if (xmax <= xmin):
                xmin = self.mdiArea.wavefnXMinDefault
                xmax = self.mdiArea.wavefnXMaxDefault
            self.mdiArea.plotItems["wavefnPlotItem"].setXRange(xmin, xmax, padding=0)
            return
        self.widget_dict["xMaxLineEdit"].textChanged.connect(signal)
        return

    def _setVMin(self):
        return

    def _setVMax(self):
        return

    def _setSolnMin(self):
        return

    def _setSolnMax(self):
        return

    def _setVFunction(self):
        return

    # set up dock area (pass proportions of the dock area and central widget area as arguments)
    # TODO
    def _setupDockArea(self, leftDockScale, rightDockScale, centralWidgetScale):
        # set position of tabs in dock areas, when QDockWidgets are in tabbed mode
        self.window.setTabPosition(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea, QTabWidget.TabPosition.North)
        return

    # set up MDI area contents
    # TODO: place settings for all windows in a settings dictionary; do this in AbstractUIFileWindow.py
    def _setupMDIArea(self):
        # create the MDIPlotArea and set as the central widget
        self.mdiArea = MdiPlotArea(self.readSettingFromJson("plotsInSeparateWindows"))
        self.window.setCentralWidget(self.mdiArea)
        return