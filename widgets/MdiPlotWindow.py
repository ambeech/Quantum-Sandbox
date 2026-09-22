# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QMdiSubWindow
from PySide6.QtCore import Qt

import pyqtgraph as pg

from classes.PlotState import PlotState


# MDI area subwindow that holds a plot object
class MdiPlotWindow(QMdiSubWindow):
    def __init__(self, parent, winTitle="", oneWindow=True):
        QMdiSubWindow.__init__(self)

        # MDI subwindow which contains the plot window; prevent subwindow from deleting when closed
        self.setAttribute(Qt.WA_DeleteOnClose, False)

        # prevent window from leaving MDI area
        # TODO: does not work
        '''
        self.setOption(QMdiSubWindow.SubWindowOption.AllowOutsideAreaHorizontally, False)
        self.setOption(QMdiSubWindow.SubWindowOption.AllowOutsideAreaVertically, False)
        '''

        # add GraphicsLayoutWidget
        self.graphicsLayoutWidget = pg.GraphicsLayoutWidget(show=True, title=winTitle)
        self.setWidget(self.graphicsLayoutWidget)

        # enable antialiasing
        pg.setConfigOptions(antialias = True)

        # data members
        self.parent = parent # parent MDI area
        self.oneWindow = oneWindow # boolean indicating whether window is the only one present in the MDI area
        return