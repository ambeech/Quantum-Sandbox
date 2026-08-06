# This Python file uses the following encoding: utf-8


# set the size and position of mainwindow
def setMainWindowSizePos(app, main_window):
    w_app = 1200
    h_app = 800
    w_scr = app.primaryScreen().size().width()
    h_scr = app.primaryScreen().size().height()
    main_window.setGeometry((w_scr - w_app) / 2, (h_scr - h_app) / 2, w_app, h_app)