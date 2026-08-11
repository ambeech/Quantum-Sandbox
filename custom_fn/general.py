# This Python file uses the following encoding: utf-8
import sys
import json

from PySide6.QtWidgets import QMessageBox
from PySide6.QtCore import QFile, QIODevice
from PySide6.QtUiTools import QUiLoader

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

# create an About Quantum Sandbox message box from a given window
def createAboutAppMsgBox(window):
    text = "FINISH"
    QMessageBox.about(window, "About Quantum Sandbox", text)

# create an About Qt message box from a given window
def createAboutQtMsgBox(window):
    QMessageBox.aboutQt(window)

# create mainwindow from ui file and set size and position
def createAndResizeWindow(app, ui_name):
    main_window = openWindow("ui/" + ui_name + ".ui")

    with open("settings.json", 'r') as file:
        json_str = file.read()
    json_obj = json.loads(json_str)

    if ("width" in json_obj[ui_name]):
        w_wnd = int(json_obj[ui_name]["width"])
    else:
        w_wnd = int(json_obj["default"]["width"])
    if ("height" in json_obj[ui_name]):
        h_wnd = int(json_obj[ui_name]["height"])
    else:
        h_wnd = int(json_obj["default"]["height"])
    if ("minWidth" in json_obj[ui_name]):
        mw_wnd = int(json_obj[ui_name]["minWidth"])
    else:
        mw_wnd = int(json_obj["default"]["minWidth"])
    if ("minHeight" in json_obj[ui_name]):
        mh_wnd = int(json_obj[ui_name]["minHeight"])
    else:
        mh_wnd = int(json_obj["default"]["minHeight"])

    w_scr = app.primaryScreen().size().width()
    h_scr = app.primaryScreen().size().height()
    main_window.setGeometry((w_scr - w_wnd) / 2, (h_scr - h_wnd) / 2, w_wnd, h_wnd)
    main_window.setMinimumSize(mw_wnd, mh_wnd)

    return main_window