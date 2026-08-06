# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tise1Dwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QDockWidget, QMainWindow, QMdiArea,
    QMenu, QMenuBar, QSizePolicy, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(901, 697)
        MainWindow.setBaseSize(QSize(0, 0))
        MainWindow.setDockNestingEnabled(True)
        MainWindow.setDockOptions(QMainWindow.DockOption.AllowNestedDocks|QMainWindow.DockOption.AllowTabbedDocks|QMainWindow.DockOption.AnimatedDocks)
        self.actionOpen = QAction(MainWindow)
        self.actionOpen.setObjectName(u"actionOpen")
        self.actionRecent = QAction(MainWindow)
        self.actionRecent.setObjectName(u"actionRecent")
        self.actionSave = QAction(MainWindow)
        self.actionSave.setObjectName(u"actionSave")
        self.actionSave_2 = QAction(MainWindow)
        self.actionSave_2.setObjectName(u"actionSave_2")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.plotsMDI = QMdiArea(self.centralwidget)
        self.plotsMDI.setObjectName(u"plotsMDI")
        self.plotsMDI.setViewMode(QMdiArea.ViewMode.SubWindowView)
        self.plotsMDI.setTabsClosable(True)
        self.plotsMDI.setTabsMovable(True)
        self.wavefnPlot = QWidget()
        self.wavefnPlot.setObjectName(u"wavefnPlot")
        self.plotsMDI.addSubWindow(self.wavefnPlot)
        self.enrgLdrPlot = QWidget()
        self.enrgLdrPlot.setObjectName(u"enrgLdrPlot")
        self.plotsMDI.addSubWindow(self.enrgLdrPlot)

        self.verticalLayout.addWidget(self.plotsMDI)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 901, 23))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuEdit = QMenu(self.menubar)
        self.menuEdit.setObjectName(u"menuEdit")
        self.menuView = QMenu(self.menubar)
        self.menuView.setObjectName(u"menuView")
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.plotSettingsDock = QDockWidget(MainWindow)
        self.plotSettingsDock.setObjectName(u"plotSettingsDock")
        self.plotSettingsDock.setMinimumSize(QSize(200, 36))
        self.plotSettingsDock.setAutoFillBackground(False)
        self.plotSettingsDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents = QWidget()
        self.dockWidgetContents.setObjectName(u"dockWidgetContents")
        self.plotSettingsDock.setWidget(self.dockWidgetContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.plotSettingsDock)
        self.potentialEnergyDock = QDockWidget(MainWindow)
        self.potentialEnergyDock.setObjectName(u"potentialEnergyDock")
        self.potentialEnergyDock.setMinimumSize(QSize(200, 36))
        self.potentialEnergyDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents_2 = QWidget()
        self.dockWidgetContents_2.setObjectName(u"dockWidgetContents_2")
        self.potentialEnergyDock.setWidget(self.dockWidgetContents_2)
        MainWindow.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.potentialEnergyDock)
        self.solutionSettingsDock = QDockWidget(MainWindow)
        self.solutionSettingsDock.setObjectName(u"solutionSettingsDock")
        self.solutionSettingsDock.setMinimumSize(QSize(200, 36))
        self.solutionSettingsDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents_3 = QWidget()
        self.dockWidgetContents_3.setObjectName(u"dockWidgetContents_3")
        self.solutionSettingsDock.setWidget(self.dockWidgetContents_3)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.solutionSettingsDock)
        self.displayQuantitiesDock = QDockWidget(MainWindow)
        self.displayQuantitiesDock.setObjectName(u"displayQuantitiesDock")
        self.displayQuantitiesDock.setMinimumSize(QSize(200, 36))
        self.displayQuantitiesDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents_4 = QWidget()
        self.dockWidgetContents_4.setObjectName(u"dockWidgetContents_4")
        self.displayQuantitiesDock.setWidget(self.dockWidgetContents_4)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.displayQuantitiesDock)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuEdit.menuAction())
        self.menubar.addAction(self.menuView.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        self.menuFile.addAction(self.actionOpen)
        self.menuFile.addAction(self.actionRecent)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionSave_2)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionOpen.setText(QCoreApplication.translate("MainWindow", u"Open", None))
        self.actionRecent.setText(QCoreApplication.translate("MainWindow", u"Recent", None))
        self.actionSave.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.actionSave_2.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.wavefnPlot.setWindowTitle(QCoreApplication.translate("MainWindow", u"Wavefunction Plot", None))
        self.enrgLdrPlot.setWindowTitle(QCoreApplication.translate("MainWindow", u"Energy Ladder Plot", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuEdit.setTitle(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.menuView.setTitle(QCoreApplication.translate("MainWindow", u"View", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
        self.plotSettingsDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Plot Settings", None))
        self.potentialEnergyDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Potential Energy", None))
        self.solutionSettingsDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Solution Settings", None))
        self.displayQuantitiesDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Display Quantities", None))
    # retranslateUi

