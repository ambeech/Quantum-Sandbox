# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication

from custom_fn.general import createAndResizeWindow
from signal_slot.mainwindow import mainWindowConnectSigSlot


if __name__ == "__main__":
    # create application
    app = QApplication(sys.argv)

    # create, configure, and show main window
    main_window = createAndResizeWindow(app, "mainwindow")
    mainWindowConnectSigSlot(app, main_window)
    main_window.show()

    # exit application
    sys.exit(app.exec())