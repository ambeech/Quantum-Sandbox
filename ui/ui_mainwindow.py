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
    QLayout, QMainWindow, QMenu, QMenuBar,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QStatusBar, QToolBox, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 700)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(600, 450))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(9, -1, -1, -1)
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
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy1)

        self.optionsInnerLayout.addWidget(self.pushButton)

        self.aboutAppButton = QPushButton(self.centralwidget)
        self.aboutAppButton.setObjectName(u"aboutAppButton")
        sizePolicy1.setHeightForWidth(self.aboutAppButton.sizePolicy().hasHeightForWidth())
        self.aboutAppButton.setSizePolicy(sizePolicy1)
        self.aboutAppButton.setMinimumSize(QSize(0, 0))

        self.optionsInnerLayout.addWidget(self.aboutAppButton)

        self.aboutQtButton = QPushButton(self.centralwidget)
        self.aboutQtButton.setObjectName(u"aboutQtButton")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.aboutQtButton.sizePolicy().hasHeightForWidth())
        self.aboutQtButton.setSizePolicy(sizePolicy2)

        self.optionsInnerLayout.addWidget(self.aboutQtButton)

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
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 745, 567))
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.modulesToolbox = QToolBox(self.scrollAreaWidgetContents)
        self.modulesToolbox.setObjectName(u"modulesToolbox")
        font2 = QFont()
        font2.setPointSize(16)
        self.modulesToolbox.setFont(font2)
        self.tisePage = QWidget()
        self.tisePage.setObjectName(u"tisePage")
        self.tisePage.setGeometry(QRect(0, 0, 727, 269))
        self.verticalLayout_4 = QVBoxLayout(self.tisePage)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.tiseStartLayout = QHBoxLayout()
        self.tiseStartLayout.setObjectName(u"tiseStartLayout")
        self.tiseStartLayout.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.tise1DStartButton = QPushButton(self.tisePage)
        self.tise1DStartButton.setObjectName(u"tise1DStartButton")

        self.tiseStartLayout.addWidget(self.tise1DStartButton)

        self.tise2DStartButton = QPushButton(self.tisePage)
        self.tise2DStartButton.setObjectName(u"tise2DStartButton")

        self.tiseStartLayout.addWidget(self.tise2DStartButton)

        self.tise3DStartButton = QPushButton(self.tisePage)
        self.tise3DStartButton.setObjectName(u"tise3DStartButton")

        self.tiseStartLayout.addWidget(self.tise3DStartButton)

        self.tiseStartLayoutSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.tiseStartLayout.addItem(self.tiseStartLayoutSpacer)


        self.verticalLayout_4.addLayout(self.tiseStartLayout)

        self.tiseDescLayout = QHBoxLayout()
        self.tiseDescLayout.setObjectName(u"tiseDescLayout")
        self.tiseDescLeftScraper = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.tiseDescLayout.addItem(self.tiseDescLeftScraper)

        self.tiseDescLabel = QLabel(self.tisePage)
        self.tiseDescLabel.setObjectName(u"tiseDescLabel")
        font3 = QFont()
        font3.setPointSize(10)
        self.tiseDescLabel.setFont(font3)
        self.tiseDescLabel.setWordWrap(True)

        self.tiseDescLayout.addWidget(self.tiseDescLabel)

        self.tiseDescRightSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.tiseDescLayout.addItem(self.tiseDescRightSpacer)

        self.tiseDescLayout.setStretch(0, 1)
        self.tiseDescLayout.setStretch(1, 50)
        self.tiseDescLayout.setStretch(2, 1)

        self.verticalLayout_4.addLayout(self.tiseDescLayout)

        self.modulesToolbox.addItem(self.tisePage, u"Time-Independent Schrodinger Equation")
        self.tdsePage = QWidget()
        self.tdsePage.setObjectName(u"tdsePage")
        self.tdsePage.setGeometry(QRect(0, 0, 727, 269))
        self.modulesToolbox.addItem(self.tdsePage, u"Time-Dependent Schrodinger Equation")
        self.measurementPage = QWidget()
        self.measurementPage.setObjectName(u"measurementPage")
        self.measurementPage.setGeometry(QRect(0, 0, 727, 269))
        self.modulesToolbox.addItem(self.measurementPage, u"Measurement")
        self.multipleParticles = QWidget()
        self.multipleParticles.setObjectName(u"multipleParticles")
        self.multipleParticles.setGeometry(QRect(0, 0, 727, 269))
        self.modulesToolbox.addItem(self.multipleParticles, u"Multiple Particles")
        self.solidStatePage = QWidget()
        self.solidStatePage.setObjectName(u"solidStatePage")
        self.solidStatePage.setGeometry(QRect(0, 0, 727, 269))
        self.modulesToolbox.addItem(self.solidStatePage, u"Solid State Physics")
        self.quantumComputingPage = QWidget()
        self.quantumComputingPage.setObjectName(u"quantumComputingPage")
        self.quantumComputingPage.setGeometry(QRect(0, 0, 727, 269))
        self.modulesToolbox.addItem(self.quantumComputingPage, u"Quantum Computing")
        self.samplesPage = QWidget()
        self.samplesPage.setObjectName(u"samplesPage")
        self.samplesPage.setGeometry(QRect(0, 0, 727, 269))
        self.modulesToolbox.addItem(self.samplesPage, u"Sample Simulations")

        self.verticalLayout_2.addWidget(self.modulesToolbox)

        self.modulesScrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout.addWidget(self.modulesScrollArea)


        self.horizontalLayout.addWidget(self.modulesFrame)

        self.horizontalLayout.setStretch(0, 2)
        self.horizontalLayout.setStretch(1, 5)

        self.verticalLayout_3.addLayout(self.horizontalLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1100, 23))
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

        self.modulesToolbox.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Quantum Sandbox", None))
        self.qSandboxLabel.setText(QCoreApplication.translate("MainWindow", u"Quantum\n"
"Sandbox", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.aboutAppButton.setText(QCoreApplication.translate("MainWindow", u"About Quantum Sandbox", None))
        self.aboutQtButton.setText(QCoreApplication.translate("MainWindow", u"About Qt", None))
        self.modulesLabel.setText(QCoreApplication.translate("MainWindow", u"Modules", None))
        self.tise1DStartButton.setText(QCoreApplication.translate("MainWindow", u"Start (1D)", None))
        self.tise2DStartButton.setText(QCoreApplication.translate("MainWindow", u"Start (2D)", None))
        self.tise3DStartButton.setText(QCoreApplication.translate("MainWindow", u"Start (3D)", None))
        self.tiseDescLabel.setText(QCoreApplication.translate("MainWindow", u"\n"
"This module numerically solves the time-independent Schrodinger equation (TISE) for an arbitrary potential energy function, represented in position-space. The user may select which eigenstates to solve for. The resulting wavefunctions will be plotted alongside the potential energy. The user may additionally plot an energy ladder diagram to visualize the eigenenergies of the system. Furthermore, several observabes can be calculated, and the system as a whole can be parametrized in terms of user-defined variables.\n"
"\n"
"This module has variants for 1D, 2D, and 3D systems. For the latter two, color maps are used to represent the wavefunction, and systems involving magnetic fields can be defined.\n"
"\n"
"Computations made using this module can be saved and used to construct initial states to be studied in the Time-Dependent Schrodinger Equation module.", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.tisePage), QCoreApplication.translate("MainWindow", u"Time-Independent Schrodinger Equation", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.tdsePage), QCoreApplication.translate("MainWindow", u"Time-Dependent Schrodinger Equation", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.measurementPage), QCoreApplication.translate("MainWindow", u"Measurement", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.multipleParticles), QCoreApplication.translate("MainWindow", u"Multiple Particles", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.solidStatePage), QCoreApplication.translate("MainWindow", u"Solid State Physics", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.quantumComputingPage), QCoreApplication.translate("MainWindow", u"Quantum Computing", None))
        self.modulesToolbox.setItemText(self.modulesToolbox.indexOf(self.samplesPage), QCoreApplication.translate("MainWindow", u"Sample Simulations", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuEdit.setTitle(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.menuView.setTitle(QCoreApplication.translate("MainWindow", u"View", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
    # retranslateUi

