# This Python file uses the following encoding: utf-8
import pyqtgraph as pg


# container to log values plotted on a pyqtgraph widget
# if the widget is closed and reopened, its PlotState does not disappear and can be used to quickly reload the graph contents
# if a fullscreen graph is created from a pyqtgraph widget, the widget's PlotState is transferred to the fullscreen graph
class PlotState:
    def __init__(self):
        pass

    def loadState(self, loadTargetGraph: pg.PlotWidget):
        pass
