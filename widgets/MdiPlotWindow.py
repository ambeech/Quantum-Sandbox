# This Python file uses the following encoding: utf-8
import sympy as sp

from PySide6.QtWidgets import QMdiSubWindow, QMdiArea
from PySide6.QtCore import Qt

import pyqtgraph as pg

from classes.PlotState import PlotState


# MDI area subwindow that holds a plot object
class MdiPlotWindow(QMdiSubWindow):
    def __init__(self):
        QMdiSubWindow.__init__(self)

        # MDI subwindow which contains the plot window; prevent subwindow from deleting when closed
        self.setAttribute(Qt.WA_DeleteOnClose, False)
        self.plotWidget = pg.PlotWidget()
        self.setWidget(self.plotWidget)
