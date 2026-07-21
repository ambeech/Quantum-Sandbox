# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtCore import QFile, QIODevice
from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader

from PySide6.QtWidgets import QPushButton

# open a window given a ui file name
def openWindow(window_file_name):
    window_file = QFile(window_file_name)
    if not window_file.open(QIODevice.ReadOnly):
        print(f"Cannot open {window_file}: ")
        sys.exit(-1)
    loader = QUiLoader()
    window = loader.load(window_file)
    window_file.close()
    if not window:
        print(loader.errorString())
        sys.exit(-1)
    return window

# show a window, passed as an argument
def showWindow(window):
    window.show()

# show a window upon clicking a button
def showWindowOnButtonClick(windowOfButton, windowToShow, buttonNameStr):
    button = windowOfButton.findChild(QPushButton, buttonNameStr)
    button.clicked.connect(lambda : showWindow(windowToShow))


if __name__ == "__main__":
    # create the application
    app = QApplication(sys.argv)

    # open the main window ui file
    main_window = openWindow("ui/mainwindow.ui")

    # TODO: center window on screen
    w_app = 1200
    h_app = 800
    w_scr = app.primaryScreen().size().width()
    h_scr = app.primaryScreen().size().height()
    main_window.setGeometry((w_scr - w_app) / 2, (h_scr - h_app) / 2, w_app, h_app)
    main_window.show()

    # show TISE 1D window
    tise_1D_window = openWindow("ui/tise1Dwindow.ui")
    showWindowOnButtonClick(main_window, tise_1D_window, "tise1DStartButton")

    # close application
    sys.exit(app.exec())