# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QMdiSubWindow, QMdiArea
from PySide6.QtCore import Qt

import pyqtgraph as pg

from classes.PlotState import PlotState


# MDI area subwindow that holds a plot object
class QMdiPlotWindow(QMdiSubWindow):
    def __init__(self, parent: QMdiArea):
        QMdiSubWindow.__init__(self)

        # MDI subwindow which contains the plot window (self); prevent subwindow from deleting when closed
        self.parentMdi = parent
        self.parentMdi.addSubWindow(self)
        self.setAttribute(Qt.WA_DeleteOnClose, False)

        # define plot widget and set it as the main widget of the subwindow
        self.plotWidget = pg.PlotWidget()
        self.setWidget(self.plotWidget)

    # this needs to be in the MDI area, not the plot window
    def resizeEvent(self, event):
        mdiX = self.parentMdi.frameGeometry().width()
        mdiY = self.parentMdi.frameGeometry().height()
        self.plotWidget.setGeometry(1000, 1000, mdiX, mdiY)
