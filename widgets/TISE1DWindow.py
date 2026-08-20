# This Python file uses the following encoding: utf-8
from widgets.AbstractUIFileWindow import AbstractUIFileWindow


class TISE1DWindow(AbstractUIFileWindow):
    def __init__(self, app, ui_name):
        super().__init__(app, ui_name)
        self.__createAndResizeWindow__()
        self.__connectSignalsAndSlots__()

    def __connectSignalsAndSlots__(self):
        pass


    '''
    # set proportions of dock area and central widget area
    def scaleDockArea(window, leftDockScale, rightDockScale, centralWidgetScale):
        pass
    # TODO

    # set up MDI area
    def setUpMDIArea(mdiArea):
        # create the wavefunction plot and energy ladder plot; hide the energy ladder plot by default
        mdiArea.waveFnPlot = QMdiPlotWindow(mdiArea)
        mdiArea.eLadderPlot = QMdiPlotWindow(mdiArea)
        mdiArea.eLadderPlot.hide()

        # set up default window configurations
        mdiArea.waveFnPlot.setWindowTitle("Wavefunction Plot")
        mdiArea.eLadderPlot.setWindowTitle("Energy Ladder Plot")
    '''