# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QMainWindow

from widgets.MainWindow import MainWindow


if __name__ == "__main__":
    # create application
    app = QApplication(sys.argv)

    # create, configure, and show main window
    main_window = MainWindow(app, "mainwindow")
    main_window.showWindow()

    # exit application
    sys.exit(app.exec())