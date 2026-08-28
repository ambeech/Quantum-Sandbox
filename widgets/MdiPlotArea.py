# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QMdiArea, QMdiSubWindow

from widgets.MdiPlotWindow import MdiPlotWindow


class MdiPlotArea(QMdiArea):
    def __init__(self):
        super().__init__()
        self.__initWavefnWindow__()
        self.__initEnrgLddrWindow__()

    # create and configure the wavefunction plot window
    def __initWavefnWindow__(self):
        self.addSubWindow(MdiPlotWindow())
        self.wavefnWindow = self.subWindowList()[0]
        self.wavefnWindow.setWindowTitle("Wavefunction Plot")
        mdiXLen = self.frameGeometry().width()
        mdiYLen = self.frameGeometry().height()
        self.wavefnWindow.setGeometry(0, 0, mdiXLen, mdiYLen)

    # create and configure the energy ladder plot window (hidden by default)
    def __initEnrgLddrWindow__(self):
        self.addSubWindow(MdiPlotWindow())
        self.enrgLddrWindow = self.subWindowList()[1]
        self.enrgLddrWindow.hide()
        self.enrgLddrWindow.setWindowTitle("Energy Ladder Plot")
        mdiXLen = self.frameGeometry().width()
        mdiYLen = self.frameGeometry().height()
        self.enrgLddrWindow.setGeometry(0, 0, mdiXLen, mdiYLen)

    # called automatically when widget is resized
    def resizeEvent(self, event):
        mdiXLen = self.frameGeometry().width()
        mdiYLen = self.frameGeometry().height()
        self.wavefnWindow.setGeometry(0, 0, mdiXLen, mdiYLen)
        self.enrgLddrWindow.setGeometry(0, 0, mdiXLen, mdiYLen)
