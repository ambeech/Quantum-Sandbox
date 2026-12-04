# This Python file uses the following encoding: utf-8
import numpy as np

from PySide6.QtWidgets import QMdiArea
from PySide6.QtCore import Qt

from widgets.MdiPlotWindow import MdiPlotWindow

import pyqtgraph as pg

#pg.PlotItem.dragMoveEvent
#pg.PlotItem.resizeEvent
#pg.PlotItem.sceneEvent
#pg.PlotItem.wheelEvent

class MdiPlotArea(QMdiArea):
    def __init__(self, parent, plotsInSeparateWindows):
        super().__init__()
        self.parent = parent
        # plot defaults
        self.wavefnXMinDefault = -1
        self.wavefnXMaxDefault = 1
        self.wavefnVMinDefault = -1
        self.wavefnVMaxDefault = 1
        self.wavefnSolnMinDefault = -1
        self.wavefnSolnMaxDefault = 1
        self.xResolution = self.parent.readSettingFromJson("plotHorizontalResolution")
        # window / plot item dictionaries
        self.windows = dict()
        self.plotItems = dict()
        # choose whether to put plots in separate windows or in the same window
        self.plotsInSeparateWindows = plotsInSeparateWindows
        self._initPlotsSeparateWindows() if self.plotsInSeparateWindows else self._initPlotsSameWindow()
        # automatically arrange subwindows to tile the MDI area
        self.tileSubWindows()

    # window and plot item should be initialized in the same function, since it seems the plot item needs to be in a window to get the scene()
    # make one function for plots in separate windows
    # make one more function for plots in the same window
    def _initPlotsSeparateWindows(self):
        # wavefunction plot window
        # create the window
        self.addSubWindow(MdiPlotWindow(parent=self, winTitle="Wavefunction Plot", oneWindow=True))
        self.windows["wavefnWindow"] = self.subWindowList()[0]
        # add the wavefunction plot
        self.plotItems["wavefnPlotItem"] = self.windows["wavefnWindow"].widget().addPlot()
        self.plotItems["wavefnPlotItem"].setLabel("bottom", "Position")
        self.plotItems["wavefnPlotItem"].setLabel("left", "Potential Energy")
        # make the right axis visible
        self.plotItems["wavefnPlotItem"].showAxis("right")
        self.plotItems["wavefnPlotItem"].setLabel("right", "Eigenfunctions")
        # create a pg.ViewBox to hold eigenfunction plots
        # plotting on potential energy axis involves calling plot() from self.plotItems["wavefnPlotItem"]
        # plotting on eigenfunction axis involves defining a pg.PlotCurveItem(), then calling eigfnVB.addItem(), with the PlotCurveItem as an argument
        eigfnVB = pg.ViewBox()
        self.plotItems["wavefnPlotItem"].scene().addItem(eigfnVB) # note that scene() returns NoneType when pg.PlotItem not in a pg.GraphicsLayoutWidget
        self.plotItems["wavefnPlotItem"].getAxis("right").linkToView(eigfnVB)
        eigfnVB.setXLink(self.plotItems["wavefnPlotItem"])
        # keep the second ViewBox's geometry in sync with the main plot
        def updateViews():
            eigfnVB.setGeometry(self.plotItems["wavefnPlotItem"].vb.sceneBoundingRect())
            eigfnVB.linkedViewChanged(self.plotItems["wavefnPlotItem"].vb, eigfnVB.XAxis)
        self.plotItems["wavefnPlotItem"].vb.sigResized.connect(updateViews)
        updateViews()
        # show grid lines, embolden zero-lines
        self.plotItems["wavefnPlotItem"].showGrid(x=True, y=True)
        boldPen = pg.mkPen(color="gray", width=2, style=Qt.SolidLine)
        hLine1 = pg.InfiniteLine(pos=0, angle=0, pen=boldPen, movable=False, bounds=None)
        hLine2 = pg.InfiniteLine(pos=0, angle=0, pen=boldPen, movable=False, bounds=None)
        vLine = pg.InfiniteLine(pos=0, angle=90, pen=boldPen, movable=False, bounds=None)
        self.plotItems["wavefnPlotItem"].addItem(hLine1)
        eigfnVB.addItem(hLine2)
        self.plotItems["wavefnPlotItem"].addItem(vLine)
        # set default plot range
        self.plotItems["wavefnPlotItem"].setXRange(self.wavefnXMinDefault, self.wavefnXMaxDefault, padding=0)
        # plot default sympy expression
        self.VDefaultPen = pg.mkPen(color="red", width=2.5, style=Qt.SolidLine)
        self.xArr = np.linspace(self.wavefnXMinDefault, self.wavefnXMaxDefault, self.xResolution)
        self.VArr = np.zeros_like(self.xArr)
        self.VCurve = self.plotItems["wavefnPlotItem"].plot(self.xArr, self.VArr, pen=self.VDefaultPen)

        # energy ladder plot window
        # create the window
        self.addSubWindow(MdiPlotWindow(parent=self, winTitle="Energy Ladder Plot", oneWindow=True))
        self.windows["elddrWindow"] = self.subWindowList()[1]
        # add the energy ladder plot
        self.plotItems["elddrPlotItem"] = self.windows["elddrWindow"].widget().addPlot()
        self.plotItems["elddrPlotItem"].setLabel("left", "Energy")
        self.plotItems["elddrPlotItem"].showAxis("right")
        # hide tick marks and labels on horizontal axis
        self.plotItems["elddrPlotItem"].getAxis("bottom").setTickPen(None)
        self.plotItems["elddrPlotItem"].getAxis("bottom").setStyle(showValues=False)
        # window is hidden by default
        self.windows["elddrWindow"].hide()

        # energy vs parameter window
        return

    def _initPlotsSameWindow(self):

        return

    # move plots to separate windows
    # TODO
    def setPlotsInSeparateWindowsTrue(self):
        if (self.plotsInSeparateWindows):
            return
        self.plotsInSeparateWindows = True
        self.windows.clear()
        return

    # move plots to the same window
    # TODO
    def setPlotsInSeparateWindowsFalse(self):
        if (not self.plotsInSeparateWindows):
            return
        self.plotsInSeparateWindows = False
        self.windows.clear()
        return

