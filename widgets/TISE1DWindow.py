# This Python file uses the following encoding: utf-8
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMdiArea, QTabWidget

from widgets.AbstractUIFileWindow import AbstractUIFileWindow
from widgets.QMdiPlotWindow import QMdiPlotWindow


class TISE1DWindow(AbstractUIFileWindow):
    def __init__(self, app, ui_name):
        super().__init__(app, ui_name)
        self.__createAndResizeWindow__()
        self.__setupDockArea__(leftDockScale = 1, rightDockScale = 1, centralWidgetScale = 2)
        self.__setupMDIArea__()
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
        # access the MDI area from the ui file
        self.mdiArea = self.window.findChild(QMdiArea, "plotsMDI")

        # create the wavefunction plot and energy ladder plot; hide the energy ladder plot by default
        self.mdiArea.waveFnPlot = QMdiPlotWindow(self.mdiArea)
        self.mdiArea.eLadderPlot = QMdiPlotWindow(self.mdiArea)
        self.mdiArea.eLadderPlot.hide()

        # set up default window configurations
        self.mdiArea.waveFnPlot.setWindowTitle("Wavefunction Plot")
        self.mdiArea.eLadderPlot.setWindowTitle("Energy Ladder Plot")