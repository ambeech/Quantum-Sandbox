# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QMdiArea

from widgets.MdiPlotWindow import MdiPlotWindow

import pyqtgraph as pg


class MdiPlotArea(QMdiArea):
    def __init__(self):
        super().__init__()
        self.numWindows = 0
        self.plotsInSeparateWindows = True # TODO: Configure this in settings.json
        self.windows = dict()
        self.plotItems = dict()
        self._initWavefnPlotItem()
        self._initEnrgLddrPlotItem()

        '''
        self._initWavefnWindow()
        self._initEnrgLddrWindow()
        '''

    # define pg.PlotItem and configure potential energy and eigenfunction axes
    # TODO
    def _initWavefnPlotItem(self):
        # add plot item
        self.plotItems["wavefnPlotItem"] = pg.PlotItem(title = "Wavefunction Plot")
        self.plotItems["wavefnPlotItem"].setLabel("bottom", "Position")
        self.plotItems["wavefnPlotItem"].setLabel("left", "Potential Energy")

        # make the right axis visible
        self.plotItems["wavefnPlotItem"].showAxis("right")
        self.plotItems["wavefnPlotItem"].setLabel("right", "Eigenfunctions")

        # create a pg.ViewBox to hold eigenfunction plots
        # plotting on potential energy axis involves calling plot() from self.plotItems["wavefnPlotItem"]
        # plotting on eigenfunction axis involves defining a pg.PlotCurveItem(), then calling eigfnVB.addItem(), with the PlotCurveItem as an argument
        eigfnVB = pg.ViewBox()
        self.plotItems["wavefnPlotItem"].scene().addItem(eigfnVB)
        self.plotItems["wavefnPlotItem"].getAxis("right").linkToView(eigfnVB)
        eigfnVB.setXLink(self.plotItems["wavefnPlotItem"])

        # keep the second ViewBox's geometry in sync with the main plot
        def updateViews():
            eigfnVB.setGeometry(self.plotItems["wavefnPlotItem"].vb.sceneBoundingRect())
            eigfnVB.linkedViewChanged(self.plotItems["wavefnPlotItem"].vb, eigfnVB.XAxis)
        self.plotItems["wavefnPlotItem"].vb.sigResized.connect(updateViews())
        updateViews()
        return

    # define pg.PlotItem for energy ladder
    # TODO
    def _initEnrgLddrPlotItem(self):
        self.plots["enrgLddrPlotGLW"] = pg.GraphicsLayoutWidget()
        return

    # configure MdiPlotWindows
    # TODO
    def _configMdiPlotWindows(self):
        if (self.plotsInSeparateWindows):
            self.windows["Wavefunction Plot"] = MdiPlotWindow(title = "Wavefunction Plot")
            self.windows["Energy Ladder Plot"] = MdiPlotWindow(title = "Energy Ladder Plot")
            self.windows["Energy vs. Parameter Plot"] = MdiPlotWindow(title = "Energy vs. Parameter Plot")
        elif (not self.plotsInSeparateWindows):
            self.windows["Main Window"] = MdiPlotWindow(title = "")
        else:
            raise TypeError(f"Value {self.plotsInSeparateWindows} must be assigned a boolean value.")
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

    # create and configure the wavefunction plot window
    '''
    def _initWavefnWindow(self):
        self.addSubWindow(MdiPlotWindow())
        self.wavefnWindow = self.subWindowList()[0]
        self.wavefnWindow.setWindowTitle("Wavefunction Plot")
        mdiXLen = self.frameGeometry().width()
        mdiYLen = self.frameGeometry().height()
        self.wavefnWindow.setGeometry(0, 0, mdiXLen, mdiYLen)
    '''

    def addWindow(self):
        self.addSubWindow(MdiPlotWindow())
        self.numWindows = self.numWindows + 1

    '''
    def removeWindow(self):
        self.removeSubWindow()
        self.numWindows = self.numWindows - 1
    '''

    # create and configure the energy ladder plot window (hidden by default)
    '''
    def _initEnrgLddrWindow(self):
        self.addSubWindow(MdiPlotWindow())
        self.enrgLddrWindow = self.subWindowList()[1]
        self.enrgLddrWindow.hide()
        self.enrgLddrWindow.setWindowTitle("Energy Ladder Plot")
        mdiXLen = self.frameGeometry().width()
        mdiYLen = self.frameGeometry().height()
        self.enrgLddrWindow.setGeometry(0, 0, mdiXLen, mdiYLen)
    '''

    # called automatically when widget is resized
    def resizeEvent(self, event):
        mdiXLen = self.frameGeometry().width()
        mdiYLen = self.frameGeometry().height()
        self.wavefnWindow.setGeometry(0, 0, mdiXLen, mdiYLen)
        self.enrgLddrWindow.setGeometry(0, 0, mdiXLen, mdiYLen)
