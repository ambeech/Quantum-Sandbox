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
from PySide6.QtWidgets import (QApplication, QCheckBox, QDockWidget, QFormLayout,
    QLabel, QLayout, QLineEdit, QMainWindow,
    QMenu, QMenuBar, QPlainTextEdit, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QStatusBar,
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
        self.actionWavefunction_Plot = QAction(MainWindow)
        self.actionWavefunction_Plot.setObjectName(u"actionWavefunction_Plot")
        self.actionWavefunction_Plot.setCheckable(True)
        self.actionWavefunction_Plot.setChecked(True)
        self.actionEnergy_Ladder_Plot = QAction(MainWindow)
        self.actionEnergy_Ladder_Plot.setObjectName(u"actionEnergy_Ladder_Plot")
        self.actionEnergy_Ladder_Plot.setCheckable(True)
        self.actionEnergy_vs_Parameter_Plot = QAction(MainWindow)
        self.actionEnergy_vs_Parameter_Plot.setObjectName(u"actionEnergy_vs_Parameter_Plot")
        self.actionEnergy_vs_Parameter_Plot.setCheckable(True)
        self.actionPlot_Settings_Dock = QAction(MainWindow)
        self.actionPlot_Settings_Dock.setObjectName(u"actionPlot_Settings_Dock")
        self.actionPlot_Settings_Dock.setCheckable(True)
        self.actionPlot_Settings_Dock.setChecked(True)
        self.actionPotential_Energy_Dock = QAction(MainWindow)
        self.actionPotential_Energy_Dock.setObjectName(u"actionPotential_Energy_Dock")
        self.actionPotential_Energy_Dock.setCheckable(True)
        self.actionPotential_Energy_Dock.setChecked(True)
        self.actionSolution_Settings_Dock = QAction(MainWindow)
        self.actionSolution_Settings_Dock.setObjectName(u"actionSolution_Settings_Dock")
        self.actionSolution_Settings_Dock.setCheckable(True)
        self.actionSolution_Settings_Dock.setChecked(True)
        self.actionFullscreen_Wavefunction_Plot = QAction(MainWindow)
        self.actionFullscreen_Wavefunction_Plot.setObjectName(u"actionFullscreen_Wavefunction_Plot")
        self.actionFullscreen_Energy_Ladder_Plot = QAction(MainWindow)
        self.actionFullscreen_Energy_Ladder_Plot.setObjectName(u"actionFullscreen_Energy_Ladder_Plot")
        self.actionFullscreen_Energy_vs_Parameter_Plot = QAction(MainWindow)
        self.actionFullscreen_Energy_vs_Parameter_Plot.setObjectName(u"actionFullscreen_Energy_vs_Parameter_Plot")
        self.actionDisplay_Solutions_Dock = QAction(MainWindow)
        self.actionDisplay_Solutions_Dock.setObjectName(u"actionDisplay_Solutions_Dock")
        self.actionDisplay_Solutions_Dock.setCheckable(True)
        self.actionDisplay_Solutions_Dock.setChecked(True)
        self.actionWavefunction_Plot_2 = QAction(MainWindow)
        self.actionWavefunction_Plot_2.setObjectName(u"actionWavefunction_Plot_2")
        self.actionEnergy_Ladder_Plot_2 = QAction(MainWindow)
        self.actionEnergy_Ladder_Plot_2.setObjectName(u"actionEnergy_Ladder_Plot_2")
        self.actionEnergy_vs_Parameter_Plot_2 = QAction(MainWindow)
        self.actionEnergy_vs_Parameter_Plot_2.setObjectName(u"actionEnergy_vs_Parameter_Plot_2")
        self.actionAll = QAction(MainWindow)
        self.actionAll.setObjectName(u"actionAll")
        self.actionAll_Plots = QAction(MainWindow)
        self.actionAll_Plots.setObjectName(u"actionAll_Plots")
        self.actionHow_to_Use_This_Module = QAction(MainWindow)
        self.actionHow_to_Use_This_Module.setObjectName(u"actionHow_to_Use_This_Module")
        self.actionPlots_in_Separate_Windows = QAction(MainWindow)
        self.actionPlots_in_Separate_Windows.setObjectName(u"actionPlots_in_Separate_Windows")
        self.actionAll_Plots_Side_by_Side = QAction(MainWindow)
        self.actionAll_Plots_Side_by_Side.setObjectName(u"actionAll_Plots_Side_by_Side")
        self.actionPlots_in_Separate_Windows_2 = QAction(MainWindow)
        self.actionPlots_in_Separate_Windows_2.setObjectName(u"actionPlots_in_Separate_Windows_2")
        self.actionPlots_in_Separate_Windows_2.setCheckable(True)
        self.actionPlots_in_Separate_Windows_2.setChecked(True)
        self.actionPlots_in_Same_Window = QAction(MainWindow)
        self.actionPlots_in_Same_Window.setObjectName(u"actionPlots_in_Same_Window")
        self.actionPlots_in_Same_Window.setCheckable(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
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
        self.menuView_Fullscreen = QMenu(self.menuView)
        self.menuView_Fullscreen.setObjectName(u"menuView_Fullscreen")
        self.menuPlot_Mode_2 = QMenu(self.menuView)
        self.menuPlot_Mode_2.setObjectName(u"menuPlot_Mode_2")
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.plotSettingsDock = QDockWidget(MainWindow)
        self.plotSettingsDock.setObjectName(u"plotSettingsDock")
        self.plotSettingsDock.setMinimumSize(QSize(200, 258))
        self.plotSettingsDock.setAutoFillBackground(False)
        self.plotSettingsDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents = QWidget()
        self.dockWidgetContents.setObjectName(u"dockWidgetContents")
        self.verticalLayout_2 = QVBoxLayout(self.dockWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.plotSettingsScrollArea = QScrollArea(self.dockWidgetContents)
        self.plotSettingsScrollArea.setObjectName(u"plotSettingsScrollArea")
        self.plotSettingsScrollArea.setWidgetResizable(True)
        self.plotSettingsScrollArea.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, -193, 234, 507))
        self.verticalLayout_7 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.formLayout.setLabelAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.formLayout.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.xMinLabel = QLabel(self.scrollAreaWidgetContents)
        self.xMinLabel.setObjectName(u"xMinLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.xMinLabel)

        self.xMaxLabel = QLabel(self.scrollAreaWidgetContents)
        self.xMaxLabel.setObjectName(u"xMaxLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.xMaxLabel)

        self.VMinLabel = QLabel(self.scrollAreaWidgetContents)
        self.VMinLabel.setObjectName(u"VMinLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.VMinLabel)

        self.VMaxLabel = QLabel(self.scrollAreaWidgetContents)
        self.VMaxLabel.setObjectName(u"VMaxLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.VMaxLabel)

        self.SolnMinLabel = QLabel(self.scrollAreaWidgetContents)
        self.SolnMinLabel.setObjectName(u"SolnMinLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.SolnMinLabel)

        self.SolnMaxLabel = QLabel(self.scrollAreaWidgetContents)
        self.SolnMaxLabel.setObjectName(u"SolnMaxLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.SolnMaxLabel)

        self.autoRangePushButton = QPushButton(self.scrollAreaWidgetContents)
        self.autoRangePushButton.setObjectName(u"autoRangePushButton")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.SpanningRole, self.autoRangePushButton)

        self.xMinLineEdit = QLineEdit(self.scrollAreaWidgetContents)
        self.xMinLineEdit.setObjectName(u"xMinLineEdit")
        self.xMinLineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.xMinLineEdit)

        self.xMaxLineEdit = QLineEdit(self.scrollAreaWidgetContents)
        self.xMaxLineEdit.setObjectName(u"xMaxLineEdit")
        self.xMaxLineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.xMaxLineEdit)

        self.VMinLineEdit = QLineEdit(self.scrollAreaWidgetContents)
        self.VMinLineEdit.setObjectName(u"VMinLineEdit")
        self.VMinLineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.VMinLineEdit)

        self.VMaxLineEdit = QLineEdit(self.scrollAreaWidgetContents)
        self.VMaxLineEdit.setObjectName(u"VMaxLineEdit")
        self.VMaxLineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.VMaxLineEdit)

        self.solnMinLineEdit = QLineEdit(self.scrollAreaWidgetContents)
        self.solnMinLineEdit.setObjectName(u"solnMinLineEdit")
        self.solnMinLineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.solnMinLineEdit)

        self.solnMaxLineEdit = QLineEdit(self.scrollAreaWidgetContents)
        self.solnMaxLineEdit.setObjectName(u"solnMaxLineEdit")
        self.solnMaxLineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.solnMaxLineEdit)


        self.verticalLayout_3.addLayout(self.formLayout)

        self.showGridCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showGridCheckBox.setObjectName(u"showGridCheckBox")
        self.showGridCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showGridCheckBox)

        self.showAxesCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showAxesCheckBox.setObjectName(u"showAxesCheckBox")
        self.showAxesCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showAxesCheckBox)

        self.showAxisLabelsCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showAxisLabelsCheckBox.setObjectName(u"showAxisLabelsCheckBox")
        self.showAxisLabelsCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showAxisLabelsCheckBox)

        self.showXTicksCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showXTicksCheckBox.setObjectName(u"showXTicksCheckBox")
        self.showXTicksCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showXTicksCheckBox)

        self.showVTicksCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showVTicksCheckBox.setObjectName(u"showVTicksCheckBox")
        self.showVTicksCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showVTicksCheckBox)

        self.showSolnTicksCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showSolnTicksCheckBox.setObjectName(u"showSolnTicksCheckBox")
        self.showSolnTicksCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showSolnTicksCheckBox)

        self.showBoldVZeroLineCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showBoldVZeroLineCheckBox.setObjectName(u"showBoldVZeroLineCheckBox")
        self.showBoldVZeroLineCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showBoldVZeroLineCheckBox)

        self.showBoldSolnZeroLineCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showBoldSolnZeroLineCheckBox.setObjectName(u"showBoldSolnZeroLineCheckBox")
        self.showBoldSolnZeroLineCheckBox.setChecked(True)

        self.verticalLayout_3.addWidget(self.showBoldSolnZeroLineCheckBox)

        self.showLegendCheckBox = QCheckBox(self.scrollAreaWidgetContents)
        self.showLegendCheckBox.setObjectName(u"showLegendCheckBox")

        self.verticalLayout_3.addWidget(self.showLegendCheckBox)


        self.verticalLayout_7.addLayout(self.verticalLayout_3)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer)

        self.plotSettingsScrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_2.addWidget(self.plotSettingsScrollArea)

        self.plotSettingsDock.setWidget(self.dockWidgetContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.plotSettingsDock)
        self.potentialEnergyDock = QDockWidget(MainWindow)
        self.potentialEnergyDock.setObjectName(u"potentialEnergyDock")
        self.potentialEnergyDock.setMinimumSize(QSize(200, 108))
        self.potentialEnergyDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents_2 = QWidget()
        self.dockWidgetContents_2.setObjectName(u"dockWidgetContents_2")
        self.verticalLayout_4 = QVBoxLayout(self.dockWidgetContents_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.potentialEnergyScrollArea = QScrollArea(self.dockWidgetContents_2)
        self.potentialEnergyScrollArea.setObjectName(u"potentialEnergyScrollArea")
        self.potentialEnergyScrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 248, 256))
        self.verticalLayout_11 = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.VFunctionLabel = QLabel(self.scrollAreaWidgetContents_2)
        self.VFunctionLabel.setObjectName(u"VFunctionLabel")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.VFunctionLabel.sizePolicy().hasHeightForWidth())
        self.VFunctionLabel.setSizePolicy(sizePolicy)
        self.VFunctionLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_8.addWidget(self.VFunctionLabel)

        self.VFunctionTextEdit = QPlainTextEdit(self.scrollAreaWidgetContents_2)
        self.VFunctionTextEdit.setObjectName(u"VFunctionTextEdit")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.VFunctionTextEdit.sizePolicy().hasHeightForWidth())
        self.VFunctionTextEdit.setSizePolicy(sizePolicy1)
        self.VFunctionTextEdit.setMaximumSize(QSize(226, 183))
        self.VFunctionTextEdit.setBaseSize(QSize(0, 0))

        self.verticalLayout_8.addWidget(self.VFunctionTextEdit)

        self.syntaxInfoPushButton = QPushButton(self.scrollAreaWidgetContents_2)
        self.syntaxInfoPushButton.setObjectName(u"syntaxInfoPushButton")

        self.verticalLayout_8.addWidget(self.syntaxInfoPushButton)


        self.verticalLayout_10.addLayout(self.verticalLayout_8)

        self.defCustomFnPushButton = QPushButton(self.scrollAreaWidgetContents_2)
        self.defCustomFnPushButton.setObjectName(u"defCustomFnPushButton")

        self.verticalLayout_10.addWidget(self.defCustomFnPushButton)


        self.verticalLayout_11.addLayout(self.verticalLayout_10)

        self.verticalSpacer_2 = QSpacerItem(20, 36, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_11.addItem(self.verticalSpacer_2)

        self.potentialEnergyScrollArea.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_4.addWidget(self.potentialEnergyScrollArea)

        self.potentialEnergyDock.setWidget(self.dockWidgetContents_2)
        MainWindow.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.potentialEnergyDock)
        self.solutionSettingsDock = QDockWidget(MainWindow)
        self.solutionSettingsDock.setObjectName(u"solutionSettingsDock")
        self.solutionSettingsDock.setMinimumSize(QSize(200, 108))
        self.solutionSettingsDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents_3 = QWidget()
        self.dockWidgetContents_3.setObjectName(u"dockWidgetContents_3")
        self.verticalLayout_5 = QVBoxLayout(self.dockWidgetContents_3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.solutionSettingsScrollArea = QScrollArea(self.dockWidgetContents_3)
        self.solutionSettingsScrollArea.setObjectName(u"solutionSettingsScrollArea")
        self.solutionSettingsScrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 180, 285))
        self.solutionSettingsScrollArea.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_5.addWidget(self.solutionSettingsScrollArea)

        self.solutionSettingsDock.setWidget(self.dockWidgetContents_3)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.solutionSettingsDock)
        self.displaySolutionsDock = QDockWidget(MainWindow)
        self.displaySolutionsDock.setObjectName(u"displaySolutionsDock")
        self.displaySolutionsDock.setMinimumSize(QSize(200, 108))
        self.displaySolutionsDock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea|Qt.DockWidgetArea.RightDockWidgetArea)
        self.dockWidgetContents_4 = QWidget()
        self.dockWidgetContents_4.setObjectName(u"dockWidgetContents_4")
        self.verticalLayout_6 = QVBoxLayout(self.dockWidgetContents_4)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.displaySolutionsScrollArea = QScrollArea(self.dockWidgetContents_4)
        self.displaySolutionsScrollArea.setObjectName(u"displaySolutionsScrollArea")
        self.displaySolutionsScrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_4 = QWidget()
        self.scrollAreaWidgetContents_4.setObjectName(u"scrollAreaWidgetContents_4")
        self.scrollAreaWidgetContents_4.setGeometry(QRect(0, 0, 180, 285))
        self.displaySolutionsScrollArea.setWidget(self.scrollAreaWidgetContents_4)

        self.verticalLayout_6.addWidget(self.displaySolutionsScrollArea)

        self.displaySolutionsDock.setWidget(self.dockWidgetContents_4)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.displaySolutionsDock)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuEdit.menuAction())
        self.menubar.addAction(self.menuView.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        self.menuFile.addAction(self.actionOpen)
        self.menuFile.addAction(self.actionRecent)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionSave_2)
        self.menuView.addAction(self.menuPlot_Mode_2.menuAction())
        self.menuView.addSeparator()
        self.menuView.addAction(self.actionWavefunction_Plot)
        self.menuView.addAction(self.actionEnergy_Ladder_Plot)
        self.menuView.addAction(self.actionEnergy_vs_Parameter_Plot)
        self.menuView.addSeparator()
        self.menuView.addAction(self.actionPlot_Settings_Dock)
        self.menuView.addAction(self.actionPotential_Energy_Dock)
        self.menuView.addAction(self.actionSolution_Settings_Dock)
        self.menuView.addAction(self.actionDisplay_Solutions_Dock)
        self.menuView.addSeparator()
        self.menuView.addAction(self.menuView_Fullscreen.menuAction())
        self.menuView_Fullscreen.addAction(self.actionWavefunction_Plot_2)
        self.menuView_Fullscreen.addAction(self.actionEnergy_Ladder_Plot_2)
        self.menuView_Fullscreen.addAction(self.actionEnergy_vs_Parameter_Plot_2)
        self.menuView_Fullscreen.addAction(self.actionAll_Plots)
        self.menuView_Fullscreen.addAction(self.actionAll_Plots_Side_by_Side)
        self.menuPlot_Mode_2.addAction(self.actionPlots_in_Separate_Windows_2)
        self.menuPlot_Mode_2.addAction(self.actionPlots_in_Same_Window)
        self.menuHelp.addAction(self.actionHow_to_Use_This_Module)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Time-Independent Schrodinger Equation (1D)", None))
        self.actionOpen.setText(QCoreApplication.translate("MainWindow", u"Open", None))
        self.actionRecent.setText(QCoreApplication.translate("MainWindow", u"Open Recent", None))
        self.actionSave.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.actionSave_2.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.actionWavefunction_Plot.setText(QCoreApplication.translate("MainWindow", u"Wavefunction Plot", None))
        self.actionEnergy_Ladder_Plot.setText(QCoreApplication.translate("MainWindow", u"Energy Ladder Plot", None))
        self.actionEnergy_vs_Parameter_Plot.setText(QCoreApplication.translate("MainWindow", u"Energy vs. Parameter Plot", None))
        self.actionPlot_Settings_Dock.setText(QCoreApplication.translate("MainWindow", u"Plot Settings Dock", None))
        self.actionPotential_Energy_Dock.setText(QCoreApplication.translate("MainWindow", u"Potential Energy Dock", None))
        self.actionSolution_Settings_Dock.setText(QCoreApplication.translate("MainWindow", u"Solution Settings Dock", None))
        self.actionFullscreen_Wavefunction_Plot.setText(QCoreApplication.translate("MainWindow", u"Fullscreen Wavefunction Plot", None))
        self.actionFullscreen_Energy_Ladder_Plot.setText(QCoreApplication.translate("MainWindow", u"Fullscreen Energy Ladder Plot", None))
        self.actionFullscreen_Energy_vs_Parameter_Plot.setText(QCoreApplication.translate("MainWindow", u"Fullscreen Energy vs. Parameter Plot", None))
        self.actionDisplay_Solutions_Dock.setText(QCoreApplication.translate("MainWindow", u"Display Solutions Dock", None))
        self.actionWavefunction_Plot_2.setText(QCoreApplication.translate("MainWindow", u"Wavefunction Plot", None))
        self.actionEnergy_Ladder_Plot_2.setText(QCoreApplication.translate("MainWindow", u"Energy Ladder Plot", None))
        self.actionEnergy_vs_Parameter_Plot_2.setText(QCoreApplication.translate("MainWindow", u"Energy vs. Parameter Plot", None))
        self.actionAll.setText(QCoreApplication.translate("MainWindow", u"All", None))
        self.actionAll_Plots.setText(QCoreApplication.translate("MainWindow", u"All Plots (Tabbed View)", None))
        self.actionHow_to_Use_This_Module.setText(QCoreApplication.translate("MainWindow", u"How to Use This Module", None))
        self.actionPlots_in_Separate_Windows.setText(QCoreApplication.translate("MainWindow", u"Plots in Separate Windows", None))
        self.actionAll_Plots_Side_by_Side.setText(QCoreApplication.translate("MainWindow", u"All Plots (Side-by-Side)", None))
        self.actionPlots_in_Separate_Windows_2.setText(QCoreApplication.translate("MainWindow", u"Plots in Separate Windows", None))
        self.actionPlots_in_Same_Window.setText(QCoreApplication.translate("MainWindow", u"Plots in Same Window", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuEdit.setTitle(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.menuView.setTitle(QCoreApplication.translate("MainWindow", u"View", None))
        self.menuView_Fullscreen.setTitle(QCoreApplication.translate("MainWindow", u"View Fullscreen", None))
        self.menuPlot_Mode_2.setTitle(QCoreApplication.translate("MainWindow", u"Plot Mode", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
        self.plotSettingsDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Plot Settings", None))
        self.xMinLabel.setText(QCoreApplication.translate("MainWindow", u"x Min.", None))
        self.xMaxLabel.setText(QCoreApplication.translate("MainWindow", u"x Max.", None))
        self.VMinLabel.setText(QCoreApplication.translate("MainWindow", u"V Min.", None))
        self.VMaxLabel.setText(QCoreApplication.translate("MainWindow", u"V Max.", None))
        self.SolnMinLabel.setText(QCoreApplication.translate("MainWindow", u"Soln. Min.", None))
        self.SolnMaxLabel.setText(QCoreApplication.translate("MainWindow", u"Soln. Max.", None))
        self.autoRangePushButton.setText(QCoreApplication.translate("MainWindow", u"Auto Range", None))
        self.showGridCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Grid", None))
        self.showAxesCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Axes", None))
        self.showAxisLabelsCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Axis Labels", None))
        self.showXTicksCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show x Ticks", None))
        self.showVTicksCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show V Ticks", None))
        self.showSolnTicksCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Soln. Ticks", None))
        self.showBoldVZeroLineCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Bold V Zero-Line", None))
        self.showBoldSolnZeroLineCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Bold Soln. Zero-Line", None))
        self.showLegendCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Legend", None))
        self.potentialEnergyDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Potential Energy", None))
        self.VFunctionLabel.setText(QCoreApplication.translate("MainWindow", u"Potential Energy Function\n"
"V(x) =", None))
        self.VFunctionTextEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"0", None))
        self.syntaxInfoPushButton.setText(QCoreApplication.translate("MainWindow", u"Syntax Information", None))
        self.defCustomFnPushButton.setText(QCoreApplication.translate("MainWindow", u"Define a Custom Function", None))
        self.solutionSettingsDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Solution Settings", None))
        self.displaySolutionsDock.setWindowTitle(QCoreApplication.translate("MainWindow", u"Display Solutions", None))
    # retranslateUi

