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
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QTabWidget, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(977, 712)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.menuTabs = QTabWidget(self.centralwidget)
        self.menuTabs.setObjectName(u"menuTabs")
        self.menuTabs.setGeometry(QRect(30, 430, 901, 211))
        self.plotSettings = QWidget()
        self.plotSettings.setObjectName(u"plotSettings")
        self.menuTabs.addTab(self.plotSettings, "")
        self.potentialEnergy = QWidget()
        self.potentialEnergy.setObjectName(u"potentialEnergy")
        self.menuTabs.addTab(self.potentialEnergy, "")
        self.solutionSettings = QWidget()
        self.solutionSettings.setObjectName(u"solutionSettings")
        self.menuTabs.addTab(self.solutionSettings, "")
        self.displayQuantities = QWidget()
        self.displayQuantities.setObjectName(u"displayQuantities")
        self.menuTabs.addTab(self.displayQuantities, "")
        self.savedSolutions = QWidget()
        self.savedSolutions.setObjectName(u"savedSolutions")
        self.menuTabs.addTab(self.savedSolutions, "")
        self.plotWidget = QWidget(self.centralwidget)
        self.plotWidget.setObjectName(u"plotWidget")
        self.plotWidget.setGeometry(QRect(170, 30, 581, 371))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 977, 23))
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

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuEdit.menuAction())
        self.menubar.addAction(self.menuView.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())

        self.retranslateUi(MainWindow)

        self.menuTabs.setCurrentIndex(4)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.menuTabs.setTabText(self.menuTabs.indexOf(self.plotSettings), QCoreApplication.translate("MainWindow", u"Plot Settings", None))
        self.menuTabs.setTabText(self.menuTabs.indexOf(self.potentialEnergy), QCoreApplication.translate("MainWindow", u"Potential Energy", None))
        self.menuTabs.setTabText(self.menuTabs.indexOf(self.solutionSettings), QCoreApplication.translate("MainWindow", u"Solution Settings", None))
        self.menuTabs.setTabText(self.menuTabs.indexOf(self.displayQuantities), QCoreApplication.translate("MainWindow", u"Display Quantities", None))
        self.menuTabs.setTabText(self.menuTabs.indexOf(self.savedSolutions), QCoreApplication.translate("MainWindow", u"Saved Solutions", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuEdit.setTitle(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.menuView.setTitle(QCoreApplication.translate("MainWindow", u"View", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
    # retranslateUi

