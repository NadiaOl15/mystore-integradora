# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sales_widgetspzcLFY.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Sales_Form(object):
    def setupUi(self, Sales_Form):
        if not Sales_Form.objectName():
            Sales_Form.setObjectName(u"Sales_Form")
        Sales_Form.resize(704, 522)
        Sales_Form.setStyleSheet(u"")
        self.add_product_button = QPushButton(Sales_Form)
        self.add_product_button.setObjectName(u"add_product_button")
        self.add_product_button.setGeometry(QRect(120, 150, 171, 24))
        self.label_4 = QLabel(Sales_Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(420, 460, 49, 16))
        self.Total_line_edit = QLineEdit(Sales_Form)
        self.Total_line_edit.setObjectName(u"Total_line_edit")
        self.Total_line_edit.setGeometry(QRect(470, 460, 111, 21))
        self.horizontalLayoutWidget = QWidget(Sales_Form)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(120, 50, 461, 31))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.horizontalLayoutWidget)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.Date_label = QLabel(self.horizontalLayoutWidget)
        self.Date_label.setObjectName(u"Date_label")

        self.horizontalLayout.addWidget(self.Date_label)

        self.horizontalLayoutWidget_2 = QWidget(Sales_Form)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(120, 90, 461, 41))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.horizontalLayoutWidget_2)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.Employees_combo = QComboBox(self.horizontalLayoutWidget_2)
        self.Employees_combo.setObjectName(u"Employees_combo")

        self.horizontalLayout_2.addWidget(self.Employees_combo)

        self.verticalLayoutWidget = QWidget(Sales_Form)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(120, 180, 461, 261))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_3 = QLabel(self.verticalLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout.addWidget(self.label_3)

        self.detail_scale_table = QTableWidget(self.verticalLayoutWidget)
        self.detail_scale_table.setObjectName(u"detail_scale_table")

        self.verticalLayout.addWidget(self.detail_scale_table)

        self.save_sale_button = QPushButton(Sales_Form)
        self.save_sale_button.setObjectName(u"save_sale_button")
        self.save_sale_button.setGeometry(QRect(120, 460, 131, 24))
        self.save_sale_button.setStyleSheet(u"")

        self.retranslateUi(Sales_Form)

        QMetaObject.connectSlotsByName(Sales_Form)
    # setupUi

    def retranslateUi(self, Sales_Form):
        Sales_Form.setWindowTitle(QCoreApplication.translate("Sales_Form", u"Form", None))
        self.add_product_button.setText(QCoreApplication.translate("Sales_Form", u"Agregar Producto", None))
        self.label_4.setText(QCoreApplication.translate("Sales_Form", u"Total", None))
        self.label.setText(QCoreApplication.translate("Sales_Form", u"Fecha", None))
        self.Date_label.setText(QCoreApplication.translate("Sales_Form", u"Hoy", None))
        self.label_2.setText(QCoreApplication.translate("Sales_Form", u"Empleado", None))
        self.label_3.setText(QCoreApplication.translate("Sales_Form", u"Art\u00edculos", None))
        self.save_sale_button.setText(QCoreApplication.translate("Sales_Form", u"Guardar venta", None))
    # retranslateUi

