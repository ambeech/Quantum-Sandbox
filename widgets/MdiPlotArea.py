# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QMdiArea
from PySide6.QtCore import Qt

from widgets.MdiPlotWindow import MdiPlotWindow

import pyqtgraph as pg


class MdiPlotArea(QMdiArea):
    def __init__(self, plotsInSeparateWindows):
        super().__init__()
        self.numWindows = 0
        self.windows = dict()
        self.plotItems = dict()

        # choose whether to put plots in separate windows or in the same window
        self.plotsInSeparateWindows = plotsInSeparateWindows
        self._initPlotsSeparateWindows() if self.plotsInSeparateWindows else self._initPlotsSameWindow()

        # automatically arrange subwindows to tile the MDI area
        self.tileSubWindows()

        #self._initWavefnPlotItem()
        #self._initEnrgLddrPlotItem()

        '''
        self._initWavefnWindow()
        self._initEnrgLddrWindow()
        '''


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
        boldPen = pg.mkPen(color="white", width=2, style=Qt.SolidLine)
        hLine1 = pg.InfiniteLine(pos=0, angle=0, pen=boldPen, movable=False, bounds=None)
        hLine2 = pg.InfiniteLine(pos=0, angle=0, pen=boldPen, movable=False, bounds=None)
        vLine = pg.InfiniteLine(pos=0, angle=90, pen=boldPen, movable=False, bounds=None)
        self.plotItems["wavefnPlotItem"].addItem(hLine1)
        eigfnVB.addItem(hLine2)
        self.plotItems["wavefnPlotItem"].addItem(vLine)

        # energy ladder plot window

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


    def addWindow(self):
        self.addSubWindow(MdiPlotWindow())
        self.numWindows = self.numWindows + 1

    '''
    def removeWindow(self):
        self.removeSubWindow()
        self.numWindows = self.numWindows - 1
    '''

    # called automatically when widget is resized
    '''
    def resizeEvent(self, event):
        self.windows["wavefnWindow"].width = self.frameGeometry().width()
        self.windows["wavefnWindow"].height = self.frameGeometry().height()
        self.windows["wavefnWindow"].setGeometry(0, 0, self.windows["wavefnWindow"].width, self.windows["wavefnWindow"].height)
        return
    '''
