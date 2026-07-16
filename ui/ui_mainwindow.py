# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QStatusBar,
    QToolBox, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(970, 688)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.titleLayout = QVBoxLayout()
        self.titleLayout.setObjectName(u"titleLayout")
        self.topVertSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.titleLayout.addItem(self.topVertSpacer)

        self.qSandboxLabel = QLabel(self.centralwidget)
        self.qSandboxLabel.setObjectName(u"qSandboxLabel")
        font = QFont()
        font.setPointSize(35)
        font.setBold(True)
        self.qSandboxLabel.setFont(font)
        self.qSandboxLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.titleLayout.addWidget(self.qSandboxLabel)

        self.midVertSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.titleLayout.addItem(self.midVertSpacer)

        self.optionsOuterLayout = QHBoxLayout()
        self.optionsOuterLayout.setObjectName(u"optionsOuterLayout")
        self.leftHorzSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.optionsOuterLayout.addItem(self.leftHorzSpacer)

        self.optionsInnerLayout = QVBoxLayout()
        self.optionsInnerLayout.setObjectName(u"optionsInnerLayout")
        self.aboutQtButton = QPushButton(self.centralwidget)
        self.aboutQtButton.setObjectName(u"aboutQtButton")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.aboutQtButton.sizePolicy().hasHeightForWidth())
        self.aboutQtButton.setSizePolicy(sizePolicy)

        self.optionsInnerLayout.addWidget(self.aboutQtButton)

        self.aboutAppButton = QPushButton(self.centralwidget)
        self.aboutAppButton.setObjectName(u"aboutAppButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.aboutAppButton.sizePolicy().hasHeightForWidth())
        self.aboutAppButton.setSizePolicy(sizePolicy1)
        self.aboutAppButton.setMinimumSize(QSize(0, 0))

        self.optionsInnerLayout.addWidget(self.aboutAppButton)

        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy1.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy1)

        self.optionsInnerLayout.addWidget(self.pushButton)

        self.optionsInnerLayout.setStretch(0, 1)
        self.optionsInnerLayout.setStretch(1, 1)
        self.optionsInnerLayout.setStretch(2, 1)

        self.optionsOuterLayout.addLayout(self.optionsInnerLayout)

        self.rightHorzSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.optionsOuterLayout.addItem(self.rightHorzSpacer)


        self.titleLayout.addLayout(self.optionsOuterLayout)

        self.botVertSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.titleLayout.addItem(self.botVertSpacer)


        self.horizontalLayout.addLayout(self.titleLayout)

        self.modulesFrame = QFrame(self.centralwidget)
        self.modulesFrame.setObjectName(u"modulesFrame")
        self.modulesFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.modulesFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.modulesFrame)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.modulesLabel = QLabel(self.modulesFrame)
        self.modulesLabel.setObjectName(u"modulesLabel")
        font1 = QFont()
        font1.setPointSize(24)
        font1.setBold(True)
        self.modulesLabel.setFont(font1)

        self.verticalLayout.addWidget(self.modulesLabel)

        self.modulesScrollArea = QScrollArea(self.modulesFrame)
        self.modulesScrollArea.setObjectName(u"modulesScrollArea")
        self.modulesScrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 607, 555))
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.modulesToolbox = QToolBox(self.scrollAreaWidgetContents)
        self.modulesToolbox.setObjectName(u"modulesToolbox")
        font2 = QFont()
        font2.setPointSize(16)
        self.modulesToolbox.setFont(font2)
        self.tisePage = QWidget()
        self.tisePage.setObjectName(u"tisePage")
        self.tisePage.setGeometry(QRect(0, 0, 432, 257))
        self.modulesToolbox.addItem(self.tisePage, u"Time-Independent Schrodinger Equation")
        self.tdsePage = QWidget()
        self.tdsePage.setObjectName(u"tdsePage")
        self.tdsePage.setGeometry(QRect(0, 0, 432, 257))
        self.modulesToolbox.addItem(self.tdsePage, u"Time-Dependent Schrodinger Equation")
        self.measurementPage = QWidget()
        self.measurementPage.setObjectName(u"measurementPage")
        self.measurementPage.setGeometry(QRect(0, 0, 589, 257))
        self.modulesToolbox.addItem(self.measurementPage, u"Measurement")
        self.multipleParticles = QWidget()
        self.multipleParticles.setObjectName(u"multipleParticles")
        self.multipleParticles.setGeometry(QRect(0, 0, 432, 257))
        self.modulesToolbox.addItem(self.multipleParticles, u"Multiple Particles")
        self.solidStatePage = QWidget()
        self.solidStatePage.setObjectName(u"solidStatePage")
        self.solidStatePage.setGeometry(QRect(0, 0, 432, 257))
        self.modulesToolbox.addItem(self.solidStatePage, u"Solid State Physics")
        self.quantumComputingPage = QWidget()
        self.quantumComputingPage.setObjectName(u"quantumComputingPage")
        self.quantumComputingPage.setGeometry(QRect(0, 0, 432, 257))
        self.modulesToolbox.addItem(self.quantumComputingPage, u"Quantum Computing")
        self.samplesPage = QWidget()
        self.samplesPage.setObjectName(u"samplesPage")
        self.samplesPage.setGeometry(QRect(0, 0, 432, 257))
        self.modulesToolbox.addItem(self.samplesPage, u"Sample Simulations")

        self.verticalLayout_2.addWidget(self.modulesToolbox)

        self.modulesScrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout.addWidget(self.modulesScrollArea)


        self.horizontalLayout.addWidget(self.modulesFrame)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 2)

        self.verticalLayout_3.addLayout(self.horizontalLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 970, 23))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())

        self.retranslateUi(MainWindow)

        self.modulesToolbox.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Quantum Sandbox", None))
        self.qSandboxLabel.setText(QCoreApplication.translate("MainWindow", u"Quantum\n"
"Sandbox", None))
        self.aboutQtButton.setText(QCoreApplication.translate("MainWindow", u"About Qt", None))
        self.aboutAppButton.setText(QCoreApplication.translate("MainWindow", u"About Quantum Sandbox", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.modulesLabel.setText(QCoreApplication.translate("MainWindow", u"Modules", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.tisePage), QCoreApplication.translate("MainWindow", u"Time-Independent Schrodinger Equation", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.tdsePage), QCoreApplication.translate("MainWindow", u"Time-Dependent Schrodinger Equation", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.measurementPage), QCoreApplication.translate("MainWindow", u"Measurement", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.multipleParticles), QCoreApplication.translate("MainWindow", u"Multiple Particles", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.solidStatePage), QCoreApplication.translate("MainWindow", u"Solid State Physics", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.quantumComputingPage), QCoreApplication.translate("MainWindow", u"Quantum Computing", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.samplesPage), QCoreApplication.translate("MainWindow", u"Sample Simulations", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

