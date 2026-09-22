# This Python file uses the following encoding: utf-8
import sys
from abc import ABCMeta, abstractmethod
import json

from PySide6.QtCore import QFile, QIODevice
from PySide6.QtUiTools import QUiLoader


class AbstractUIFileWindow(metaclass = ABCMeta):
    def __init__(self, app, ui_name):
        self.app = app
        self.ui_name = ui_name

    # show window
    def showWindow(self):
        self.window.show()

    # implementations must have a method to locate child widgets from UI file
    @abstractmethod
    def _getChildWidgets(self):
        while False:
            yield None

    # implementations must have a method to connect their respective signals and slots
    @abstractmethod
    def _connectSignalsAndSlots(self):
        while False:
            yield None

    # initialize window given a ui file name
    def _initWindow(self, window_file_name):
        window_file = QFile(window_file_name)
        if not window_file.open(QIODevice.ReadOnly):
            print(f"Cannot open {window_file}: ")
            sys.exit(-1)
        loader = QUiLoader()
        self.window = loader.load(window_file)
        window_file.close()
        if not self.window:
            print(loader.errorString())
            sys.exit(-1)

    # create mainwindow from ui file and set size and position based on settings.json
    def _createAndResizeWindow(self):
        self._initWindow("ui/" + self.ui_name + ".ui")

        with open("settings.json", 'r') as file:
            json_str = file.read()
        json_obj = json.loads(json_str)

        if ("width" in json_obj[self.ui_name]):
            w_wnd = int(json_obj[self.ui_name]["width"])
        else:
            w_wnd = int(json_obj["default"]["width"])
        if ("height" in json_obj[self.ui_name]):
            h_wnd = int(json_obj[self.ui_name]["height"])
        else:
            h_wnd = int(json_obj["default"]["height"])
        if ("minWidth" in json_obj[self.ui_name]):
            mw_wnd = int(json_obj[self.ui_name]["minWidth"])
        else:
            mw_wnd = int(json_obj["default"]["minWidth"])
        if ("minHeight" in json_obj[self.ui_name]):
            mh_wnd = int(json_obj[self.ui_name]["minHeight"])
        else:
            mh_wnd = int(json_obj["default"]["minHeight"])

        w_scr = self.app.primaryScreen().size().width()
        h_scr = self.app.primaryScreen().size().height()
        self.window.setGeometry((w_scr - w_wnd) / 2, (h_scr - h_wnd) / 2, w_wnd, h_wnd)
        self.window.setMinimumSize(mw_wnd, mh_wnd)

    # show another window upon clicking a button
    def _showOtherWindowOnButtonClick(self, windowToShow, buttonNameStr):
        if (buttonNameStr in self.widget_dict):
            self.widget_dict[buttonNameStr].clicked.connect(lambda : windowToShow.showWindow())
        else:
            raise KeyError(f"Widget named {buttonNameStr} not found in widget dictionary.")
        return

    # read a setting from settings.json
    def readSettingFromJson(self, *argv):
        # open settings.json, get json root for calling window
        with open("settings.json", 'r') as file:
            json_str = file.read()
        json_obj = json.loads(json_str)
        obj_temp = json_obj[self.ui_name]
        # get the json entry indicated by *argv within root for calling window
        for arg in argv:
            obj_temp = obj_temp[arg]
        return obj_temp

    # write a setting to settings.json
    # TODO
    def writeSettingToJson(self, setting_value, *argv):
        for arg in argv:
            pass
        return

