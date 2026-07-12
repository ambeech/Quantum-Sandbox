# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tdsemainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QDialog, QFormLayout,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QProgressBar, QPushButton, QRadioButton, QScrollArea,
    QScrollBar, QSizePolicy, QSpacerItem, QTabWidget,
    QVBoxLayout, QWidget)

from qcustomplot import QCustomPlot

class Ui_TDSEMainWindow(object):
    def setupUi(self, TDSEMainWindow):
        if not TDSEMainWindow.objectName():
            TDSEMainWindow.setObjectName(u"TDSEMainWindow")
        TDSEMainWindow.resize(988, 644)
        self.verticalLayout_3 = QVBoxLayout(TDSEMainWindow)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.tabDSelect = QTabWidget(TDSEMainWindow)
        self.tabDSelect.setObjectName(u"tabDSelect")
        self.oneD = QWidget()
        self.oneD.setObjectName(u"oneD")
        self.verticalLayout_4 = QVBoxLayout(self.oneD)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_4)

        self.label = QLabel(self.oneD)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_2)

        self.updatePlot1dTD = QPushButton(self.oneD)
        self.updatePlot1dTD.setObjectName(u"updatePlot1dTD")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.updatePlot1dTD.sizePolicy().hasHeightForWidth())
        self.updatePlot1dTD.setSizePolicy(sizePolicy)

        self.verticalLayout_2.addWidget(self.updatePlot1dTD)

        self.progressBar = QProgressBar(self.oneD)
        self.progressBar.setObjectName(u"progressBar")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.progressBar.sizePolicy().hasHeightForWidth())
        self.progressBar.setSizePolicy(sizePolicy1)
        self.progressBar.setValue(24)

        self.verticalLayout_2.addWidget(self.progressBar)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.tdse1DTabInfoTD = QPushButton(self.oneD)
        self.tdse1DTabInfoTD.setObjectName(u"tdse1DTabInfoTD")
        sizePolicy.setHeightForWidth(self.tdse1DTabInfoTD.sizePolicy().hasHeightForWidth())
        self.tdse1DTabInfoTD.setSizePolicy(sizePolicy)

        self.verticalLayout_2.addWidget(self.tdse1DTabInfoTD)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_3)

        self.verticalLayout_2.setStretch(0, 1)
        self.verticalLayout_2.setStretch(1, 4)
        self.verticalLayout_2.setStretch(2, 1)
        self.verticalLayout_2.setStretch(3, 2)
        self.verticalLayout_2.setStretch(4, 1)
        self.verticalLayout_2.setStretch(5, 1)
        self.verticalLayout_2.setStretch(6, 2)
        self.verticalLayout_2.setStretch(7, 1)

        self.horizontalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.TDSEPlot1D = QCustomPlot(self.oneD)
        self.TDSEPlot1D.setObjectName(u"TDSEPlot1D")
        self.verticalLayout_8 = QVBoxLayout(self.TDSEPlot1D)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")

        self.verticalLayout.addWidget(self.TDSEPlot1D)

        self.tabs1d = QTabWidget(self.oneD)
        self.tabs1d.setObjectName(u"tabs1d")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.tabs1d.sizePolicy().hasHeightForWidth())
        self.tabs1d.setSizePolicy(sizePolicy2)
        self.plotsettings = QWidget()
        self.plotsettings.setObjectName(u"plotsettings")
        self.verticalLayout_11 = QVBoxLayout(self.plotsettings)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.formLayout_4 = QFormLayout()
        self.formLayout_4.setObjectName(u"formLayout_4")
        self.formLayout_4.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_5 = QLabel(self.plotsettings)
        self.label_5.setObjectName(u"label_5")

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.yminTD = QLineEdit(self.plotsettings)
        self.yminTD.setObjectName(u"yminTD")

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.FieldRole, self.yminTD)

        self.label_6 = QLabel(self.plotsettings)
        self.label_6.setObjectName(u"label_6")

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.ymaxTD = QLineEdit(self.plotsettings)
        self.ymaxTD.setObjectName(u"ymaxTD")

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ymaxTD)


        self.gridLayout.addLayout(self.formLayout_4, 1, 0, 1, 1)

        self.formLayout_3 = QFormLayout()
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.formLayout_3.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_2 = QLabel(self.plotsettings)
        self.label_2.setObjectName(u"label_2")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.xminTD = QLineEdit(self.plotsettings)
        self.xminTD.setObjectName(u"xminTD")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.xminTD)

        self.label_4 = QLabel(self.plotsettings)
        self.label_4.setObjectName(u"label_4")

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.xmaxTD = QLineEdit(self.plotsettings)
        self.xmaxTD.setObjectName(u"xmaxTD")

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.FieldRole, self.xmaxTD)


        self.gridLayout.addLayout(self.formLayout_3, 0, 0, 1, 1)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_10 = QLabel(self.plotsettings)
        self.label_10.setObjectName(u"label_10")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_10)

        self.yminRTD = QLineEdit(self.plotsettings)
        self.yminRTD.setObjectName(u"yminRTD")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.yminRTD)

        self.label_11 = QLabel(self.plotsettings)
        self.label_11.setObjectName(u"label_11")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_11)

        self.ymaxRTD = QLineEdit(self.plotsettings)
        self.ymaxRTD.setObjectName(u"ymaxRTD")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ymaxRTD)


        self.gridLayout.addLayout(self.formLayout, 1, 1, 1, 1)

        self.autoRange1dTD = QPushButton(self.plotsettings)
        self.autoRange1dTD.setObjectName(u"autoRange1dTD")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.autoRange1dTD.sizePolicy().hasHeightForWidth())
        self.autoRange1dTD.setSizePolicy(sizePolicy3)

        self.gridLayout.addWidget(self.autoRange1dTD, 0, 1, 1, 1)

        self.gridLayout.setColumnStretch(0, 1)
        self.gridLayout.setColumnStretch(1, 1)
        self.gridLayout.setColumnMinimumWidth(0, 1)
        self.gridLayout.setColumnMinimumWidth(1, 1)

        self.horizontalLayout_3.addLayout(self.gridLayout)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.showAxisLabelsTD = QCheckBox(self.plotsettings)
        self.showAxisLabelsTD.setObjectName(u"showAxisLabelsTD")

        self.verticalLayout_9.addWidget(self.showAxisLabelsTD)

        self.showGridTD = QCheckBox(self.plotsettings)
        self.showGridTD.setObjectName(u"showGridTD")

        self.verticalLayout_9.addWidget(self.showGridTD)

        self.showAxesTD = QCheckBox(self.plotsettings)
        self.showAxesTD.setObjectName(u"showAxesTD")

        self.verticalLayout_9.addWidget(self.showAxesTD)

        self.showLegendTD = QCheckBox(self.plotsettings)
        self.showLegendTD.setObjectName(u"showLegendTD")

        self.verticalLayout_9.addWidget(self.showLegendTD)


        self.horizontalLayout_3.addLayout(self.verticalLayout_9)

        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.showXTicksTD = QCheckBox(self.plotsettings)
        self.showXTicksTD.setObjectName(u"showXTicksTD")

        self.verticalLayout_10.addWidget(self.showXTicksTD)

        self.showYTicksLTD = QCheckBox(self.plotsettings)
        self.showYTicksLTD.setObjectName(u"showYTicksLTD")

        self.verticalLayout_10.addWidget(self.showYTicksLTD)

        self.showYTicksRTD = QCheckBox(self.plotsettings)
        self.showYTicksRTD.setObjectName(u"showYTicksRTD")

        self.verticalLayout_10.addWidget(self.showYTicksRTD)

        self.moveLegendTD = QPushButton(self.plotsettings)
        self.moveLegendTD.setObjectName(u"moveLegendTD")

        self.verticalLayout_10.addWidget(self.moveLegendTD)


        self.horizontalLayout_3.addLayout(self.verticalLayout_10)

        self.scrollArea = QScrollArea(self.plotsettings)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 145, 112))
        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.horizontalLayout_3.addWidget(self.scrollArea)

        self.horizontalLayout_3.setStretch(0, 2)
        self.horizontalLayout_3.setStretch(1, 2)
        self.horizontalLayout_3.setStretch(2, 2)
        self.horizontalLayout_3.setStretch(3, 2)

        self.verticalLayout_11.addLayout(self.horizontalLayout_3)

        self.tabs1d.addTab(self.plotsettings, "")
        self.potentialenergy = QWidget()
        self.potentialenergy.setObjectName(u"potentialenergy")
        self.horizontalLayout_4 = QHBoxLayout(self.potentialenergy)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_8 = QLabel(self.potentialenergy)
        self.label_8.setObjectName(u"label_8")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_8)

        self.lineEdit = QLineEdit(self.potentialenergy)
        self.lineEdit.setObjectName(u"lineEdit")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.lineEdit.sizePolicy().hasHeightForWidth())
        self.lineEdit.setSizePolicy(sizePolicy4)

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit)

        self.pushButton_3 = QPushButton(self.potentialenergy)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.pushButton_3)


        self.horizontalLayout_4.addLayout(self.formLayout_2)

        self.formLayout_5 = QFormLayout()
        self.formLayout_5.setObjectName(u"formLayout_5")
        self.formLayout_5.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_9 = QLabel(self.potentialenergy)
        self.label_9.setObjectName(u"label_9")

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_9)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.radioButton = QRadioButton(self.potentialenergy)
        self.radioButton.setObjectName(u"radioButton")

        self.verticalLayout_12.addWidget(self.radioButton)

        self.radioButton_2 = QRadioButton(self.potentialenergy)
        self.radioButton_2.setObjectName(u"radioButton_2")

        self.verticalLayout_12.addWidget(self.radioButton_2)

        self.radioButton_3 = QRadioButton(self.potentialenergy)
        self.radioButton_3.setObjectName(u"radioButton_3")

        self.verticalLayout_12.addWidget(self.radioButton_3)

        self.radioButton_4 = QRadioButton(self.potentialenergy)
        self.radioButton_4.setObjectName(u"radioButton_4")

        self.verticalLayout_12.addWidget(self.radioButton_4)


        self.formLayout_5.setLayout(0, QFormLayout.ItemRole.FieldRole, self.verticalLayout_12)


        self.horizontalLayout_4.addLayout(self.formLayout_5)

        self.formLayout_6 = QFormLayout()
        self.formLayout_6.setObjectName(u"formLayout_6")
        self.formLayout_6.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_12 = QLabel(self.potentialenergy)
        self.label_12.setObjectName(u"label_12")

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_12)

        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.radioButton_5 = QRadioButton(self.potentialenergy)
        self.radioButton_5.setObjectName(u"radioButton_5")

        self.verticalLayout_13.addWidget(self.radioButton_5)

        self.radioButton_6 = QRadioButton(self.potentialenergy)
        self.radioButton_6.setObjectName(u"radioButton_6")

        self.verticalLayout_13.addWidget(self.radioButton_6)

        self.radioButton_7 = QRadioButton(self.potentialenergy)
        self.radioButton_7.setObjectName(u"radioButton_7")

        self.verticalLayout_13.addWidget(self.radioButton_7)

        self.radioButton_8 = QRadioButton(self.potentialenergy)
        self.radioButton_8.setObjectName(u"radioButton_8")

        self.verticalLayout_13.addWidget(self.radioButton_8)


        self.formLayout_6.setLayout(0, QFormLayout.ItemRole.FieldRole, self.verticalLayout_13)


        self.horizontalLayout_4.addLayout(self.formLayout_6)

        self.tabs1d.addTab(self.potentialenergy, "")
        self.solutionparameters = QWidget()
        self.solutionparameters.setObjectName(u"solutionparameters")
        self.verticalLayout_15 = QVBoxLayout(self.solutionparameters)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.formLayout_7 = QFormLayout()
        self.formLayout_7.setObjectName(u"formLayout_7")
        self.formLayout_7.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_13 = QLabel(self.solutionparameters)
        self.label_13.setObjectName(u"label_13")

        self.formLayout_7.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_13)

        self.lineEdit_4 = QLineEdit(self.solutionparameters)
        self.lineEdit_4.setObjectName(u"lineEdit_4")

        self.formLayout_7.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit_4)

        self.label_14 = QLabel(self.solutionparameters)
        self.label_14.setObjectName(u"label_14")

        self.formLayout_7.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_14)

        self.lineEdit_5 = QLineEdit(self.solutionparameters)
        self.lineEdit_5.setObjectName(u"lineEdit_5")

        self.formLayout_7.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lineEdit_5)

        self.checkBox_8 = QCheckBox(self.solutionparameters)
        self.checkBox_8.setObjectName(u"checkBox_8")

        self.formLayout_7.setWidget(3, QFormLayout.ItemRole.SpanningRole, self.checkBox_8)

        self.label_15 = QLabel(self.solutionparameters)
        self.label_15.setObjectName(u"label_15")

        self.formLayout_7.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_15)

        self.lineEdit_2 = QLineEdit(self.solutionparameters)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.formLayout_7.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineEdit_2)


        self.horizontalLayout_5.addLayout(self.formLayout_7)

        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.updatePlot1d_2 = QPushButton(self.solutionparameters)
        self.updatePlot1d_2.setObjectName(u"updatePlot1d_2")
        sizePolicy.setHeightForWidth(self.updatePlot1d_2.sizePolicy().hasHeightForWidth())
        self.updatePlot1d_2.setSizePolicy(sizePolicy)

        self.verticalLayout_14.addWidget(self.updatePlot1d_2)

        self.progressBar_3 = QProgressBar(self.solutionparameters)
        self.progressBar_3.setObjectName(u"progressBar_3")
        sizePolicy1.setHeightForWidth(self.progressBar_3.sizePolicy().hasHeightForWidth())
        self.progressBar_3.setSizePolicy(sizePolicy1)
        self.progressBar_3.setValue(24)

        self.verticalLayout_14.addWidget(self.progressBar_3)


        self.horizontalLayout_5.addLayout(self.verticalLayout_14)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer)

        self.horizontalLayout_5.setStretch(0, 1)
        self.horizontalLayout_5.setStretch(1, 1)
        self.horizontalLayout_5.setStretch(2, 2)

        self.verticalLayout_15.addLayout(self.horizontalLayout_5)

        self.tabs1d.addTab(self.solutionparameters, "")
        self.display = QWidget()
        self.display.setObjectName(u"display")
        self.verticalLayout_18 = QVBoxLayout(self.display)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.verticalLayout_16 = QVBoxLayout()
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.radioButton_9 = QRadioButton(self.display)
        self.radioButton_9.setObjectName(u"radioButton_9")

        self.verticalLayout_16.addWidget(self.radioButton_9)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.checkBox_9 = QCheckBox(self.display)
        self.checkBox_9.setObjectName(u"checkBox_9")

        self.gridLayout_2.addWidget(self.checkBox_9, 0, 1, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_2, 0, 0, 1, 1)

        self.checkBox_10 = QCheckBox(self.display)
        self.checkBox_10.setObjectName(u"checkBox_10")

        self.gridLayout_2.addWidget(self.checkBox_10, 1, 1, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_3, 1, 0, 1, 1)

        self.gridLayout_2.setColumnStretch(0, 1)
        self.gridLayout_2.setColumnStretch(1, 3)

        self.verticalLayout_16.addLayout(self.gridLayout_2)

        self.radioButton_10 = QRadioButton(self.display)
        self.radioButton_10.setObjectName(u"radioButton_10")

        self.verticalLayout_16.addWidget(self.radioButton_10)


        self.horizontalLayout_6.addLayout(self.verticalLayout_16)

        self.verticalLayout_17 = QVBoxLayout()
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.checkBox_11 = QCheckBox(self.display)
        self.checkBox_11.setObjectName(u"checkBox_11")

        self.verticalLayout_17.addWidget(self.checkBox_11)

        self.checkBox_12 = QCheckBox(self.display)
        self.checkBox_12.setObjectName(u"checkBox_12")

        self.verticalLayout_17.addWidget(self.checkBox_12)

        self.checkBox_13 = QCheckBox(self.display)
        self.checkBox_13.setObjectName(u"checkBox_13")

        self.verticalLayout_17.addWidget(self.checkBox_13)


        self.horizontalLayout_6.addLayout(self.verticalLayout_17)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_4)

        self.horizontalLayout_6.setStretch(0, 1)
        self.horizontalLayout_6.setStretch(1, 1)
        self.horizontalLayout_6.setStretch(2, 2)

        self.verticalLayout_18.addLayout(self.horizontalLayout_6)

        self.tabs1d.addTab(self.display, "")
        self.managesolutions = QWidget()
        self.managesolutions.setObjectName(u"managesolutions")
        self.tabs1d.addTab(self.managesolutions, "")

        self.verticalLayout.addWidget(self.tabs1d)

        self.verticalLayout.setStretch(0, 5)
        self.verticalLayout.setStretch(1, 2)

        self.horizontalLayout.addLayout(self.verticalLayout)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 4)

        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.tabDSelect.addTab(self.oneD, "")
        self.twoD = QWidget()
        self.twoD.setObjectName(u"twoD")
        self.verticalLayout_7 = QVBoxLayout(self.twoD)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_5)

        self.label_3 = QLabel(self.twoD)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font)
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.label_3)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_6)

        self.updatePlot2d = QPushButton(self.twoD)
        self.updatePlot2d.setObjectName(u"updatePlot2d")
        sizePolicy.setHeightForWidth(self.updatePlot2d.sizePolicy().hasHeightForWidth())
        self.updatePlot2d.setSizePolicy(sizePolicy)

        self.verticalLayout_5.addWidget(self.updatePlot2d)

        self.progressBar_2 = QProgressBar(self.twoD)
        self.progressBar_2.setObjectName(u"progressBar_2")
        self.progressBar_2.setValue(24)

        self.verticalLayout_5.addWidget(self.progressBar_2)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_7)

        self.info2DTD = QPushButton(self.twoD)
        self.info2DTD.setObjectName(u"info2DTD")
        sizePolicy.setHeightForWidth(self.info2DTD.sizePolicy().hasHeightForWidth())
        self.info2DTD.setSizePolicy(sizePolicy)

        self.verticalLayout_5.addWidget(self.info2DTD)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_8)

        self.verticalLayout_5.setStretch(0, 1)
        self.verticalLayout_5.setStretch(1, 4)
        self.verticalLayout_5.setStretch(2, 1)
        self.verticalLayout_5.setStretch(3, 2)
        self.verticalLayout_5.setStretch(4, 1)
        self.verticalLayout_5.setStretch(5, 1)
        self.verticalLayout_5.setStretch(6, 2)
        self.verticalLayout_5.setStretch(7, 1)

        self.horizontalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.TDSEPlot2D = QCustomPlot(self.twoD)
        self.TDSEPlot2D.setObjectName(u"TDSEPlot2D")

        self.verticalLayout_6.addWidget(self.TDSEPlot2D)

        self.tabs2d = QTabWidget(self.twoD)
        self.tabs2d.setObjectName(u"tabs2d")
        sizePolicy2.setHeightForWidth(self.tabs2d.sizePolicy().hasHeightForWidth())
        self.tabs2d.setSizePolicy(sizePolicy2)
        self.plotsettings_2 = QWidget()
        self.plotsettings_2.setObjectName(u"plotsettings_2")
        self.verticalLayout_21 = QVBoxLayout(self.plotsettings_2)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.formLayout_8 = QFormLayout()
        self.formLayout_8.setObjectName(u"formLayout_8")
        self.formLayout_8.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_16 = QLabel(self.plotsettings_2)
        self.label_16.setObjectName(u"label_16")

        self.formLayout_8.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_16)

        self.ymin_2TD = QLineEdit(self.plotsettings_2)
        self.ymin_2TD.setObjectName(u"ymin_2TD")

        self.formLayout_8.setWidget(0, QFormLayout.ItemRole.FieldRole, self.ymin_2TD)

        self.label_17 = QLabel(self.plotsettings_2)
        self.label_17.setObjectName(u"label_17")

        self.formLayout_8.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_17)

        self.ymax_2TD = QLineEdit(self.plotsettings_2)
        self.ymax_2TD.setObjectName(u"ymax_2TD")

        self.formLayout_8.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ymax_2TD)


        self.gridLayout_3.addLayout(self.formLayout_8, 1, 0, 1, 1)

        self.formLayout_9 = QFormLayout()
        self.formLayout_9.setObjectName(u"formLayout_9")
        self.formLayout_9.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_18 = QLabel(self.plotsettings_2)
        self.label_18.setObjectName(u"label_18")

        self.formLayout_9.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_18)

        self.xmin_2TD = QLineEdit(self.plotsettings_2)
        self.xmin_2TD.setObjectName(u"xmin_2TD")

        self.formLayout_9.setWidget(0, QFormLayout.ItemRole.FieldRole, self.xmin_2TD)

        self.label_19 = QLabel(self.plotsettings_2)
        self.label_19.setObjectName(u"label_19")

        self.formLayout_9.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_19)

        self.xmax_2TD = QLineEdit(self.plotsettings_2)
        self.xmax_2TD.setObjectName(u"xmax_2TD")

        self.formLayout_9.setWidget(1, QFormLayout.ItemRole.FieldRole, self.xmax_2TD)


        self.gridLayout_3.addLayout(self.formLayout_9, 0, 0, 1, 1)

        self.autoRange1d_2TD = QPushButton(self.plotsettings_2)
        self.autoRange1d_2TD.setObjectName(u"autoRange1d_2TD")
        sizePolicy3.setHeightForWidth(self.autoRange1d_2TD.sizePolicy().hasHeightForWidth())
        self.autoRange1d_2TD.setSizePolicy(sizePolicy3)

        self.gridLayout_3.addWidget(self.autoRange1d_2TD, 0, 1, 2, 1)

        self.gridLayout_3.setColumnStretch(0, 1)
        self.gridLayout_3.setColumnStretch(1, 1)
        self.gridLayout_3.setColumnMinimumWidth(0, 1)
        self.gridLayout_3.setColumnMinimumWidth(1, 1)

        self.horizontalLayout_7.addLayout(self.gridLayout_3)

        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.showAxisLabels_2TD = QCheckBox(self.plotsettings_2)
        self.showAxisLabels_2TD.setObjectName(u"showAxisLabels_2TD")

        self.verticalLayout_19.addWidget(self.showAxisLabels_2TD)

        self.showTicksTD = QCheckBox(self.plotsettings_2)
        self.showTicksTD.setObjectName(u"showTicksTD")

        self.verticalLayout_19.addWidget(self.showTicksTD)

        self.showColormapTD = QCheckBox(self.plotsettings_2)
        self.showColormapTD.setObjectName(u"showColormapTD")

        self.verticalLayout_19.addWidget(self.showColormapTD)


        self.horizontalLayout_7.addLayout(self.verticalLayout_19)

        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.formLayout_10 = QFormLayout()
        self.formLayout_10.setObjectName(u"formLayout_10")
        self.formLayout_10.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.aspRatTD = QLineEdit(self.plotsettings_2)
        self.aspRatTD.setObjectName(u"aspRatTD")
        sizePolicy4.setHeightForWidth(self.aspRatTD.sizePolicy().hasHeightForWidth())
        self.aspRatTD.setSizePolicy(sizePolicy4)

        self.formLayout_10.setWidget(0, QFormLayout.ItemRole.FieldRole, self.aspRatTD)

        self.label_20 = QLabel(self.plotsettings_2)
        self.label_20.setObjectName(u"label_20")

        self.formLayout_10.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_20)


        self.verticalLayout_20.addLayout(self.formLayout_10)


        self.horizontalLayout_7.addLayout(self.verticalLayout_20)

        self.scrollArea_2 = QScrollArea(self.plotsettings_2)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 16, 16))
        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.horizontalLayout_7.addWidget(self.scrollArea_2)

        self.verticalScrollBar_2 = QScrollBar(self.plotsettings_2)
        self.verticalScrollBar_2.setObjectName(u"verticalScrollBar_2")
        self.verticalScrollBar_2.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_7.addWidget(self.verticalScrollBar_2)

        self.horizontalLayout_7.setStretch(0, 2)
        self.horizontalLayout_7.setStretch(1, 2)
        self.horizontalLayout_7.setStretch(2, 2)
        self.horizontalLayout_7.setStretch(3, 2)
        self.horizontalLayout_7.setStretch(4, 1)

        self.verticalLayout_21.addLayout(self.horizontalLayout_7)

        self.tabs2d.addTab(self.plotsettings_2, "")
        self.potentialenergy_2 = QWidget()
        self.potentialenergy_2.setObjectName(u"potentialenergy_2")
        self.horizontalLayout_8 = QHBoxLayout(self.potentialenergy_2)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.formLayout_11 = QFormLayout()
        self.formLayout_11.setObjectName(u"formLayout_11")
        self.formLayout_11.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_21 = QLabel(self.potentialenergy_2)
        self.label_21.setObjectName(u"label_21")

        self.formLayout_11.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_21)

        self.lineEdit_3 = QLineEdit(self.potentialenergy_2)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        sizePolicy4.setHeightForWidth(self.lineEdit_3.sizePolicy().hasHeightForWidth())
        self.lineEdit_3.setSizePolicy(sizePolicy4)

        self.formLayout_11.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit_3)

        self.pushButton_5 = QPushButton(self.potentialenergy_2)
        self.pushButton_5.setObjectName(u"pushButton_5")

        self.formLayout_11.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.pushButton_5)


        self.horizontalLayout_8.addLayout(self.formLayout_11)

        self.formLayout_12 = QFormLayout()
        self.formLayout_12.setObjectName(u"formLayout_12")
        self.formLayout_12.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_22 = QLabel(self.potentialenergy_2)
        self.label_22.setObjectName(u"label_22")

        self.formLayout_12.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_22)

        self.verticalLayout_22 = QVBoxLayout()
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.radioButton_11 = QRadioButton(self.potentialenergy_2)
        self.radioButton_11.setObjectName(u"radioButton_11")

        self.verticalLayout_22.addWidget(self.radioButton_11)

        self.radioButton_12 = QRadioButton(self.potentialenergy_2)
        self.radioButton_12.setObjectName(u"radioButton_12")

        self.verticalLayout_22.addWidget(self.radioButton_12)

        self.radioButton_13 = QRadioButton(self.potentialenergy_2)
        self.radioButton_13.setObjectName(u"radioButton_13")

        self.verticalLayout_22.addWidget(self.radioButton_13)

        self.radioButton_14 = QRadioButton(self.potentialenergy_2)
        self.radioButton_14.setObjectName(u"radioButton_14")

        self.verticalLayout_22.addWidget(self.radioButton_14)


        self.formLayout_12.setLayout(0, QFormLayout.ItemRole.FieldRole, self.verticalLayout_22)


        self.horizontalLayout_8.addLayout(self.formLayout_12)

        self.formLayout_13 = QFormLayout()
        self.formLayout_13.setObjectName(u"formLayout_13")
        self.formLayout_13.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_23 = QLabel(self.potentialenergy_2)
        self.label_23.setObjectName(u"label_23")

        self.formLayout_13.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_23)

        self.verticalLayout_23 = QVBoxLayout()
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.radioButton_15 = QRadioButton(self.potentialenergy_2)
        self.radioButton_15.setObjectName(u"radioButton_15")

        self.verticalLayout_23.addWidget(self.radioButton_15)

        self.radioButton_16 = QRadioButton(self.potentialenergy_2)
        self.radioButton_16.setObjectName(u"radioButton_16")

        self.verticalLayout_23.addWidget(self.radioButton_16)

        self.radioButton_17 = QRadioButton(self.potentialenergy_2)
        self.radioButton_17.setObjectName(u"radioButton_17")

        self.verticalLayout_23.addWidget(self.radioButton_17)

        self.radioButton_18 = QRadioButton(self.potentialenergy_2)
        self.radioButton_18.setObjectName(u"radioButton_18")

        self.verticalLayout_23.addWidget(self.radioButton_18)


        self.formLayout_13.setLayout(0, QFormLayout.ItemRole.FieldRole, self.verticalLayout_23)


        self.horizontalLayout_8.addLayout(self.formLayout_13)

        self.tabs2d.addTab(self.potentialenergy_2, "")
        self.solutionparameters_2 = QWidget()
        self.solutionparameters_2.setObjectName(u"solutionparameters_2")
        self.verticalLayout_25 = QVBoxLayout(self.solutionparameters_2)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.formLayout_14 = QFormLayout()
        self.formLayout_14.setObjectName(u"formLayout_14")
        self.formLayout_14.setFormAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_24 = QLabel(self.solutionparameters_2)
        self.label_24.setObjectName(u"label_24")

        self.formLayout_14.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_24)

        self.lineEdit_6 = QLineEdit(self.solutionparameters_2)
        self.lineEdit_6.setObjectName(u"lineEdit_6")

        self.formLayout_14.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit_6)

        self.label_25 = QLabel(self.solutionparameters_2)
        self.label_25.setObjectName(u"label_25")

        self.formLayout_14.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_25)

        self.lineEdit_7 = QLineEdit(self.solutionparameters_2)
        self.lineEdit_7.setObjectName(u"lineEdit_7")

        self.formLayout_14.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lineEdit_7)

        self.checkBox_14 = QCheckBox(self.solutionparameters_2)
        self.checkBox_14.setObjectName(u"checkBox_14")

        self.formLayout_14.setWidget(4, QFormLayout.ItemRole.SpanningRole, self.checkBox_14)

        self.label_26 = QLabel(self.solutionparameters_2)
        self.label_26.setObjectName(u"label_26")

        self.formLayout_14.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_26)

        self.lineEdit_9 = QLineEdit(self.solutionparameters_2)
        self.lineEdit_9.setObjectName(u"lineEdit_9")

        self.formLayout_14.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineEdit_9)

        self.label_7 = QLabel(self.solutionparameters_2)
        self.label_7.setObjectName(u"label_7")

        self.formLayout_14.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_7)

        self.lineEdit_10 = QLineEdit(self.solutionparameters_2)
        self.lineEdit_10.setObjectName(u"lineEdit_10")

        self.formLayout_14.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lineEdit_10)


        self.horizontalLayout_9.addLayout(self.formLayout_14)

        self.verticalLayout_24 = QVBoxLayout()
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.updatePlot1d_3 = QPushButton(self.solutionparameters_2)
        self.updatePlot1d_3.setObjectName(u"updatePlot1d_3")
        sizePolicy.setHeightForWidth(self.updatePlot1d_3.sizePolicy().hasHeightForWidth())
        self.updatePlot1d_3.setSizePolicy(sizePolicy)

        self.verticalLayout_24.addWidget(self.updatePlot1d_3)

        self.progressBar_4 = QProgressBar(self.solutionparameters_2)
        self.progressBar_4.setObjectName(u"progressBar_4")
        sizePolicy1.setHeightForWidth(self.progressBar_4.sizePolicy().hasHeightForWidth())
        self.progressBar_4.setSizePolicy(sizePolicy1)
        self.progressBar_4.setValue(24)

        self.verticalLayout_24.addWidget(self.progressBar_4)


        self.horizontalLayout_9.addLayout(self.verticalLayout_24)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_5)

        self.horizontalLayout_9.setStretch(0, 1)
        self.horizontalLayout_9.setStretch(1, 1)
        self.horizontalLayout_9.setStretch(2, 2)

        self.verticalLayout_25.addLayout(self.horizontalLayout_9)

        self.tabs2d.addTab(self.solutionparameters_2, "")
        self.display_2 = QWidget()
        self.display_2.setObjectName(u"display_2")
        self.verticalLayout_28 = QVBoxLayout(self.display_2)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.verticalLayout_26 = QVBoxLayout()
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.radioButton_19 = QRadioButton(self.display_2)
        self.radioButton_19.setObjectName(u"radioButton_19")

        self.verticalLayout_26.addWidget(self.radioButton_19)

        self.gridLayout_4 = QGridLayout()
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_6, 0, 0, 1, 1)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_7, 1, 0, 1, 1)

        self.radioButton_21 = QRadioButton(self.display_2)
        self.radioButton_21.setObjectName(u"radioButton_21")

        self.gridLayout_4.addWidget(self.radioButton_21, 0, 1, 1, 1)

        self.radioButton_22 = QRadioButton(self.display_2)
        self.radioButton_22.setObjectName(u"radioButton_22")

        self.gridLayout_4.addWidget(self.radioButton_22, 1, 1, 1, 1)

        self.gridLayout_4.setColumnStretch(0, 1)
        self.gridLayout_4.setColumnStretch(1, 3)

        self.verticalLayout_26.addLayout(self.gridLayout_4)

        self.radioButton_20 = QRadioButton(self.display_2)
        self.radioButton_20.setObjectName(u"radioButton_20")

        self.verticalLayout_26.addWidget(self.radioButton_20)


        self.horizontalLayout_10.addLayout(self.verticalLayout_26)

        self.verticalLayout_27 = QVBoxLayout()
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.checkBox_17 = QCheckBox(self.display_2)
        self.checkBox_17.setObjectName(u"checkBox_17")

        self.verticalLayout_27.addWidget(self.checkBox_17)

        self.checkBox_18 = QCheckBox(self.display_2)
        self.checkBox_18.setObjectName(u"checkBox_18")

        self.verticalLayout_27.addWidget(self.checkBox_18)

        self.checkBox_19 = QCheckBox(self.display_2)
        self.checkBox_19.setObjectName(u"checkBox_19")

        self.verticalLayout_27.addWidget(self.checkBox_19)

        self.checkBox = QCheckBox(self.display_2)
        self.checkBox.setObjectName(u"checkBox")

        self.verticalLayout_27.addWidget(self.checkBox)


        self.horizontalLayout_10.addLayout(self.verticalLayout_27)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_8)

        self.horizontalLayout_10.setStretch(0, 1)
        self.horizontalLayout_10.setStretch(1, 1)
        self.horizontalLayout_10.setStretch(2, 2)

        self.verticalLayout_28.addLayout(self.horizontalLayout_10)

        self.tabs2d.addTab(self.display_2, "")
        self.managesolutions_2 = QWidget()
        self.managesolutions_2.setObjectName(u"managesolutions_2")
        self.tabs2d.addTab(self.managesolutions_2, "")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.tabs2d.addTab(self.tab, "")

        self.verticalLayout_6.addWidget(self.tabs2d)

        self.verticalLayout_6.setStretch(0, 5)
        self.verticalLayout_6.setStretch(1, 2)

        self.horizontalLayout_2.addLayout(self.verticalLayout_6)

        self.horizontalLayout_2.setStretch(0, 1)
        self.horizontalLayout_2.setStretch(1, 4)

        self.verticalLayout_7.addLayout(self.horizontalLayout_2)

        self.tabDSelect.addTab(self.twoD, "")

        self.verticalLayout_3.addWidget(self.tabDSelect)


        self.retranslateUi(TDSEMainWindow)

        self.tabDSelect.setCurrentIndex(0)
        self.tabs1d.setCurrentIndex(0)
        self.tabs2d.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(TDSEMainWindow)
    # setupUi

    def retranslateUi(self, TDSEMainWindow):
        TDSEMainWindow.setWindowTitle(QCoreApplication.translate("TDSEMainWindow", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("TDSEMainWindow", u"Time-\n"
"Dependent\n"
"Schrodinger\n"
"Equation\n"
"(TDSE); 1D", None))
        self.updatePlot1dTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Update Plot", None))
        self.tdse1DTabInfoTD.setText(QCoreApplication.translate("TDSEMainWindow", u"More Information on Tabs", None))
        self.label_5.setText(QCoreApplication.translate("TDSEMainWindow", u"y Min (Left)", None))
        self.label_6.setText(QCoreApplication.translate("TDSEMainWindow", u"y Max (Left)", None))
        self.label_2.setText(QCoreApplication.translate("TDSEMainWindow", u"x Min", None))
        self.xminTD.setText("")
        self.label_4.setText(QCoreApplication.translate("TDSEMainWindow", u"x Max", None))
        self.label_10.setText(QCoreApplication.translate("TDSEMainWindow", u"y Min (Right)", None))
        self.label_11.setText(QCoreApplication.translate("TDSEMainWindow", u"y Max (Right)", None))
        self.autoRange1dTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Auto Range", None))
        self.showAxisLabelsTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show Axis Labels", None))
        self.showGridTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show Grid", None))
        self.showAxesTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show Axes", None))
        self.showLegendTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show Legend", None))
        self.showXTicksTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show x Ticks", None))
        self.showYTicksLTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show y Ticks (Left)", None))
        self.showYTicksRTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show y Ticks (Right)", None))
        self.moveLegendTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Move Legend", None))
        self.tabs1d.setTabText(self.tabs1d.indexOf(self.plotsettings), QCoreApplication.translate("TDSEMainWindow", u"Plot Settings", None))
        self.label_8.setText(QCoreApplication.translate("TDSEMainWindow", u"Potential\n"
"Energy\n"
"Function", None))
        self.pushButton_3.setText(QCoreApplication.translate("TDSEMainWindow", u"Syntax Information", None))
        self.label_9.setText(QCoreApplication.translate("TDSEMainWindow", u"Potential\n"
"Energy\n"
"Units", None))
        self.radioButton.setText(QCoreApplication.translate("TDSEMainWindow", u"Make Dimensionless", None))
        self.radioButton_2.setText(QCoreApplication.translate("TDSEMainWindow", u"eV", None))
        self.radioButton_3.setText(QCoreApplication.translate("TDSEMainWindow", u"keV", None))
        self.radioButton_4.setText(QCoreApplication.translate("TDSEMainWindow", u"MeV", None))
        self.label_12.setText(QCoreApplication.translate("TDSEMainWindow", u"Position\n"
"Units", None))
        self.radioButton_5.setText(QCoreApplication.translate("TDSEMainWindow", u"Make Dimensionless", None))
        self.radioButton_6.setText(QCoreApplication.translate("TDSEMainWindow", u"nm", None))
        self.radioButton_7.setText(QCoreApplication.translate("TDSEMainWindow", u"um", None))
        self.radioButton_8.setText(QCoreApplication.translate("TDSEMainWindow", u"mm", None))
        self.tabs1d.setTabText(self.tabs1d.indexOf(self.potentialenergy), QCoreApplication.translate("TDSEMainWindow", u"Potential Energy", None))
        self.label_13.setText(QCoreApplication.translate("TDSEMainWindow", u"Position Step", None))
        self.label_14.setText(QCoreApplication.translate("TDSEMainWindow", u"Principal Quantum Number", None))
        self.checkBox_8.setText(QCoreApplication.translate("TDSEMainWindow", u"Calculate Up To Principal Quantum Number", None))
        self.label_15.setText(QCoreApplication.translate("TDSEMainWindow", u"Time Step", None))
        self.updatePlot1d_2.setText(QCoreApplication.translate("TDSEMainWindow", u"Compute Solution", None))
        self.tabs1d.setTabText(self.tabs1d.indexOf(self.solutionparameters), QCoreApplication.translate("TDSEMainWindow", u"Solution Parameters", None))
        self.radioButton_9.setText(QCoreApplication.translate("TDSEMainWindow", u"Probability Amplitude", None))
        self.checkBox_9.setText(QCoreApplication.translate("TDSEMainWindow", u"Real", None))
        self.checkBox_10.setText(QCoreApplication.translate("TDSEMainWindow", u"Imaginary", None))
        self.radioButton_10.setText(QCoreApplication.translate("TDSEMainWindow", u"Probability Density", None))
        self.checkBox_11.setText(QCoreApplication.translate("TDSEMainWindow", u"Position Expectation", None))
        self.checkBox_12.setText(QCoreApplication.translate("TDSEMainWindow", u"Velocity Expectation", None))
        self.checkBox_13.setText(QCoreApplication.translate("TDSEMainWindow", u"Momentum Expectation", None))
        self.tabs1d.setTabText(self.tabs1d.indexOf(self.display), QCoreApplication.translate("TDSEMainWindow", u"Display", None))
        self.tabs1d.setTabText(self.tabs1d.indexOf(self.managesolutions), QCoreApplication.translate("TDSEMainWindow", u"Manage Solutions", None))
        self.tabDSelect.setTabText(self.tabDSelect.indexOf(self.oneD), QCoreApplication.translate("TDSEMainWindow", u"1D", None))
        self.label_3.setText(QCoreApplication.translate("TDSEMainWindow", u"Time-\n"
"Dependent\n"
"Schrodinger\n"
"Equation\n"
"(TDSE); 2D", None))
        self.updatePlot2d.setText(QCoreApplication.translate("TDSEMainWindow", u"Update Plot", None))
        self.info2DTD.setText(QCoreApplication.translate("TDSEMainWindow", u"More Information on Tabs", None))
        self.label_16.setText(QCoreApplication.translate("TDSEMainWindow", u"y Min", None))
        self.label_17.setText(QCoreApplication.translate("TDSEMainWindow", u"y Max", None))
        self.label_18.setText(QCoreApplication.translate("TDSEMainWindow", u"x Min", None))
        self.xmin_2TD.setText("")
        self.label_19.setText(QCoreApplication.translate("TDSEMainWindow", u"x Max", None))
        self.autoRange1d_2TD.setText(QCoreApplication.translate("TDSEMainWindow", u"Auto\n"
"Range", None))
        self.showAxisLabels_2TD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show Axis Labels", None))
        self.showTicksTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show Ticks", None))
        self.showColormapTD.setText(QCoreApplication.translate("TDSEMainWindow", u"Show Color Map", None))
        self.label_20.setText(QCoreApplication.translate("TDSEMainWindow", u"Set\n"
"Aspect\n"
"Ratio", None))
        self.tabs2d.setTabText(self.tabs2d.indexOf(self.plotsettings_2), QCoreApplication.translate("TDSEMainWindow", u"Plot Settings", None))
        self.label_21.setText(QCoreApplication.translate("TDSEMainWindow", u"Potential\n"
"Energy\n"
"Function", None))
        self.pushButton_5.setText(QCoreApplication.translate("TDSEMainWindow", u"Syntax Information", None))
        self.label_22.setText(QCoreApplication.translate("TDSEMainWindow", u"Potential\n"
"Energy\n"
"Units", None))
        self.radioButton_11.setText(QCoreApplication.translate("TDSEMainWindow", u"Make Dimensionless", None))
        self.radioButton_12.setText(QCoreApplication.translate("TDSEMainWindow", u"eV", None))
        self.radioButton_13.setText(QCoreApplication.translate("TDSEMainWindow", u"keV", None))
        self.radioButton_14.setText(QCoreApplication.translate("TDSEMainWindow", u"MeV", None))
        self.label_23.setText(QCoreApplication.translate("TDSEMainWindow", u"Position\n"
"Units", None))
        self.radioButton_15.setText(QCoreApplication.translate("TDSEMainWindow", u"Make Dimensionless", None))
        self.radioButton_16.setText(QCoreApplication.translate("TDSEMainWindow", u"nm", None))
        self.radioButton_17.setText(QCoreApplication.translate("TDSEMainWindow", u"um", None))
        self.radioButton_18.setText(QCoreApplication.translate("TDSEMainWindow", u"mm", None))
        self.tabs2d.setTabText(self.tabs2d.indexOf(self.potentialenergy_2), QCoreApplication.translate("TDSEMainWindow", u"Potential Energy", None))
        self.label_24.setText(QCoreApplication.translate("TDSEMainWindow", u"x Position Step", None))
        self.label_25.setText(QCoreApplication.translate("TDSEMainWindow", u"Principal Quantum Number", None))
        self.checkBox_14.setText(QCoreApplication.translate("TDSEMainWindow", u"Calculate Up To Principal Quantum Number", None))
        self.label_26.setText(QCoreApplication.translate("TDSEMainWindow", u"y Position Step", None))
        self.label_7.setText(QCoreApplication.translate("TDSEMainWindow", u"Time Step", None))
        self.updatePlot1d_3.setText(QCoreApplication.translate("TDSEMainWindow", u"Compute Solution", None))
        self.tabs2d.setTabText(self.tabs2d.indexOf(self.solutionparameters_2), QCoreApplication.translate("TDSEMainWindow", u"Solution Parameters", None))
        self.radioButton_19.setText(QCoreApplication.translate("TDSEMainWindow", u"Probability Amplitude", None))
        self.radioButton_21.setText(QCoreApplication.translate("TDSEMainWindow", u"Real", None))
        self.radioButton_22.setText(QCoreApplication.translate("TDSEMainWindow", u"Imaginary", None))
        self.radioButton_20.setText(QCoreApplication.translate("TDSEMainWindow", u"Probability Density", None))
        self.checkBox_17.setText(QCoreApplication.translate("TDSEMainWindow", u"Position Expectation", None))
        self.checkBox_18.setText(QCoreApplication.translate("TDSEMainWindow", u"Velocity Expectation", None))
        self.checkBox_19.setText(QCoreApplication.translate("TDSEMainWindow", u"Momentum Expectation", None))
        self.checkBox.setText(QCoreApplication.translate("TDSEMainWindow", u"Angular Momentum Expectation", None))
        self.tabs2d.setTabText(self.tabs2d.indexOf(self.display_2), QCoreApplication.translate("TDSEMainWindow", u"Display", None))
        self.tabs2d.setTabText(self.tabs2d.indexOf(self.managesolutions_2), QCoreApplication.translate("TDSEMainWindow", u"Manage Solutions", None))
        self.tabs2d.setTabText(self.tabs2d.indexOf(self.tab), QCoreApplication.translate("TDSEMainWindow", u"Spin Parameters", None))
        self.tabDSelect.setTabText(self.tabDSelect.indexOf(self.twoD), QCoreApplication.translate("TDSEMainWindow", u"2D", None))
    # retranslateUi

