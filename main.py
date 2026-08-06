# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication

from custom_fn.general import openWindow
from custom_fn.mainwindow import setMainWindowSizePos
from signal_slot.mainwindow import mainWindowConnectSigSlot


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = openWindow("ui/mainwindow.ui")
    setMainWindowSizePos(app, main_window)
    mainWindowConnectSigSlot(main_window)
    main_window.show()
    sys.exit(app.exec())